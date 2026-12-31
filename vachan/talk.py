"""Asks an AI for JSON: Gemini first, its lighter models next, Groq last. Keys stay on the server."""
import json
import os
import re
import time
import urllib.error
import urllib.request

key = lambda n: (os.environ.get(n) or '').strip()
ai_on = lambda: bool(key('GEMINI_API_KEY') or key('GROQ_API_KEY'))
PASS = (KeyError, IndexError, ValueError, TypeError, OSError)     # anything that means "try the next one"


def gemini(model, parts, left):
    body = {'contents': [{'role': 'user', 'parts': parts[1:]}], 'systemInstruction': {'parts': [parts[0]]}, 'generationConfig': {'temperature': 0, 'responseMimeType': 'application/json', 'thinkingConfig': {'thinkingBudget': 0} if '-2.5-' in model else {'thinkingLevel': 'low'}}}
    req = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent' % model, json.dumps(body).encode(), {'Content-Type': 'application/json', 'x-goog-api-key': key('GEMINI_API_KEY')})
    with urllib.request.urlopen(req, timeout=left) as r:
        out = json.loads(r.read())
    return ''.join(p.get('text', '') for p in out['candidates'][0]['content']['parts'] if not p.get('thought'))


def groq(model, parts, left):
    """The same question for Groq. It takes three pictures at most, and this model gives boxes as x1, y1, x2, y2."""
    said, pics = [], 0
    for p in parts[1:]:
        if 'text' in p:
            said.append({'type': 'text', 'text': p['text']})
        elif pics < 3:
            pics += 1
            said.append({'type': 'image_url', 'image_url': {'url': 'data:%s;base64,%s' % (p['inline_data']['mime_type'], p['inline_data']['data'])}})
    rule = parts[0]['text'].replace('"box_2d":[ymin,xmin,ymax,xmax]', '"bbox_2d":[x1,y1,x2,y2]') + ' Answer with one JSON object only.'
    body = {'model': model, 'temperature': 0, 'max_completion_tokens': 8000, 'response_format': {'type': 'json_object'}, 'reasoning_effort': 'none', 'messages': [{'role': 'system', 'content': rule}, {'role': 'user', 'content': said if pics else '\n'.join(p['text'] for p in said)}]}
    req = urllib.request.Request('https://api.groq.com/openai/v1/chat/completions', json.dumps(body).encode(), {'Content-Type': 'application/json', 'Authorization': 'Bearer ' + key('GROQ_API_KEY'), 'User-Agent': 'vachan/1.0'})
    with urllib.request.urlopen(req, timeout=left) as r:
        out = json.loads(r.read())
    return re.sub(r'(?s)^.*</think>', '', out['choices'][0]['message']['content'])


MORE_GEMINI = ['gemini-3.8-flash', 'gemini-3.7-flash', 'gemini-3.6-flash', 'gemini-3.5-flash', 'gemini-3-flash-preview', 'gemini-2.5-flash', 'gemini-flash-lite-latest', 'gemini-3.1-flash-lite', 'gemini-2.5-flash-lite']
rest = {}          # model -> until when it is left alone, after it said its limit is used up


def line_up():
    names = [key('GEMINI_MODEL') or 'gemini-flash-latest', *MORE_GEMINI]            # every model has its own free limit
    g = [(gemini, m) for m in dict.fromkeys(names) if rest.get(m, 0) < time.time()] if key('GEMINI_API_KEY') else []
    g = g or ([(gemini, 'gemini-flash-lite-latest')] if key('GEMINI_API_KEY') else [])
    return g + ([(groq, key('GROQ_MODEL') or 'qwen/qwen3.8-27b')] if key('GROQ_API_KEY') else [])


def ask(parts, wait=24, who=None, good=None, via=None):
    """Asks for JSON: Gemini first, its lighter model next, then Groq. Each takes over when the one before fails, or when good(answer) says its answer is empty. via: a list that gets the name of who answered."""
    L = who or line_up()
    if not L:
        return None
    end, last, weak = time.time() + wait, None, None
    for i, (use, model) in enumerate(L):
        left = end - time.time()
        keep = min(12, wait * .4) if use is not groq and L[-1][0] is groq else 0   # time kept for Groq, the backup
        if left - keep < 3:
            if keep:
                continue                                     # skip the other Gemini models, go to Groq
            break
        try:
            said = use(model, parts, min(left - keep, 14) if i < len(L) - 1 else left)
            data = json.loads(re.sub(r'^\s*```(?:json)?|```\s*$', '', said))
            data = data if isinstance(data, dict) else {'steps': data, 'items': data}
            if via is not None:
                via.append(model)
            if good and not good(data):
                weak = weak or data
                print('vachan ai', model, 'empty', str(said)[:160])
                continue
            return data
        except PASS as e:
            last = e
            if getattr(e, 'code', 0) in (404, 429) and use is gemini:
                rest[model] = time.time() + (3600 if e.code == 404 else 90)
            print('vachan ai', model, getattr(e, 'code', '') or type(e).__name__)
            if via is not None:
                via.append('%s:%s' % (model, getattr(e, 'code', '') or type(e).__name__))
    if weak is not None:
        return weak
    raise last or TimeoutError('ai')


def works():
    """Which AI really answers? -> {'gemini': 'yes' or why not, 'groq': the same}"""
    def one(who):
        if not who:
            return 'no key'
        try:
            ask([{'text': 'Return {"ok":true} as JSON.'}, {'text': 'ok?'}], 20, who)
            return 'yes'
        except urllib.error.HTTPError as e:
            return {400: 'the key or the request is wrong', 401: 'the key is wrong', 403: 'the key is not allowed', 404: 'that model is gone', 429: 'the free limit is used up for now'}.get(e.code, 'it answered %d' % e.code)
        except Exception as e:
            return 'no answer: ' + type(e).__name__
    L = line_up()
    out = {n: one([x for x in L if x[0] is f]) for n, f in (('gemini', gemini), ('groq', groq))}
    try:                                          # which models this key may use
        req = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models?pageSize=200', headers={'x-goog-api-key': key('GEMINI_API_KEY')})
        with urllib.request.urlopen(req, timeout=8) as r:
            out['models'] = ' '.join(m['name'][7:] for m in json.loads(r.read())['models'] if 'generateContent' in m.get('supportedGenerationMethods', []) and 'flash' in m['name'])
    except Exception:
        pass
    return {'ai': 'yes' if 'yes' in out.values() else 'no', **out}
