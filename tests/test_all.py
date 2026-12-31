import json, os, sys, tempfile, unittest
from datetime import date
os.environ['VACHAN_DB'] = tempfile.mktemp(); os.environ.pop('GEMINI_API_KEY', None); os.environ.pop('GROQ_API_KEY', None)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vachan import app, ask, book, money, papers, reader


def post(p, d): return app.handle('POST', '/api/' + p, json.dumps(d).encode(), '1.1.1.1')
def ok(r): assert r[0] == 200, r; return r[1]
def build(**k): return book.new({'name': 'T', 'paper': 'saikrupa', 'flats': [{'no': '101', 'floor': 1}, {'no': '102', 'floor': 1}], 'dates': {'handover': '2024-01-31'}, **k})


class Money(unittest.TestCase):
    def test_month_ends(self):
        self.assertEqual(money.plus(date(2024, 1, 31), 1), date(2024, 2, 29)); self.assertEqual(money.full(date(2024, 1, 31), date(2024, 2, 28)), 0); self.assertEqual(money.full(date(2024, 1, 15), date(2025, 1, 15)), 12)
    def test_rent_rises_as_written(self):
        v = papers.terms('saikrupa')['rent']['v']; self.assertEqual([money.rent(v, {}, m) for m in (0, 11, 12, 24)], [12000, 12000, 13200, 14520])
        v = papers.terms('kanjur')['rent']['v']; self.assertEqual([money.rent(v, {'kind': '1 BHK'}, m) for m in (0, 11, 22, 40)], [24000, 25200, 28980, 28980])
    def test_simla_rates_match_the_paper(self):
        v = papers.terms('simla')['rent']['v']; f = {'area': 1000}; self.assertEqual([money.rent(v, f, m) for m in (0, 12, 24)], [270000, 283500, 297675])
    def test_finish_and_penalty(self):
        b = build(); s = money.society(b, date(2027, 10, 1)); self.assertEqual((s['end'], s['hard']), ('2027-01-31', '2027-07-31')); self.assertEqual((s['late'], s['fineMonths'], s['fine']), (8, 2, 200000))
    def test_interest_only_when_agreed(self):
        b = build(); r = [{'s': 'no', 'left': 10000, 'days': 365}]; self.assertEqual(money.interest(b, r), 0); b['terms']['interest'] = {'v': {'amt': 12}, 'ok': True}; self.assertEqual(money.interest(b, r), 1200)
    def test_unconfirmed_promise_is_not_counted(self):
        b = build(); b['terms']['rent']['ok'] = False; self.assertFalse([r for r in money.rows(b, b['flats'][0], date(2024, 6, 1)) if r['k'] == 'rent'])
    def test_keys_stop_the_rent(self):
        b = build(); b['dates']['keys'] = '2024-04-05'; self.assertEqual(len([r for r in money.rows(b, b['flats'][0], date(2026, 1, 1)) if r['k'] == 'rent']), 3)
    def test_guarantee_runs_out(self):
        b = build(); s = money.stopped(b, date(2024, 1, 31), 60000, 4); self.assertEqual((s['lasts'], s['short']), (2, 36000))
    def test_meeting(self):
        self.assertEqual({k: money.meeting(96)[k] for k in ('quorum', 'yes', 'ask')}, {'quorum': 64, 'yes': 49, 'ask': 20}); self.assertEqual(money.meeting(22)['yes'], 12)

    def test_real_cases(self):
        from vachan import real
        A = {(t['who'], t['ask']): t['v'] for t in real.tests(date(2026, 12, 31))}; self.assertEqual(A['Sangat Sadan CHS', 'when']['d'], '2025-05-02'); self.assertEqual(A['The Mulund Endeavour CHS', 'early']['n'], 12); self.assertEqual(A['Maruthi CHS', 'each']['a'], 3341258); self.assertEqual(A['Maruthi CHS', 'late']['n'], 107)
        for c in papers.CASES:
            if c['flats']: v = book.view(book.new({'case': c['id']}), 'c', None); self.assertEqual((v['name'], len(v['flats']), v['total']['left']), (c['name'], c['flats'], 0))
        with self.assertRaises(book.Bad): book.new({'case': 'mulund'})


class Reader(unittest.TestCase):
    """Short clauses in the wording, and with the scanning errors, of the published agreements."""
    def one(self, t): return reader.rules(t)
    def test_scan_errors(self):
        r = self.one("6.7 The Developer shall pay a monthly rent of Rs.12,000/- (Rupees Twelve Thousand Only). The aforesaid Rent shall increase @'1 0% per annum after every 12 months.\n6.8 one-time shifting charges of Rs.l5,000/-; and brokerage of Rs. 15,000/-.\n6.10 The Developer shall pay Rs.l,00,00,0001 (Rupees One Crore Only) towards Corpus Fund to the Society.")
        self.assertEqual(r['rent']['v'], {'unit': 'flat', 'amt': 12000, 'up': [10], 'every': 12}); self.assertEqual(r['shifting']['v']['amt'], 15000); self.assertEqual(r['corpus']['v'], {'unit': 'society', 'amt': 1e7}); self.assertEqual(r['rent']['clause'], '6.7'); self.assertEqual(r['corpus']['clause'], '6.10')
    def test_figure_and_words_disagree(self):
        r = self.one('12. The Developer shall furnish a Bank Guarantee of Rs. 75,00,00.000/- (Rupees Seventy-Five Crores only).'); self.assertEqual(r['guarantee']['v']['amt'], 75e7); self.assertEqual(r['guarantee']['v']['note']['figure'], '75,00,00.000')
        r = self.one('9. The Developer shall pay monthly rent of Rs. 25,000/- (Rupees Twenty Two Thousand only) per month.'); self.assertEqual(r['rent']['v']['amt'], 22000); self.assertIn('note', r['rent']['v'])
    def test_published_lines(self):
        from vachan import papers
        p = papers.PAPERS[0]; r = reader.read(p['words'], None)['terms']
        for k in ('rent', 'months', 'grace', 'penalty', 'brokerage', 'shifting', 'deposit', 'corpus', 'guarantee'):
            self.assertEqual(r[k]['v']['amt'], p['terms'][k][0]['amt'], k); self.assertFalse(r[k]['ok'])
    def test_marathi(self):
        r = self.one('५. विकासक प्रत्येक सभासदास दरमहा रु. २५,०००/- भाडे देईल. ६. विकासक बँक हमी रु. ५०,००,०००/- सोसायटीस देईल. ७. इमारतीचे काम ३६ महिन्यांत पूर्ण करेल.'); self.assertEqual((r['rent']['v']['amt'], r['guarantee']['v']['amt'], r['months']['v']['amt']), (25000, 5e6, 36))
    def test_damages_are_not_rent(self):
        r = self.one('5.4 the Developer shall be liable to pay Liquidated Damages amounting to Rs. 100,000/-per month for every month of delay.'); self.assertNotIn('rent', r); self.assertEqual(r['penalty']['v']['amt'], 1e5)
    def test_ai_cannot_invent(self):
        t = '9. The Developers shall pay compensation at the rate of Rs.25000/- per Member per month.'
        say = lambda q, a: {'items': [{'k': 'rent', 'v': {'amt': a, 'unit': 'flat'}, 'quote': q, 'clause': '9'}]}
        self.assertIsNone(reader.proven(say('at the rate of Rs.30000/- per Member per month', 30000)['items'][0], t)); self.assertIsNone(reader.proven(say('at the rate of Rs.25000/- per Member per month', 30000)['items'][0], t)); self.assertTrue(reader.proven(say('at the rate of Rs.25000/- per Member per month', 25000)['items'][0], t))
        out = reader.read(t, lambda p: say('at the rate of Rs.25000/- per Member per month', 25000)); self.assertEqual(out['terms']['rent']['by'], 'both'); self.assertFalse(out['terms']['rent']['ok'])
    def test_names_and_ids_stay_out_of_the_ai(self):
        t = '1. Shri Ramesh Patil, PAN ABCDE1234F, residing at Dadar.\n\n2. Some other line with nothing.\n\n3. More words here only.\n\n9. The Developer shall pay monthly rent of Rs.25,000/- to PAN ABCDE1234F per month.'; p = reader.passages(t); self.assertNotIn('Ramesh', p); self.assertNotIn('ABCDE1234F', p); self.assertIn('25,000', p)


class Book(unittest.TestCase):
    def setUp(self):
        r = ok(post('new', {'name': 'Test', 'paper': 'saikrupa', 'flats': [{'no': '101', 'who': 'A'}, {'no': '102', 'who': 'B'}], 'dates': {'handover': '2026-01-10'}})); self.c = r['key']; v = ok(app.handle('GET', '/api/b/' + self.c, b''))['view']; self.f = v['flats'][0]['key']; self.g = v['flats'][1]['key']; self.b = v['keys']['b']; self.v = v
    def do(self, link, **d): return post("b/" + link, d)
    def test_only_family_says_received(self):
        self.assertEqual(self.do(self.b, do='got', flat=self.v['flats'][0]['id'], k='rent', m=0)[0], 403); ok(self.do(self.b, do='said', flat=self.v['flats'][0]['id'], k='rent', m=0, ref='UTR1')); v = ok(app.handle('GET', '/api/b/' + self.f, b''))['view']; self.assertEqual(next(r for r in v['flats'][0]['rows'] if r['k'] == 'rent')['s'], 'said')
        v = ok(self.do(self.f, do='got', k='rent', m=0))['view']; self.assertEqual(next(r for r in v['flats'][0]['rows'] if r['k'] == 'rent')['s'], 'came')
    def test_double_tap(self):
        self.do(self.f, do='got', k='rent', m=0); v = ok(self.do(self.f, do='got', k='rent', m=0))['view']; self.assertEqual(v['flats'][0]['came'], 12000)
    def test_neighbours_are_private(self):
        s = json.dumps(ok(app.handle('GET', '/api/b/' + self.f, b''))); self.assertNotIn(self.g, s); self.assertNotIn(self.c, s); self.assertNotIn(self.b, s); v = json.loads(s)['view']; self.assertNotIn('who', v['flats'][1]); self.assertNotIn('left', v['flats'][1])
        s = json.dumps(ok(app.handle('GET', '/api/b/' + self.b, b''))); self.assertNotIn('"who"', s); self.assertNotIn(self.f, s)
    def test_history_shows_tampering(self):
        b = build(); book.act(b, 'f', b['flats'][0], {'do': 'no', 'k': 'rent', 'm': 0}); self.assertTrue(book.whole(b)); b['log'][1]['d']['m'] = 3; self.assertFalse(book.whole(b))
    def test_builder_cannot_change_promises(self): self.assertEqual(self.do(self.b, do='terms', terms={'rent': None})[0], 403); self.assertEqual(self.do(self.f, do='dates', dates={})[0], 403)
    def test_bad_input(self):
        self.assertEqual(self.do(self.c, do='terms', terms={'rent': {'v': {'amt': -5}}})[0], 400); self.assertEqual(self.do(self.c, do='dates', dates={'handover': '2026-02-31'})[0], 400); self.assertEqual(app.handle('GET', '/api/b/cxxxxxxxxxxxxxxxxxxxxxxxx', b'')[0], 404); self.assertEqual(self.do(self.f, do='got', k='rent', m=200)[0], 400)
    def test_colours(self):
        v = ok(self.do(self.f, do='no', k='rent', m=0))['view']; self.assertEqual([f['s'] for f in v['flats']], ['red', 'ask'])
    def test_offer_and_ask(self):
        v = ok(self.do(self.c, do='offer', name='X', src='pantnagar', terms={k: p[0] for k, p in papers.PAPERS[1]['terms'].items()}))['view']; self.assertEqual(v['worth'][0]['parts']['rent'], 25000 * 12 + 27500 * 12 + 30250 * 12); self.assertEqual(v['worth'][0]['parts']['brokerage'], 50000); self.assertIsNone(v['worth'][0]['cover'])
        for q in ('माझे किती पैसे बाकी आहेत?', 'मेरा कितना पैसा बाकी है?', 'आमच्या नव्या घराला पार्किंग मिळेल का?'): self.assertRegex(ok(self.do(self.f, q=q, lang='en'))['a'], '[\u0900-\u097f]')   # asked in Marathi or Hindi with the page in English
        self.assertNotIn('है', ok(self.do(self.f, q='आमच्या नव्या घराला पार्किंग मिळेल का?', lang='en'))['a']); self.assertIn('₹', ok(self.do(self.f, q='mera kitna paisa baki hai', lang='hi'))['a']); self.assertIn('6.12' if 0 else 'months', ok(self.do(self.c, q='what if builder stops paying?', lang='en'))['a'])
    def test_practice(self):
        r = ok(post('local', {'new': {'name': 'P', 'paper': 'saikrupa', 'flats': [{'no': '1'}], 'dates': {'handover': '2026-01-01'}}})); r = ok(post('local', {'book': r['book'], 'role': 'f', 'flat': r['book']['flats'][0]['id'], 'cmd': {'do': 'got', 'k': 'rent', 'm': 0}})); self.assertEqual(r['view']['total']['came'], 12000)
    def test_family_and_builder_desks(self):
        F, f0 = self.v['flats'], self.v['flats'][0]['id']
        self.assertEqual(self.do(self.b, do='saidall', k='rent', m=0)[0], 400)                 # needs a bank reference
        ok(self.do(self.b, do='saidall', k='rent', m=0, ref='UTR9'))
        v = ok(app.handle('GET', '/api/b/' + self.c, b''))['view']
        self.assertTrue(all(next(r for r in f['rows'] if r['k'] == 'rent' and r['m'] == 0)['s'] == 'said' for f in v['flats']))
        self.assertEqual(self.do(self.f, do='saidall', k='rent', m=0, ref='X')[0], 403)
        ok(self.do(self.f, do='doc', k='paaa', on=True)); self.assertEqual(self.do(self.f, do='doc', k='nope', on=True)[0], 400)
        v = ok(app.handle('GET', '/api/b/' + self.f, b''))['view']; self.assertTrue(v['flats'][0]['docs']['paaa']); self.assertNotIn('docs', v['flats'][1])
        ok(self.do(self.f, do='issue', kind='rent', text='November rent not in my account'))
        iid = ok(app.handle('GET', '/api/b/' + self.b, b''))['view']['issues'][0]['id']
        self.assertEqual(ok(app.handle('GET', '/api/b/' + self.g, b''))['view']['issues'], [])  # a neighbour does not see it
        self.assertEqual(self.do(self.f, do='reply', id=iid, text='paid')[0], 403)
        ok(self.do(self.b, do='reply', id=iid, text='Sent on 3 Dec, UTR 55'))
        self.assertEqual(self.do(self.g, do='close', id=iid)[0], 404)
        ok(self.do(self.f, do='close', id=iid)); v = ok(app.handle('GET', '/api/b/' + self.c, b''))['view']; self.assertEqual(v['issues'][0]['s'], 'closed'); self.assertEqual(v['issues'][0]['reply'], 'Sent on 3 Dec, UTR 55')
        ok(self.do(self.b, do='rera', no='P51800012345')); self.assertEqual(ok(app.handle('GET', '/api/b/' + self.f, b''))['view']['rera'], 'P51800012345')
        self.assertEqual(self.do(self.f, do='rera', no='x')[0], 403)
        ok(self.do(self.c, do='step', k='pmc', on='2026-02-01')); self.assertEqual(ok(app.handle('GET', '/api/b/' + self.f, b''))['view']['steps']['pmc'], '2026-02-01'); self.assertEqual(self.do(self.f, do='step', k='pmc', on='2026-02-01')[0], 403)

    def test_help(self):
        r = ok(post('help', {'q': 'How many members must agree?'})); self.assertIn('51%', r['a']); self.assertEqual(r['src'][0]['point'], '10(a), 17(d)')
        self.assertIn('20%', ok(post('help', {'q': 'bank guarantee?'}))['a'])
        self.assertIn('2019', ok(post('help', {'q': 'xyz'}))['a'] + ok(post('help', {'q': 'xyz'}))['url'])

    def test_money_words(self): self.assertEqual(ask.inr(73507670), '₹7,35,07,670'); self.assertEqual(ask.inr(999), '₹999')


if __name__ == '__main__': unittest.main()


class Demos(unittest.TestCase):
    def test_cases_across_india_open_with_their_state_rule(self):
        from vachan import papers
        states = {c['state'] for c in papers.CASES}
        self.assertTrue({'MH', 'GJ', 'TN', 'HR', 'KA'} <= states)
        b = book.new({'case': 'patelbaug'}); v = book.view(b, 'c', None)
        self.assertEqual(len(b['flats']), 192); self.assertEqual(v['need']['yes'], 144); self.assertTrue(v['need']['yesOk'])   # 156 of 192 is above 75%
        self.assertEqual(v['law']['pct'], '75%')
        v = book.view(book.new({'case': 'greengardens'}), 'c', None); self.assertEqual(v['need']['yes'], 72)                     # two-thirds of 108
        v = book.view(book.new({'case': 'maruthi'}), 'c', None); self.assertEqual((v['need']['quorum'], v['need']['yes']), (15, 12)); self.assertIsNone(v['law'])
        for c in papers.CASES:
            self.assertTrue(c['url'].startswith('https://') and c['steps'] and c['court'])
