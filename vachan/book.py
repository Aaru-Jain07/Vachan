"""One building's book: who may see what, who may write what, and a history that shows if anyone changed it later."""
import hashlib
import json
import re
import secrets
from datetime import date, datetime, timezone

from . import money, papers, reader

STAGES = ('demolish', 'permit', 'plinth', 'half', 'frame', 'inside', 'oc')
EVENTS = ('agreed', 'cc', 'handover', 'keys')
READY = ('registered', 'guarantee', 'cc', 'cheques', 'paaa', 'photos')      # before anyone leaves home
DOCS = ('paaa', 'allot', 'consent', 'transit', 'share')                    # papers each family keeps for itself
ISSUES = ('rent', 'papers', 'work', 'repair', 'other')
STEPS = ('sgm', 'pmc', 'report', 'tender', 'officer', 'chosen', 'signed')             # before signing, in the order of the 2019 directions


class Bad(Exception):
    def __init__(self, code, msg):
        self.code, self.body = code, {'error': msg}


def s(v, size=80):
    return re.sub(r'[\x00-\x1f<>]', ' ', str(v or ''))[:size].strip()


def num(v, lo, hi, what):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or v != v or not lo <= v <= hi:
        raise Bad(400, '%s must be between %s and %s' % (what, format(lo, ','), format(hi, ',')))
    return int(v) if float(v).is_integer() else round(float(v), 2)


def when(v, what='Date'):
    if not v:
        return ''
    try:
        d = date.fromisoformat(str(v))
    except ValueError:
        raise Bad(400, '%s is not a real date' % what)
    if not 1990 <= d.year <= 2060:
        raise Bad(400, '%s looks wrong' % what)
    return d.isoformat()


uid = lambda: secrets.token_hex(4)
key = lambda r: r + secrets.token_urlsafe(18)


def term(k, p):
    """One promise, checked the same way whoever sent it."""
    if k not in reader.KEYS or not isinstance(p, dict) or not isinstance(p.get('v'), dict):
        raise Bad(400, 'Unknown promise')
    v, lo_hi = p['v'], reader.RANGE[k]
    o = {'amt': num(v.get('amt'), *lo_hi, 'The figure')}
    if v.get('unit') in ('flat', 'sqft', 'months', 'society', 'pct'):
        o['unit'] = v['unit']
    if k == 'months':
        o['from'] = 'cc' if v.get('from') == 'cc' else 'handover'
    if k == 'rent':
        o['up'] = [num(x, 0, 40, 'Increase') for x in (v.get('up') or [])[:10]]
        o['every'] = num(v.get('every') or 12, 1, 60, 'Months between increases')
        if v.get('once'):
            o['once'] = True
        if v.get('day'):
            o['day'] = num(v['day'], 1, 28, 'Day of the month')
        if isinstance(v.get('kinds'), dict):
            o['kinds'] = {s(a, 12).upper(): num(b, 20, 5e6, 'Rent') for a, b in list(v['kinds'].items())[:8]}
    if isinstance(v.get('parts'), list):
        P = [[e, num(x, 0, 100, 'Part')] for e, x in v['parts'][:5] if e in EVENTS]
        if abs(sum(x for _, x in P) - 100) > .1:
            raise Bad(400, 'The parts must add up to 100%')
        o['parts'] = P
    if isinstance(v.get('note'), dict):
        o['note'] = {a: s(v['note'].get(a), 90) for a in ('figure', 'words')}
    out = {'v': o, 'ok': bool(p.get('ok')), 'clause': s(p.get('clause'), 20), 'quote': s(p.get('quote'), 460), 'by': p['by'] if p.get('by') in ('rules', 'ai', 'both', 'hand', 'paper') else 'hand'}
    if isinstance(p.get('other'), dict) and isinstance(p['other'].get('v'), dict):
        out['other'] = {'v': {'amt': num(p['other']['v'].get('amt'), *lo_hi, 'The figure'), **({'unit': p['other']['v']['unit']} if p['other']['v'].get('unit') in ('flat', 'sqft', 'months', 'society', 'pct') else {})}, 'quote': s(p['other'].get('quote'), 460), 'clause': s(p['other'].get('clause'), 20)}
    return out


def flats(L):
    out = []
    for f in (L or [])[:300]:
        out.append({'id': f['id'] if re.fullmatch(r'[0-9a-f]{8}', str(f.get('id') or '')) else uid(), 'no': s(f.get('no'), 8) or str(len(out) + 1), 'floor': num(f.get('floor') or 0, 0, 60, 'Floor'), 'area': num(f.get('area') or 0, 0, 9000, 'Area'),
                    'kind': s(f.get('kind'), 12).upper(), 'who': s(f.get('who'), 60), 'key': f['key'] if re.fullmatch(r'f[\w-]{20,40}', str(f.get('key') or '')) else key('f')})
    if not out:
        raise Bad(400, 'Add at least one flat')
    if len({f['no'].lower() for f in out}) != len(out):
        raise Bad(400, 'Two flats have the same number')
    return out


def new(d):
    b = {'v': 1, 'id': uid() + uid(), 'name': s(d.get('name'), 80) or 'Our building', 'place': s(d.get('place'), 60), 'builder': s(d.get('builder'), 80), 'at': stamp(), 'keys': {'c': key('c'), 'b': key('b')},
         'flats': flats([{'no': '1'}] if d.get('case') else d.get('flats')), 'dates': {e: when((d.get('dates') or {}).get(e)) for e in EVENTS}, 'terms': {}, 'paid': [], 'stages': {}, 'photos': [], 'snags': [], 'talk': [], 'ready': {}, 'offers': [], 'meet': {}, 'paper': '', 'log': []}
    if d.get('paper'):
        try:
            b['terms'], b['paper'] = papers.terms(d['paper']), d['paper']
        except StopIteration:
            raise Bad(400, 'Unknown paper')
    if d.get('case'):                                                         # a real society from a court paper: only what the paper says
        try:
            c, b['terms'] = papers.case(d['case'])
        except StopIteration:
            raise Bad(400, 'The paper does not give enough to open this building')
        per = c.get('per', 4)
        b.update(name=c['name'], place=c['area'], case=c['id'], state=c['state'], builder=c.get('builder', ''), end=c['end'], dates={**b['dates'], **c['dates']}, meet=dict(c.get('meet') or {}), flats=flats([{'no': f'{i // per + 1}{i % per + 1:02d}' if per > 4 else str(i + 1), 'floor': i // per + 1} for i in range(c['flats'])]))
    if d.get('address'):                                                      # the full address from Google Maps, when it was picked there
        b['address'] = s(d.get('address'), 200)
    if re.fullmatch(r'[1-9]\d{5}', str(d.get('pin') or '')):
        b['pin'] = str(d['pin'])
    if isinstance(d.get('spot'), list) and len(d['spot']) == 2:                # the building picked on the map
        b['spot'] = [num(d['spot'][0], 6, 38, 'Latitude'), num(d['spot'][1], 68, 98, 'Longitude')]
    log(b, 'c', None, 'new', {'name': b['name'], 'flats': len(b['flats'])})
    return b


stamp = lambda: datetime.now(timezone.utc).isoformat(timespec='seconds')


def log(b, role, flat, what, d):
    prev = b['log'][-1]['h'] if b['log'] else ''
    e = {'at': stamp(), 'by': role, 'flat': flat and flat['no'], 'do': what, 'd': d}
    e['h'] = hashlib.sha256((prev + json.dumps(e, sort_keys=True, ensure_ascii=False)).encode()).hexdigest()
    b['log'].append(e)


def whole(b):
    """True when no line of the history was changed, removed or put in later."""
    prev = ''
    for e in b['log']:
        x = {k: v for k, v in e.items() if k != 'h'}
        if hashlib.sha256((prev + json.dumps(x, sort_keys=True, ensure_ascii=False)).encode()).hexdigest() != e['h']:
            return False
        prev = e['h']
    return True


def missing(b):
    """What the agreement leaves out, and what looks weak. Every line says where the rule comes from."""
    out, T = [], b['terms']
    for k, w, rule, paper in papers.CHECKS:
        p = T.get('rent' if k == 'up' else k)
        have = bool(p and p['v'].get('up')) if k == 'up' else bool(p)
        weak = ''
        if have and k == 'months' and p['v']['amt'] > 36:
            weak = 'long'
        if have and k == 'guarantee' and b['flats']:
            r = T.get('rent')
            m = sum(money.rent(r['v'], f, 0) for f in b['flats']) if r else 0
            if m and p['v']['amt'] / m < 12:
                weak = 'thin'
        if have and p['v'].get('note') and k != 'up':
            weak = 'words'
        ex = next(x for x in papers.PAPERS if x['id'] == paper)['terms']['rent' if k == 'up' else k]
        out.append({'k': k, 'w': w, 's': 'weak' if weak else 'have' if have else 'miss', 'why': weak, 'rule': rule, 'paper': paper, 'ex': {'v': ex[0], 'clause': ex[1]}, 'clause': p['clause'] if p else ''})
    return out


def view(b, role, flat, today=None):
    """What this person may see. Names, rents people really pay and the neighbours' sums stay with the committee."""
    today = today or date.today()
    soc = money.society(b, today)
    F, tot = [], {'left': 0, 'came': 0, 'said': 0, 'interest': 0, 'no': 0, 'ask': 0}
    for f in b['flats']:
        L = money.rows(b, f, today)
        o = {'id': f['id'], 'no': f['no'], 'floor': f['floor'], 's': money.state(L)}
        i = money.interest(b, L)
        left, came = sum(r['left'] for r in L), sum(r['came'] for r in L)
        for k, x in (('left', left), ('came', came), ('interest', i), ('no', sum(r['left'] for r in L if r['s'] in ('no', 'part'))), ('said', sum(r['left'] for r in L if r['s'] == 'said')), ('ask', sum(r['left'] for r in L if r['s'] == 'ask'))):
            tot[k] += x
        mine = role == 'f' and flat and f['id'] == flat['id']
        if role in 'cb' or mine:
            o.update(area=f['area'], kind=f['kind'], left=left, came=came, interest=i, rows=L, days=max([r['days'] for r in L if r['s'] != 'came'] or [0]))
        if role == 'c' or mine:
            o['who'] = f['who']
        if role == 'c':
            o['key'] = f['key']
        if mine or role == 'c':
            o['docs'] = f.get('docs', {})
            for k in ('got', 'real'):
                if k in f:
                    o[k] = f[k]
        F.append(o)
    a = money.val(b, 'area')
    out = {'role': role, 'flat': flat and flat['id'], 'today': today.isoformat(), **{k: b[k] for k in ('id', 'name', 'place', 'builder', 'dates', 'stages', 'ready', 'paper', 'photos')}, 'terms': b['terms'], 'flats': F, 'society': soc, 'total': tot,
           'check': missing(b), 'whole': whole(b), 'lines': len(b['log']), 'print': b['log'][-1]['h'][:16] if b['log'] else '',
           'snags': [x for x in b['snags'] if role in 'cb' or (flat and x['flat'] == flat['id'])], 'talk': [x for x in b['talk'] if role == 'c' or x['to'] == 'all' or (role == 'b' and x['to'] == 'b') or (flat and x.get('flat') == flat['id'])][-60:],
           'record': record(b, today), 'newArea': a, 'rera': b.get('rera', ''), 'steps': b.get('steps', {}), 'issues': [x for x in b.get('issues', []) if role in 'cb' or (flat and x['flat'] == flat['id'])][-80:], 'case': b.get('case', ''), 'spot': b.get('spot'), 'address': b.get('address', ''), 'pin': b.get('pin', '')}
    if role == 'c':
        out.update(keys=b['keys'], offers=b['offers'], worth=[money.offer(o, next((p['flats'] or None for p in papers.PAPERS if p['id'] == o['src']), None) if o['src'] else len(b['flats']), sum(f['area'] for f in b['flats']) / len(b['flats'])) for o in b['offers']], meet=b['meet'], need=money.meeting(len(b['flats']), b['meet'].get('present'), b['meet'].get('yes'), papers.LAWS.get(b.get('state', ''))), law=papers.LAWS.get(b.get('state', '')))
    if role in 'cf':
        out['log'] = [e for e in b['log'] if role == 'c' or not e['flat'] or (flat and e['flat'] == flat['no'])][-200:]
    return out


def record(b, today):
    """The builder's record in plain counts, from what families marked."""
    on = late = no = n = 0
    for f in b['flats']:
        for r in money.rows(b, f, today):
            if r['k'] != 'rent' or not r['due'] or r['due'] > today.isoformat():
                continue
            n += 1
            if r['s'] == 'came':
                gap = (money.day(r.get('on')) - money.day(r['due'])).days if r.get('on') else 0
                on, late = on + (gap <= 7), late + (gap > 7)
            elif r['s'] in ('no', 'part'):
                no += 1
    return {'due': n, 'on': on, 'late': late, 'no': no, 'open': n - on - late - no}


def find(b, i):
    f = next((f for f in b['flats'] if f['id'] == i), None)
    if not f:
        raise Bad(404, 'That flat is not in this building')
    return f


def act(b, role, flat, c):
    """One change. Every rule about who may do it is here, not on the screen."""
    do = c.get('do')

    def only(*r):
        if role not in r:
            raise Bad(403, {'c': 'Only the committee can do this', 'f': 'Only the family can do this', 'b': 'Only the builder can do this'}[r[0]])

    if do == 'setup':
        only('c')
        old = {f['id']: f for f in b['flats']}
        b['name'], b['place'], b['builder'] = s(c.get('name'), 80) or b['name'], s(c.get('place'), 60), s(c.get('builder'), 80)
        if c.get('flats') is not None:
            L = flats(c['flats'])
            for f in L:
                if f['id'] in old:
                    f['key'] = old[f['id']]['key']
                    f.update({k: old[f['id']][k] for k in ('got', 'real') if k in old[f['id']]})
            gone = set(old) - {f['id'] for f in L}
            if any(p['flat'] in gone for p in b['paid']):
                raise Bad(400, 'A flat with payments cannot be removed')
            b['flats'] = L
        log(b, role, None, 'setup', {'name': b['name'], 'flats': len(b['flats'])})
    elif do == 'dates':
        only('c')
        D = {e: when(c['dates'].get(e, b['dates'].get(e)) if isinstance(c.get('dates'), dict) else '') for e in EVENTS}
        if D['handover'] and D['keys'] and D['keys'] < D['handover']:
            raise Bad(400, 'The keys cannot come before leaving home')
        ch = {e: D[e] for e in EVENTS if D[e] != b['dates'].get(e)}
        b['dates'] = D
        log(b, role, None, 'dates', ch)
    elif do == 'terms':
        only('c')
        T = c.get('terms') or {}
        for k, p in list(T.items())[:20]:
            if p is None:
                b['terms'].pop(k, None)
            else:
                b['terms'][k] = term(k, p)
        b['paper'] = '' if c.get('own') else b['paper']
        log(b, role, None, 'terms', {k: (p and {'v': b['terms'][k]['v'], 'ok': b['terms'][k]['ok']}) for k, p in T.items()})
    elif do in ('got', 'no', 'said', 'undo'):
        f = flat if role == 'f' else find(b, c.get('flat'))
        k, m = c.get('k'), num(c.get('m') or 0, 0, 240, 'Month')
        if k not in money.KINDS:
            raise Bad(400, 'Unknown payment')
        if do == 'said':
            only('b')
        elif role == 'b':
            raise Bad(403, 'Only the family or the committee can say if money came')
        row = next((r for r in money.rows(b, f, date.today()) if r['k'] == k and r['m'] == m), None)
        if not row:
            raise Bad(400, 'Nothing is due for that month yet')
        same = lambda p: p['flat'] == f['id'] and p['k'] == k and p['m'] == m
        if do == 'undo':
            b['paid'] = [p for p in b['paid'] if not (same(p) and p['by'] == role)]
        else:
            amt = num(c.get('amt') if c.get('amt') is not None else row['amt'] - (row['came'] if do == 'got' else 0), 0, 1e9, 'Amount') if do != 'no' else 0
            if do == 'got' and row['came'] >= row['amt']:
                return 'same'                                                 # a double tap counts once
            on = when(c.get('on')) or date.today().isoformat()
            if on > date.today().isoformat():
                raise Bad(400, 'That date has not come yet')
            b['paid'] = [p for p in b['paid'] if not (same(p) and (p['s'] == 'no' or p['s'] == do == 'said'))]
            b['paid'].append({'flat': f['id'], 'k': k, 'm': m, 'amt': amt, 's': do, 'by': role, 'on': on, 'at': stamp(), **({'ref': s(c.get('ref'), 40)} if do == 'said' else {})})
            if len(b['paid']) > 30000:
                raise Bad(400, 'This book is full')
        log(b, role, f, do, {'k': k, 'm': m, 'due': row['due'], **({'amt': b['paid'][-1]['amt'], 'on': b['paid'][-1]['on']} if do != 'undo' else {}), **({'ref': s(c.get('ref'), 40)} if do == 'said' else {})})
    elif do == 'many':                                                       # 'everything up to this month came'
        only('f', 'c')
        f = flat if role == 'f' else find(b, c.get('flat'))
        L = [r for r in money.rows(b, f, date.today()) if r['left'] and r['s'] not in ('no', 'part') and r['due'] <= (when(c.get('to')) or date.today().isoformat())]
        for r in L:
            b['paid'] = [p for p in b['paid'] if not (p['flat'] == f['id'] and p['k'] == r['k'] and p['m'] == r['m'])]
            b['paid'].append({'flat': f['id'], 'k': r['k'], 'm': r['m'], 'amt': r['amt'], 's': 'got', 'by': role, 'on': r['due'], 'at': stamp()})
        log(b, role, f, 'many', {'n': len(L), 'sum': sum(r['amt'] for r in L)})
    elif do == 'real':
        only('f')
        flat['real'] = num(c.get('amt') or 0, 0, 5e6, 'Rent you pay')         # private: not written in the history
    elif do == 'stage':
        only('c', 'b')
        k = c.get('k')
        if k not in STAGES:
            raise Bad(400, 'Unknown stage')
        d = when(c.get('on'))
        x = b['stages'].setdefault(k, {})
        x[role] = d
        log(b, role, None, 'stage', {'k': k, 'on': d})
    elif do == 'photo':
        if not re.fullmatch(r'[0-9a-f]{8}', str(c.get('id') or '')):
            raise Bad(400, 'Send the photo first')
        if len(b['photos']) >= 60:
            raise Bad(400, 'This building has 60 photos already')
        p = {'id': c['id'], 'k': c['k'] if c.get('k') in STAGES else '', 'on': when(c.get('on')) or date.today().isoformat(), 'note': s(c.get('note'), 140), 'by': role, 'flat': flat and flat['no'], 'hash': s(c.get('hash'), 64)}
        b['photos'].append(p)
        log(b, role, flat, 'photo', {x: p[x] for x in ('id', 'k', 'on', 'note', 'hash')})
    elif do == 'snag':
        only('f', 'c')
        f = flat or find(b, c.get('flat'))
        if not s(c.get('what')):
            raise Bad(400, 'Write what is wrong')
        b['snags'].append({'id': uid(), 'flat': f['id'], 'no': f['no'], 'what': s(c.get('what'), 160), 'on': date.today().isoformat(), 's': 'open'})
        log(b, role, f, 'snag', {'what': s(c.get('what'), 160)})
    elif do == 'fixed':
        x = next((x for x in b['snags'] if x['id'] == c.get('id')), None)
        if not x or (role == 'f' and x['flat'] != flat['id']):
            raise Bad(404, 'Not found')
        x['s'] = 'said' if role == 'b' else 'open' if c.get('no') else 'done'
        log(b, role, find(b, x['flat']), 'fixed', {'what': x['what'], 's': x['s']})
    elif do == 'size':
        f = flat if role == 'f' else find(b, c.get('flat'))
        only('f', 'c')
        f['got'] = num(c.get('area') or 0, 0, 9000, 'Measured area')
        log(b, role, f, 'size', {'area': f['got']})
    elif do == 'ready':
        only('c')
        if c.get('k') not in READY:
            raise Bad(400, 'Unknown check')
        b['ready'][c['k']] = bool(c.get('on'))
        log(b, role, None, 'ready', {'k': c['k'], 'on': bool(c.get('on'))})
    elif do == 'meet':
        only('c')
        b['meet'] = {**({'on': when(c.get('on'))} if c.get('on') else {}), **{k: num(c[k], 0, 300, 'Members') for k in ('present', 'yes') if c.get(k) is not None}}
        log(b, role, None, 'meet', b['meet'])
    elif do == 'offer':
        only('c')
        if len(b['offers']) >= 8:
            raise Bad(400, 'Eight offers are enough to compare')
        T = {k: term(k, {'v': v})['v'] for k, v in (c.get('terms') or {}).items()}
        if 'rent' not in T:
            raise Bad(400, 'Add the monthly rent')
        b['offers'].append({'id': uid(), 'name': s(c.get('name'), 60) or 'Builder', 'rera': s(c.get('rera'), 20), 'terms': T, 'src': c['src'] if c.get('src') in {p['id'] for p in papers.PAPERS} else ''})
        log(b, role, None, 'offer', {'name': b['offers'][-1]['name']})
    elif do == 'unoffer':
        only('c')
        b['offers'] = [o for o in b['offers'] if o['id'] != c.get('id')]
        log(b, role, None, 'unoffer', {})
    elif do == 'saidall':                                                    # the builder paid every family for one month, with one bank reference
        only('b')
        k, m, ref = c.get('k') or 'rent', num(c.get('m') or 0, 0, 240, 'Month'), s(c.get('ref'), 40)
        if k not in money.KINDS:
            raise Bad(400, 'Unknown payment')
        if not ref:
            raise Bad(400, 'Add the bank reference')
        on, n, tot = when(c.get('on')) or date.today().isoformat(), 0, 0
        if on > date.today().isoformat():
            raise Bad(400, 'That date has not come yet')
        for f in b['flats']:
            row = next((r for r in money.rows(b, f, date.today()) if r['k'] == k and r['m'] == m), None)
            if not row or not row['left'] or row['s'] == 'came':
                continue
            b['paid'] = [p for p in b['paid'] if not (p['flat'] == f['id'] and p['k'] == k and p['m'] == m and p['s'] == 'said')]
            b['paid'].append({'flat': f['id'], 'k': k, 'm': m, 'amt': row['left'], 's': 'said', 'by': role, 'on': on, 'at': stamp(), 'ref': ref})
            n, tot = n + 1, tot + row['left']
        if not n:
            raise Bad(400, 'Nothing is open for that month')
        log(b, role, None, 'saidall', {'k': k, 'm': m, 'n': n, 'sum': tot, 'ref': ref})
    elif do == 'doc':
        only('f')
        if c.get('k') not in DOCS:
            raise Bad(400, 'Unknown paper')
        flat.setdefault('docs', {})[c['k']] = bool(c.get('on'))
        log(b, role, flat, 'doc', {'k': c['k'], 'on': bool(c.get('on'))})
    elif do == 'issue':
        only('f', 'c')
        f = flat or find(b, c.get('flat'))
        if not s(c.get('text')):
            raise Bad(400, 'Write what is wrong')
        L = b.setdefault('issues', [])
        if len(L) >= 400:
            raise Bad(400, 'This building has 400 issues already')
        L.append({'id': uid(), 'flat': f['id'], 'no': f['no'], 'kind': c['kind'] if c.get('kind') in ISSUES else 'other', 'text': s(c.get('text'), 300), 'on': date.today().isoformat(), 's': 'open', 'reply': '', 'by': role})
        log(b, role, f, 'issue', {'kind': L[-1]['kind'], 'text': L[-1]['text']})
    elif do in ('reply', 'close'):
        x = next((x for x in b.get('issues', []) if x['id'] == c.get('id')), None)
        if not x or (role == 'f' and x['flat'] != flat['id']):
            raise Bad(404, 'Not found')
        if do == 'reply':
            only('b', 'c')
            if not s(c.get('text')):
                raise Bad(400, 'Write the answer')
            x.update(reply=s(c.get('text'), 300), rby=role, ron=date.today().isoformat(), s='answered')
        else:
            only('f', 'c')
            x['s'] = 'open' if c.get('again') else 'closed'
        log(b, role, find(b, x['flat']), do, {'text': x['text'], 's': x['s'], **({'reply': x['reply']} if do == 'reply' else {})})
    elif do == 'step':
        only('c')
        if c.get('k') not in STEPS:
            raise Bad(400, 'Unknown step')
        b.setdefault('steps', {})[c['k']] = when(c.get('on'))
        log(b, role, None, 'step', {'k': c['k'], 'on': b['steps'][c['k']]})
    elif do == 'rera':
        only('b', 'c')
        b['rera'] = s(c.get('no'), 30)
        log(b, role, None, 'rera', {'no': b['rera']})
    elif do == 'say':
        t = s(c.get('text'), 500)
        if not t:
            raise Bad(400, 'Write something first')
        to = c.get('to') if c.get('to') in ('all', 'b', 'c') else 'c'
        b['talk'].append({'at': stamp(), 'by': role, 'no': flat and flat['no'], 'flat': flat and flat['id'], 'to': to, 'text': t})
        b['talk'] = b['talk'][-300:]
        log(b, role, flat, 'say', {'to': to, 'text': t})
    else:
        raise Bad(400, 'Unknown step')
