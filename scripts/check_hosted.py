"""Check the published InfinityFree release in Microsoft Edge.

Run after scripts/check_site.py so hosted rows are appended to docs/tests.csv.
"""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://r-sabyrov.gt.tc/'
rows = []

def check(name: str, ok: bool, ac_id: str = '') -> None:
    rows.append([f'T-{19 + len(rows) + 1:02}', ac_id, 'hosted-browser', name,
                 'True', str(bool(ok)), 'PASS' if ok else 'FAIL', date.today(),
                 'scripts/check_hosted.py', ''])
    print(('PASS' if ok else 'FAIL') + ': ' + name)

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='msedge')
    page = browser.new_page(viewport={'width': 1280, 'height': 800})
    errors = []
    bad_responses = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error' else None)
    page.on('response', lambda response: bad_responses.append(f'{response.status} {response.url}') if response.status >= 400 else None)
    response = page.goto(URL, wait_until='networkidle', timeout=45000)
    page.locator('h1').wait_for()
    check('Live HTTPS response and portfolio title', response.status == 200 and page.url.startswith(URL) and 'Сабыров' in page.title())
    check('Live required sections', page.locator('[data-section]').count() == 8)
    check('Live desktop has no horizontal overflow', page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
    page.wait_for_timeout(3500)  # Let the introduction finish animating for evidence.
    page.screenshot(path=str(ROOT / 'docs/evidence/hosted-desktop.png'))

    for language, heading in [('kk', 'Жобалар'), ('ru', 'Проекты'), ('en', 'Projects')]:
        page.get_by_test_id('lang-' + language).click()
        check('Live language ' + language,
              page.locator('#projects h2').inner_text() == heading
              and page.evaluate('document.documentElement.lang') == language
              and len(page.title()) > 8
              and bool(page.locator('meta[name="description"]').get_attribute('content')), 'AC-01')

    check('Live education and subjects',
          'KBTU' in page.locator('#education').inner_text()
          and page.locator('[data-section="subjects"] li').count() == 5, 'AC-02')
    project_links = page.locator('#projects a').evaluate_all('(links) => links.map(a => a.href)')
    check('Live three HTTPS project links', len(project_links) == 3 and all(link.startswith('https://') for link in project_links), 'AC-03')
    check('Live contact and privacy',
          page.locator('#contact a').count() == 3
          and bool(page.locator('[data-section="privacy"]').inner_text()), 'AC-05')
    check('Live activities and plans',
          bool(page.locator('[data-section="activities"]').inner_text())
          and bool(page.locator('[data-section="plans"]').inner_text()), 'AC-06')
    check('Live current role', 'ONMI KZ' in page.locator('#experience').inner_text(), 'AC-08')
    check('Live anchors have targets', page.locator('a[href^="#"]').evaluate_all('(links) => links.every(a => document.getElementById(a.hash.slice(1)))'))

    page.set_viewport_size({'width': 375, 'height': 812})
    check('Live mobile has no horizontal overflow', page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
    page.get_by_test_id('menu').click()
    page.locator('nav a[href="#education"]:visible').click()
    check('Live mobile dock reaches education', page.url.endswith('#education'), 'AC-04')
    page.evaluate('scrollTo(0, 0)')
    page.wait_for_timeout(2500)
    page.screenshot(path=str(ROOT / 'docs/evidence/hosted-mobile.png'))
    page.emulate_media(reduced_motion='reduce')
    page.reload(wait_until='networkidle')
    check('Live reduced-motion introduction', bool(page.locator('.lead').inner_text()), 'AC-07')
    check('Live assets and browser console', not bad_responses and not errors)
    for index, link in enumerate(project_links, 1):
        external = browser.new_page()
        try:
            project_response = external.goto(link, wait_until='domcontentloaded', timeout=25000)
            check(f'Project destination {index} opens over HTTPS',
                  project_response is not None and project_response.status < 400
                  and external.url.startswith('https://'), 'AC-03')
        except Exception:
            check(f'Project destination {index} opens over HTTPS', False, 'AC-03')
        finally:
            external.close()
    browser.close()

tests = ROOT / 'docs/tests.csv'
with tests.open(encoding='utf-8', newline='') as source:
    existing = list(csv.reader(source))
header = existing[0]
local = [row for row in existing[1:] if row[2] == 'local-browser']
other = [row for row in existing[1:] if row[2] not in ('local-browser', 'hosted-browser')]
with tests.open('w', encoding='utf-8', newline='') as out:
    writer = csv.writer(out)
    writer.writerow(header)
    writer.writerows(local + rows + other)
print(f'{sum(row[6] == "PASS" for row in rows)}/{len(rows)} hosted checks passed')
if bad_responses or errors:
    print('Bad responses:', bad_responses)
    print('Browser errors:', errors)
if any(row[6] == 'FAIL' for row in rows):
    raise SystemExit(1)
