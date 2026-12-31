"""Real, published papers. Nothing here is invented: each term is a fact from the paper named beside it, in our words."""
L = lambda **k: k
PAPERS = [
    L(id='saikrupa', name='Sai Krupa CHS, Navi Mumbai', what='Redevelopment agreement published on the society\'s own website', url='https://saikrupachs.in/document/Saida.pdf', flats=96, area=0, kind='',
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
CASES = [
    L(id='maruthi', name='Maruthi CHS, Chembur', flats=22, due=73507670, court='Bombay High Court, 16 October 2026, 2026:BHC-OS:22683', url='https://www.livelawbiz.com/pdf_upload/2026/10/19/maruthi-co-operative-707342.pdf',
      steps=[('2013-07-10', 'Agreement signed'), ('2014-06', 'All 22 families have left, expecting new homes in about two years'), ('2018-01-21', 'The agreed time runs out'), ('2026-04-07', 'The society ends the agreement. Unpaid rent: ₹7,35,07,670'), ('2026-10-16', 'The court lets the society bring in a new builder and orders the unpaid rent to be paid')],
      learn='A bare frame stood at ten floors. The families waited twelve years.'),
    L(id='mulund', name='The Mulund Endeavour CHS, Mulund East', flats=None, due=97700000, court='Bombay High Court, 16 February 2026', url='https://future.indiankanoon.org/doc/169693241/',
      steps=[('2016-07-02', 'Agreement signed'), ('2020-01-05', 'Families hand over their homes'), ('2021-01-27', 'First permission to build arrives, a year after they left'), ('2023-01', 'Rent and other payments stop, says the society'), ('2025-02-28', 'The society ends the agreement'), ('2026-02-16', 'The court orders the site to be handed back')],
      learn='They moved out a year before the permission to build came.'),
]
RULE = L(name='Government of Maharashtra directions under Section 79A, 4 July 2019', url='https://maharashtrahousingandbuildinglaws.com/revised-guidelines-for-redevelopment-of-co-operative-society-buildings-in-maharashtra-g-r-dated-4th-july-2019/')
COURT = L(name='Bombay High Court on the bank guarantee, reported 8 July 2026', url='https://www.livelawbiz.com/arbitration/high-court/absence-of-bank-guarantee-no-ground-to-deny-interim-relief-in-redevelopment-arbitration-bombay-high-court-540305')

# what a safe agreement covers: (key, weight, source: rule number of the 2019 directions or '' when it is only good sense, comparison paper)
CHECKS = [('rent', 3, '18.3', 'pantnagar'), ('guarantee', 3, '18.2', 'pantnagar'), ('months', 3, '18.1', 'saikrupa'), ('penalty', 3, '', 'saikrupa'), ('area', 3, '', 'saikrupa'), ('up', 2, '', 'saikrupa'), ('interest', 2, '', 'simla'), ('corpus', 1, '', 'pantnagar'), ('shifting', 1, '', 'saikrupa'),
          ('brokerage', 1, '', 'pantnagar'), ('grace', 1, '', 'saikrupa'), ('short', 2, '', 'saikrupa'), ('defect', 2, '', 'pantnagar'), ('parking', 1, '', 'saikrupa')]


def terms(pid):
    p = next(x for x in PAPERS if x['id'] == pid)
    return {k: {'v': dict(v), 'clause': c, 'quote': '', 'ok': True, 'by': 'paper'} for k, (v, c) in p['terms'].items()}
