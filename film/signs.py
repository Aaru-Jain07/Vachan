from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1400,'height':2000}); g.goto('file:///home/claude/film/signs.html'); g.wait_for_timeout(600)
    for i in ['kirana','med','tailor','soc','chai','xerox']: g.locator('#'+i).screenshot(path=f'tx/{i}.png')
from PIL import Image
for l in('leaf_mango','leaf_neem'): Image.open(f'/home/claude/vachan/web/tex/{l}.webp').save(f'tx/{l}.png')
