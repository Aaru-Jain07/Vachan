"""Real, published papers. Nothing here is invented: each term is a fact from the paper named beside it, in our words."""
L = lambda **k: k
# Lines copied from the published PDF, Articles 5 and 6, scanning errors and all ("Rs.l5,000", "@'1 0%"). We put the article number at the start of each line.
SAIKRUPA = '''ARTICLE 5
5. That subject to the factors beyond the control of the Developer and any Force Majeure event described in this Agreement, the Developer shall complete the construction work of the Proposed Project within a period of 36 (thirty-six) months plus 6 (six) months grace period from the Handover Date.
However, if the Developer, subject to any Force Majeure event, is unable to complete the construction work of the Proposed Project within 42 months (36 months + 6 months grace period), the Developer shall be liable to pay Liquidated Damages amounting to Rs. 100,000/-per month for every month of delay till the receipt of OC.

ARTICLE 6
6. Rent: The Developer shall pay a monthly rent of Rs.12,000/- (Rupees Twelve Thousand Only). The aforesaid Rent shall increase @'1 0% per annum on the last paid rent after every 12 months.
6. One Time Payment allowances: Upon issuance of the vacation notice of the Property by the Developer, the Developer shall pay the following charges: one time brokerage charges of Rs.15,000/-; one-time to-and-fro shifting charges of Rs.l5,000/-; and Refundable security deposit of Rs.50,000/- for shifting to temporary accommodation.
6. Corpus Fund to the Society: The Developer shall pay an amount of Rs.l,00,00,0001 (Rupees One Crore Only) towards Corpus Fund to the Society.
6. Performance Bank Guarantee: That on execution of this Agreement, the Developer has furnished to the Society unconditional and irrevocable Bank Guarantee of Rs.75,00,000/- (Rupees Seventy Five Lakhs Only)'''
PAPERS = [
    L(id='saikrupa', name='Sai Krupa CHS, Navi Mumbai', what='Redevelopment agreement published on the society\'s own website', url='https://saikrupachs.in/document/Saida.pdf', flats=96, area=0, kind='',
      words=SAIKRUPA,
      terms={'rent': ({'unit': 'flat', 'amt': 12000, 'up': [10], 'every': 12, 'day': 10}, 'Art. 6'), 'brokerage': ({'unit': 'flat', 'amt': 15000}, 'Art. 6'), 'shifting': ({'unit': 'flat', 'amt': 15000}, 'Art. 6'),
             'deposit': ({'unit': 'flat', 'amt': 50000}, 'Art. 6'), 'corpus': ({'unit': 'society', 'amt': 10000000}, 'Art. 6'), 'guarantee': ({'amt': 7500000}, 'Art. 6'), 'months': ({'amt': 36, 'from': 'handover'}, 'Art. 5'),
             'grace': ({'amt': 6}, 'Art. 5'), 'penalty': ({'amt': 100000}, 'Art. 5'), 'area': ({'unit': 'flat', 'amt': 375}, 'Art. 6'), 'short': ({'amt': 12000}, 'Art. 6'), 'defect': ({'amt': 1}, 'Art. 6'), 'parking': ({'amt': 1}, 'Art. 6')}),
    L(id='pantnagar', name='Pantnagar Sethu CHS, Mumbai', what='Alternate accommodation agreement, a draft with some blanks, published with the RERA papers', url='https://img.staticmb.com/mbimages/reradoc/2024/04/03/51363891ProformaofAllotmentletter_2_10.pdf', flats=0, area=0, kind='',
      terms={'rent': ({'unit': 'flat', 'amt': 25000, 'up': [10], 'every': 12}, 'cl. 9'), 'brokerage': ({'unit': 'months', 'amt': 2}, 'cl. 9'), 'shifting': ({'unit': 'flat', 'amt': 20000}, 'cl. 10'),
             'corpus': ({'unit': 'flat', 'amt': 650000, 'parts': [['agreed', 30], ['handover', 30], ['keys', 40]]}, 'cl. 8'), 'guarantee': ({'amt': 5000000}, 'cl. 11(II)'), 'months': ({'amt': 36, 'from': 'handover'}, 'cl. 11(I)'),
             'grace': ({'amt': 6}, 'cl. 11(I)'), 'penalty': ({'amt': 100000}, 'cl. 11(I)'), 'area': ({'unit': 'flat', 'amt': 605}, 'cl. 5'), 'defect': ({'amt': 5}, 'cl. 22'), 'parking': ({'amt': 8}, 'cl. 20')}),
    L(id='simla', name='Simla House CHS, Mumbai', what='Development agreement dated 10.07.2026, execution version, published on the society\'s own website', url='https://simlahousechs.com/wp-content/uploads/2026/07/Final-Development-Agreement-Execution-Version-10.07.2026.pdf', flats=0, area=0, kind='sqft',
      terms={'rent': ({'unit': 'sqft', 'amt': 270, 'up': [5, 5], 'every': 12, 'day': 1, 'once': True}, 'cl. 5C'), 'brokerage': ({'unit': 'sqft', 'amt': 540}, 'cl. 5F'), 'shifting': ({'unit': 'sqft', 'amt': 270}, 'cl. 5E'), 'deposit': ({'unit': 'sqft', 'amt': 540}, 'cl. 5C(viii)'),
             'hardship': ({'unit': 'sqft', 'amt': 3000, 'parts': [['handover', 50], ['keys', 50]]}, 'cl. 5D'), 'guarantee': ({'amt': 750000000, 'note': {'figure': '75,00,00.000', 'words': 'Seventy-Five Crores'}}, 'cl. 12'),
             'months': ({'amt': 36, 'from': 'cc'}, 'cl. 17(viii)'), 'interest': ({'amt': 12}, 'cl. 5C(vii)'), 'area': ({'unit': 'pct', 'amt': 60}, 'cl. 5A(i)')}),
    L(id='kanjur', name='Kanjur Matruchhaya CHS, Mumbai', what='Alternate accommodation agreement, a draft with blanks, published with the RERA papers', url='https://img.staticmb.com/mbimages/reradoc/2024/05/14/51862991ProformaofAllotmentletter_2_7.pdf', flats=0, area=0, kind='1 RK',
      terms={'rent': ({'unit': 'flat', 'amt': 18000, 'kinds': {'1 RK': 18000, '1 BHK': 24000}, 'up': [5, 15], 'every': 11, 'once': True}, 'Recital L'), 'brokerage': ({'unit': 'months', 'amt': 1}, 'Recital L(d)'), 'shifting': ({'unit': 'flat', 'amt': 20000}, 'Recital L(c)'),
             'months': ({'amt': 30, 'from': 'cc'}, 'Recital L(e)'), 'defect': ({'amt': 5}, 'Annexure A')}),
]
# Real societies. Dates written as year-month in the paper are counted from the last day of that month, so no sum is ever too high.
# 'spot' is the society's own building when it is on the public map (exact), otherwise its neighbourhood.
CASES = [
    L(id='maruthi', name='Maruthi CHS', area='Chembur, Mumbai', spot=[19.05482, 72.89797], exact=False, flats=22, builder='', due=73507670, dates={'agreed': '2013-07-10', 'handover': '2014-06-30'}, end='2018-01-21', terms={}, court='Bombay High Court, 16 October 2026, 2026:BHC-OS:22683', url='https://www.livelawbiz.com/pdf_upload/2026/10/19/maruthi-co-operative-707342.pdf',
      steps=[('2013-07-10', 'Agreement signed'), ('2014-06', 'All 22 families have left, expecting new homes in about two years'), ('2018-01-21', 'The agreed time runs out'), ('2026-04-07', 'The society ends the agreement. Unpaid rent: \u20b97,35,07,670'), ('2026-10-16', 'The court lets the society bring in a new builder and orders the unpaid rent to be paid')]),
    L(id='goregaon', name='Goregaon Pearl CHS', area='Siddharth Nagar, Goregaon West, Mumbai', spot=[19.15183, 72.84345], exact=True, flats=60, builder='', due=70853695, dates={'agreed': '2007-09-26', 'handover': '2007-12-31'}, end='', terms={'guarantee': ({'amt': 50000000}, 'judgment')}, court='Bombay High Court, 30 March 2026, Commercial Arbitration Petition 354 of 2024', url='https://squarefeatindia.substack.com/p/bombay-hc-upholds-goregaon-pearl',
      steps=[('2007-09-26', 'Agreement signed'), ('2007-12', 'Families hand over their homes'), ('2011-08', 'The city stops the work'), ('2018-06-09', 'The society ends the agreement'), ('2023-06-24', 'Award for the society: \u20b97,08,53,695 for unpaid rent, interest and costs'), ('2026-03-30', 'The High Court upholds that award, and tells the society to refund what the builder paid for extra building rights')]),
    L(id='sangat', name='Sangat Sadan CHS', area='Nahur, Mumbai', spot=[19.15913, 72.94644], exact=False, flats=20, builder='', due=5392556, dates={'agreed': '2020-09-30', 'handover': '2021-09-30', 'cc': '2022-05-02'}, end='', terms={'months': ({'amt': 30, 'from': 'cc'}, 'order'), 'grace': ({'amt': 6}, 'order')}, court='Bombay High Court, reported 2 November 2026, (2026) ibclaw.in 6308 HC', url='https://ibclaw.in/bombay-high-court-orders-transit-rent-in-stalled-society-redevelopment-dispute/',
      steps=[('2020-09-30', 'Agreement signed'), ('2021-09', 'Families hand over their homes'), ('2022-05-02', 'First permission to build'), ('2023-12', 'Work stops, says the society'), ('2025-02', 'Rent stops, says the society'), ('2025-10', 'The society ends the agreement'), ('2026-11-02', 'Reported: the court orders \u20b953,92,556 of unpaid rent and the site back')]),
    L(id='mulund', name='The Mulund Endeavour CHS', area='Mulund East, Mumbai', spot=[19.17047, 72.96104], exact=False, flats=None, builder='', due=97700000, dates={'agreed': '2016-07-02', 'handover': '2020-01-05', 'cc': '2021-01-27'}, end='2025-01-26', terms={}, court='Bombay High Court, 16 February 2026', url='https://future.indiankanoon.org/doc/169693241/',
      steps=[('2016-07-02', 'Agreement signed'), ('2020-01-05', 'Families hand over their homes'), ('2021-01-27', 'First permission to build arrives, a year after they left'), ('2023-01', 'Rent and other payments stop, says the society'), ('2025-02-28', 'The society ends the agreement'), ('2026-02-16', 'The court orders the site to be handed back')]),
    L(id='shivmurti', name='Chembur Shivmurti CHS', area='Subhash Nagar, Chembur, Mumbai', spot=[19.05796, 72.90557], exact=False, flats=36, builder='', due=0, dates={'agreed': '2007-10-25'}, end='', terms={}, court='Bombay High Court, 18 November 2026', url='https://www.freepressjournal.in/mumbai/bombay-hc-allows-chembur-society-redevelopment-says-members-cannot-be-made-to-wait-over-15-year-old-dispute',
      steps=[('2007-10-25', 'Agreement signed'), ('2019-08-08', 'The society ends the agreement and picks a new builder'), ('2025-07-31', 'MahaRERA freezes the project'), ('2026-01-06', 'The freeze is lifted'), ('2026-11-18', 'The High Court lets the new builder go ahead')]),
    L(id='pritam', name='Pritam Sadan', area='Ideal Colony, Kothrud, Pune', spot=[18.51011, 73.81716], exact=False, flats=18, builder='', due=0, dates={'agreed': '2026-03-31', 'cc': '2025-08-13', 'handover': '2026-05-31'}, end='', terms={}, court='Bombay High Court, 5 November 2026, 2026:BHC-AS:45405', url='https://www.legalrepublic.in/high-courts/bombay-hc/pritam-sadan-society-v-jyotsna-rajopadhya-bombay-hc-redevelopment-holdout-mandatory-injunction/',
      steps=[('2018-07-29', 'Members decide to redevelop'), ('2022-07-20', '17 of 18 members choose the builder'), ('2026-03-31', 'Agreement signed'), ('2026-05-31', '17 of 18 families have left and rent is being paid'), ('2026-11-05', 'The court orders the last flat to be handed over')]),
]
SPOTS = {'saikrupa': ([19.0610, 73.0100], False, 'Sector 10, Sanpada, Navi Mumbai'), 'pantnagar': ([19.08333, 72.91150], False, 'Pant Nagar, Ghatkopar East, Mumbai'), 'simla': ([18.95888, 72.80223], True, 'Nepean Sea Road, Mumbai'), 'kanjur': ([19.1300, 72.9280], False, 'Kanjurmarg, Mumbai')}


def case(cid):
    c = next(x for x in CASES if x['id'] == cid)
    if not c['flats']:
        raise StopIteration
    return c, {k: {'v': dict(v), 'clause': cl, 'quote': '', 'ok': True, 'by': 'paper'} for k, (v, cl) in c['terms'].items()}


RULE = L(name='Government of Maharashtra directions under Section 79A, 4 July 2019', url='https://maharashtrahousingandbuildinglaws.com/revised-guidelines-for-redevelopment-of-co-operative-society-buildings-in-maharashtra-g-r-dated-4th-july-2019/')
COURT = L(name='Bombay High Court on the bank guarantee, reported 8 July 2026', url='https://www.livelawbiz.com/arbitration/high-court/absence-of-bank-guarantee-no-ground-to-deny-interim-relief-in-redevelopment-arbitration-bombay-high-court-540305')

# what a safe agreement covers: (key, weight, source: rule number of the 2019 directions or '' when it is only good sense, comparison paper)
CHECKS = [('rent', 3, '18.3', 'pantnagar'), ('guarantee', 3, '18.2', 'pantnagar'), ('months', 3, '18.1', 'saikrupa'), ('penalty', 3, '', 'saikrupa'), ('area', 3, '', 'saikrupa'), ('up', 2, '', 'saikrupa'), ('interest', 2, '', 'simla'), ('corpus', 1, '', 'pantnagar'), ('shifting', 1, '', 'saikrupa'),
          ('brokerage', 1, '', 'pantnagar'), ('grace', 1, '', 'saikrupa'), ('short', 2, '', 'saikrupa'), ('defect', 2, '', 'pantnagar'), ('parking', 1, '', 'saikrupa')]


def terms(pid):
    p = next(x for x in PAPERS if x['id'] == pid)
    return {k: {'v': dict(v), 'clause': c, 'quote': '', 'ok': True, 'by': 'paper'} for k, (v, c) in p['terms'].items()}
