"""Browser checks against the release served over loopback."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
import csv
from datetime import date

root = Path(__file__).resolve().parents[1]
server = ThreadingHTTPServer(('127.0.0.1', 0), partial(SimpleHTTPRequestHandler, directory=str(root/'src')))
Thread(target=server.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{server.server_port}'
rows = []
def check(name, success, ac_id=''):
    rows.append([f'T-{len(rows)+1:02}', ac_id, 'local-browser', name, 'True', str(success), 'PASS' if success else 'FAIL', date.today(), 'scripts/check_site.py', ''])
    assert success, name

try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='msedge')
        page = browser.new_page(viewport={'width':1280,'height':800})
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.on('console', lambda msg: errors.append(msg.text) if msg.type=='error' else None)
        page.goto(url)
        page.locator('h1').wait_for()
        check('All eight assessed sections exist', page.locator('[data-section]').count()==8)
        check('Three HTTPS project links', page.locator('#projects a').count()==3 and page.locator('#projects a').evaluate_all('(links)=>links.every(a=>a.href.startsWith("https://"))'), 'AC-03')
        for lang,title in [('en','Projects'),('kk','Жобалар'),('ru','Проекты')]:
            page.get_by_test_id('lang-'+lang).click()
            page.wait_for_function('(v)=>document.documentElement.lang===v',arg=lang)
            check('Language '+lang, page.locator('#projects h2').inner_text()==title and page.evaluate('document.title.length>5 && document.querySelector("meta[name=description]").content.length>10'), 'AC-01')
        check('Every internal link has a target', page.locator('a[href^="#"]').evaluate_all('(links)=>links.every(a=>document.getElementById(a.hash.slice(1)))'))
        check('Desktop fits viewport',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        page.screenshot(path=str(root/'docs/evidence/desktop.png'))
        page.set_viewport_size({'width':375,'height':812})
        check('Mobile fits viewport',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        page.get_by_test_id('menu').click()
        page.locator('nav a[href="#education"]:visible').click()
        check('Mobile section navigation',page.url.endswith('#education'), 'AC-04')
        check('Education and five completed courses', page.locator('[data-section="subjects"] li').count()==5 and page.locator('#education').inner_text().find('KBTU')>=0 and page.locator('#education').inner_text().find('24')>=0, 'AC-02')
        check('Public contact links and privacy',page.locator('#contact a').count()==3 and bool(page.locator('[data-section="privacy"]').inner_text()), 'AC-05')
        check('Activity and career goal',bool(page.locator('[data-section="activities"]').inner_text()) and bool(page.locator('[data-section="plans"]').inner_text()), 'AC-06')
        check('Current role', 'ONMI KZ' in page.locator('#experience').inner_text() and 'E-commerce Data Manager' in page.locator('#experience').inner_text(), 'AC-08')
        page.emulate_media(reduced_motion='reduce')
        page.reload()
        page.locator('.lead').wait_for()
        check('Reduced motion displays introduction',bool(page.locator('.lead').inner_text()), 'AC-07')
        page.evaluate('scrollTo(0,0)')
        page.screenshot(path=str(root/'docs/evidence/mobile.png'))
        check('No runtime errors: '+str(errors),not errors)
        for width in (1280, 375):
            page.set_viewport_size({'width':width, 'height':800})
            for anchor in ('intro','contact'):
                page.locator('#'+anchor).scroll_into_view_if_needed()
                check(f'Fixed grid at {anchor}, {width}px', page.locator('.terrain').evaluate('(el)=>{const r=el.getBoundingClientRect();return r.top===0 && r.left===0 && r.width===innerWidth && r.height===innerHeight && getComputedStyle(el).pointerEvents==="none"}'))
        browser.close()
finally:
    server.shutdown()
    previous = []
    if (root/'docs/tests.csv').exists():
        with (root/'docs/tests.csv').open(newline='',encoding='utf-8') as source:
            previous = [row for row in list(csv.reader(source))[1:] if row[2] != 'local-browser']
    with (root/'docs/tests.csv').open('w',newline='',encoding='utf-8') as out:
        writer=csv.writer(out)
        writer.writerow('test_id,ac_id,category,steps,expected,actual,result,date,evidence,fix'.split(','))
        writer.writerows(rows + previous)
print(f'{len(rows)} checks passed')

