# Testing, security and quality

## Automated checks and traceability

`python scripts/check_site.py` served the generated `src/` locally and ran 19 browser assertions in Microsoft Edge on 2026-12-05. All 19 passed. The script wrote `tests.csv` with actual results and evidence path. Tests cover all eight acceptance criteria, three languages, navigation, section markers, responsive width at 1280 and 375 px, project links, reduced motion, browser console errors and fixed background position. Screenshots are `evidence/desktop.png` and `evidence/mobile.png`. The browser test is a local release test, not a public deployment test.

| Acceptance criterion | Test IDs | Result |
| --- | --- | --- |
| AC-01 | T-03, T-04, T-05 | PASS |
| AC-02 | T-10 | PASS |
| AC-03 | T-02 | PASS |
| AC-04 | T-09 | PASS |
| AC-05 | T-11 | PASS |
| AC-06 | T-12 | PASS |
| AC-07 | T-14 | PASS |
| AC-08 | T-13 | PASS |

The CSV records each exact test; test ID order follows the current script. Automated checks verify rendered text and destinations, but do not prove that external sites remain reachable or that translations are stylistically correct.

## Manual user testing

Pending: have at least one other person use the site on desktop and mobile, switch all three languages, open the dock, follow projects and contact links, and note one confusion or defect. Record tester, date, device, observations and corrections here. No other-person test is claimed yet.

## Defects and corrections

- Initial scroll reveal did not visibly trigger as intended. Replaced it with a browser Web Animations API observer in `app/useScrollReveal.ts`, including anchor-triggered replay.
- The background had too many cubes and kept animating at rest. Increased cell size to 96, disabled idle ripples, capped pixel ratio and paused animation when the tab is hidden.
- Mobile navigation, reduced-motion intro, fixed background and console errors were checked by the local browser script after the changes.

## Security and dependability

- **HTTPS:** Public site must be on InfinityFree HTTPS; actual hosted verification is pending. Project URLs are HTTPS. Local loopback HTTP is only for browser tests.
- **Input validation:** No form or visitor input exists, so no input validation path is required.
- **Secrets and authentication:** No login, keys or credentials exist in the site. Hosting credentials must remain outside the repository.
- **Failure handling:** If WebGL is unavailable, content and navigation still render without the decorative canvas. Reduced-motion preference shows readable text.
- **Backup:** The local `main` and `origin/main` references match at commit `2d2833484e34012d11641f18b5edfb00d0c22854`. The final tagged release is pending.
- **Browser compatibility:** Microsoft Edge was exercised locally. Another engine and the actual hosted site still need testing.

