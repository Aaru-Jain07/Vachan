"""Vachan's own sums, run on real societies and real agreements. Every input is in the paper named beside it; every answer is worked out here."""
from datetime import date

from . import book, money, papers


def tests(today=None):
    today, out = today or date.today(), []

    def add(who, url, given, ask, k, **v):
        out.append({'who': who, 'url': url, 'given': given, 'ask': ask, 'k': k, 'v': v})
    for c in papers.CASES:
        d = {k: date.fromisoformat(x) for k, x in c['dates'].items()}
        fake = {'dates': c['dates'], 'end': c['end'], 'terms': {k: {'v': v, 'ok': True} for k, (v, _) in c['terms'].items()}}
        end, hard = money.ends(fake)
        if d.get('handover') and d.get('cc') and d['cc'] > d['handover']:
            add(c['name'], c['url'], ['handover', next((s[0] for s in c['steps'] if s[0] == c['dates']['handover'][:7]), c['dates']['handover']), 'cc', c['dates']['cc']], 'early', 'gap', n=money.full(d['handover'], d['cc']))
        if c['terms'].get('months'):
            add(c['name'], c['url'], ['cc', c['dates']['cc'], 'months', c['terms']['months'][0]['amt'], 'grace', c['terms']['grace'][0]['amt']], 'when', 'date', d=hard.isoformat())
        elif end:
            add(c['name'], c['url'], ['end', c['end']], 'late', 'late', n=money.full(end, today))
        if c['due'] and c['flats']:
            add(c['name'], c['url'], ['award' if c['id'] == 'goregaon' else 'due', c['due'], 'homes', c['flats']], 'each', 'money', a=round(c['due'] / c['flats']))
    T = {p['id']: p for p in papers.PAPERS}
    p = T['saikrupa']; b = {'terms': papers.terms('saikrupa'), 'dates': {'handover': '2024-01-31'}, 'flats': [{} for _ in range(p['flats'])]}
    v = b['terms']['rent']['v']; add(p['name'], p['url'], ['rent', v['amt'], 'up', 10], 'third', 'money', a=money.rent(v, {}, 24))
    s = money.society(b, date(2024, 2, 1)); add(p['name'], p['url'], ['guarantee', b['terms']['guarantee']['v']['amt'], 'homes', p['flats'], 'rent', v['amt']], 'cover', 'cover', n=s['cover'])
    p = T['simla']; n = p['terms']['guarantee'][0]['note']; add(p['name'], p['url'], ['figure', n['figure'], 'words', n['words']], 'match', 'differ')
    p = T['simla']; v = p['terms']['rent'][0]; add(p['name'], p['url'], ['sqft', 270, 'size', 1000, 'up', 5], 'third', 'money', a=money.rent(v, {'area': 1000}, 24))
    return out
