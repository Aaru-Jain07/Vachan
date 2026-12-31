"""Every date and rupee Vachan shows is worked out here. No AI touches these sums."""
import calendar
from datetime import date

ONCE = ('shifting', 'brokerage', 'deposit')          # paid once, when the flat is handed over
KINDS = ('rent', *ONCE, 'hardship', 'corpus')


def day(s):
    return date.fromisoformat(s) if s else None


def plus(d, months, on=None):
    """The same day some months later. 31 January plus one month is the last day of February."""
    y, m = divmod(d.month - 1 + months, 12)
    y, m = d.year + y, m + 1
    return date(y, m, min(on or d.day, calendar.monthrange(y, m)[1]))


def full(a, b):
    """Full months from a to b."""
    if b <= a:
        return 0
    n = (b.year - a.year) * 12 + b.month - a.month
    return n - (plus(a, n) > b)


def val(b, k):
    p = b['terms'].get(k)
    return p['v'] if p and p.get('ok') else None


def base(v, flat, b=None):
    """What one flat gets for a promise, before any yearly increase."""
    u = v.get('unit', 'flat')
    if u == 'flat':
        return (v.get('kinds') or {}).get(flat.get('kind'), v['amt'])
    if u == 'sqft':
        return v['amt'] * flat.get('area', 0)
    if u == 'months':                                  # "two months' rent as brokerage"
        r = val(b, 'rent')
        return v['amt'] * base(r, flat, b) if r else 0
    return 0                                           # 'society': goes to the society, not to a flat


def rent(v, flat, m):
    """Rent for month m (0 is the first), with the agreed increases. The last one repeats, unless the paper only names those increases ('once')."""
    amt, up, every = base(v, flat), v.get('up') or [], v.get('every') or 12
    for i in range(m // every):
        if up and (i < len(up) or not v.get('once')):
            amt *= 1 + up[min(i, len(up) - 1)] / 100
    return round(amt)


def ends(b):
    """Promised finish date, and the date after which a delay penalty can start."""
    if b.get('end'):                                   # a court paper that names the finish date itself
        return day(b['end']), day(b['end'])
    v, g = val(b, 'months'), val(b, 'grace')
    start = day(b['dates'].get(v.get('from', 'handover'))) if v else None
    if not start:
        return None, None
    end = plus(start, int(v['amt']))
    return end, plus(end, int(g['amt'])) if g else end


def split(v, amt):
    """[(event, amount)]. 'handover' = leaving the old flat, 'keys' = getting the new one."""
    parts = v.get('parts') or [['handover', 100]]
    return [(e, round(amt * p / 100)) for e, p in parts]


def rows(b, flat, today):
    """Everything promised to one flat that has a date, up to today plus the next rent."""
    out, start, keys = [], day(b['dates'].get('handover')), day(b['dates'].get('keys'))
    got = {}
    for p in b['paid']:
        if p['flat'] == flat['id']:
            got.setdefault((p['k'], p['m']), []).append(p)

    def row(k, m, due, amt):
        L = got.get((k, m), [])
        came = sum(p['amt'] for p in L if p['s'] == 'got')
        said = [p for p in L if p['s'] == 'said']
        no = any(p['s'] == 'no' for p in L)
        late = (today - due).days if due and due <= today else 0
        s = 'came' if came >= amt else 'part' if came else 'no' if no else 'said' if said else 'next' if not due or due > today else 'ask'
        out.append({'k': k, 'm': m, 'due': due.isoformat() if due else None, 'amt': amt, 'came': came, 'left': max(0, amt - came) if due and due <= today else 0, 'days': late if came < amt else 0, 's': s,
                    **({'ref': said[-1].get('ref', '')} if said else {}), **({'on': L[-1]['on']} if L else {})})

    for k in ONCE:
        v = val(b, k)
        if v and start:
            row(k, 0, start, round(base(v, flat, b)))
    for k in ('hardship', 'corpus'):
        v = val(b, k)
        if v and v.get('unit') != 'society':
            for i, (e, a) in enumerate(split(v, base(v, flat, b))):
                row(k, i, day(b['dates'].get(e)), a)
    v = val(b, 'rent')
    if v and start:
        for m in range(241):
            due = plus(start, m, v.get('day')) if m else start
            if (keys and due > keys) or m == 240:
                break
            row('rent', m, due, rent(v, flat, m))
            if due > today:
                break
    return out


def state(L):
    """The colour of a window."""
    P = [r for r in L if r['due'] and r['s'] != 'next']
    if not P:
        return 'wait'
    if any(r['s'] in ('no', 'part') for r in P):
        return 'red'
    if any(r['s'] == 'said' for r in P):
        return 'said'
    return 'ask' if any(r['s'] == 'ask' for r in P) else 'ok'


def interest(b, L):
    """Simple interest on money a family says did not come, only if the agreement gives it."""
    v = val(b, 'interest')
    return round(sum(r['left'] * v['amt'] / 100 * r['days'] / 365 for r in L if r['s'] in ('no', 'part'))) if v else 0


def society(b, today):
    """Dates and sums that belong to the whole society."""
    end, hard = ends(b)
    keys = day(b['dates'].get('keys'))
    till = keys or today
    late = full(end, till) if end else 0
    fine = val(b, 'penalty')
    n = full(hard, till) if hard else 0
    monthly = 0
    r, start = val(b, 'rent'), day(b['dates'].get('handover'))
    if r and start:
        m = max(0, min(239, full(start, today)))
        monthly = sum(rent(r, f, m) for f in b['flats'])
    g = val(b, 'guarantee')
    return {'end': end and end.isoformat(), 'hard': hard and hard.isoformat(), 'late': late, 'fine': n * fine['amt'] if fine else 0, 'fineMonths': n, 'monthly': monthly,
            'cover': round(g['amt'] / monthly, 1) if g and monthly else None}


def stopped(b, today, guarantee, months):
    """If rent stops today: how long the guarantee lasts, and what each family is short by."""
    r, start = val(b, 'rent'), day(b['dates'].get('handover')) or today
    if not r:
        return None
    m0, left, out = full(start, today), guarantee, []
    for i in range(months):
        need = sum(rent(r, f, min(239, m0 + i)) for f in b['flats'])
        use = min(left, need)
        left -= use
        out.append({'d': plus(today, i).isoformat(), 'need': need, 'use': use})
    short = sum(x['need'] - x['use'] for x in out)
    return {'months': out, 'short': short, 'each': round(short / max(1, len(b['flats']))), 'lasts': sum(1 for x in out if x['use'] == x['need']), 'left': left}


def offer(o, flats, area):
    """What one builder's offer is worth to an average flat, over his own promised time.
    flats is None for a published paper that does not say how many homes it covers: then sums that need the number are left out."""
    n, f = flats, {'area': area, 'id': '-'}
    t = o['terms']
    b = {'terms': {k: {'v': v, 'ok': True} for k, v in t.items()}}
    out = {}
    if 'rent' in t:
        out['rent'] = sum(rent(t['rent'], f, m) for m in range(int((t.get('months') or {'amt': 36})['amt'])))
    for k in ('shifting', 'brokerage', 'hardship', 'corpus'):
        if k in t:
            v = t[k]
            if v.get('unit') == 'society' and not n:
                continue
            out[k] = round(v['amt'] / n) if v.get('unit') == 'society' else round(base(v, f, b))
    g = t.get('guarantee')
    first = rent(t['rent'], f, 0) * n if 'rent' in t and n else 0
    size = t.get('area')
    new = None if not size else size['amt'] if size.get('unit') == 'flat' else round(area * (1 + size['amt'] / 100))
    return {'parts': out, 'cash': sum(out.values()), 'cover': round(g['amt'] / first, 1) if g and first else None, 'guarantee': g['amt'] if g else 0, 'area': new,
            'months': (t.get('months') or {}).get('amt'), 'grace': (t.get('grace') or {}).get('amt', 0)}


def meeting(members, present=None, yes=None, law=None):
    """The 4 July 2019 directions: two-thirds must attend and 51% of ALL members must agree. Fractions go up.
    Another state's rule, when a published source gives it (papers.LAWS), sets only the share that must agree."""
    q, a = -(-members * 2 // 3), -(-members * 51 // 100)
    if law:
        n, d = law['yes']; q, a = 0, -(-members * n // d)
    o = {'quorum': q, 'yes': a, 'ask': -(-members // 5)}
    if present is not None:
        o['quorumOk'] = present >= q
    if yes is not None:
        o['yesOk'] = yes >= a
    return o
