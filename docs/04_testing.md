# Testing, security and quality

## Automated checks and traceability

`python scripts/check_site.py` served the generated `src/` locally and ran 19 browser assertions in Microsoft Edge on 2026-12-05. All 19 passed. `python scripts/check_hosted.py` then ran 19 checks against `https://r-sabyrov.gt.tc/` on the same date; all 19 passed. Three additional manual checks were reported by the owner after another person used the live site, bringing the recorded total to 41 PASS results. The scripts wrote `tests.csv` with actual results and evidence paths. Checks cover all eight acceptance criteria, three languages, navigation, responsive width at 1280 and 375 px, project destinations, reduced motion, browser console errors and the fixed background. Local screenshots are `evidence/desktop.png` and `evidence/mobile.png`; hosted screenshots are `evidence/hosted-desktop.png` and `evidence/hosted-mobile.png`.

| Acceptance criterion | Test IDs | Result |
| --- | --- | --- |
| AC-01 | T-03–T-05, T-23–T-25, T-39 | PASS |
| AC-02 | T-10, T-26 | PASS |
| AC-03 | T-02, T-27, T-36–T-38, T-41 | PASS |
| AC-04 | T-09, T-33, T-40 | PASS |
| AC-05 | T-11, T-28 | PASS |
| AC-06 | T-12, T-29 | PASS |
| AC-07 | T-14, T-34 | PASS |
| AC-08 | T-13, T-30 | PASS |

The CSV records each exact test; test ID order follows the scripts. Automated checks verified that project destinations returned successful HTTPS pages at test time, but do not prove they will always remain reachable or that translations are stylistically correct.

## Manual user testing

On 2026-12-05 the owner reported that another person switched languages, used the menu and opened the projects on the public site; all worked well and no defect was reported. The tester's name, device type and browser were not supplied, so they are not asserted. The owner did not report testing contact links. The report is recorded as T-39–T-41; its evidence is the owner's message in this conversation, not an independent screen recording.

## Defects and corrections

- Initial scroll reveal did not visibly trigger as intended. Replaced it with a browser Web Animations API observer in `app/useScrollReveal.ts`, including anchor-triggered replay.
- The background had too many cubes and kept animating at rest. Increased cell size to 96, disabled idle ripples, capped pixel ratio and paused animation when the tab is hidden.
- Mobile navigation, reduced-motion intro, fixed background and console errors were checked by the local browser script after the changes.

## Security and dependability

- **HTTPS:** The InfinityFree site returned HTTP 200 over HTTPS in Edge. All three project destinations also opened over HTTPS. Local loopback HTTP is only for browser tests.
- **Input validation:** No form or visitor input exists, so no input validation path is required.
- **Secrets and authentication:** No login, keys or credentials exist in the site. Hosting credentials must remain outside the repository.
- **Failure handling:** If WebGL is unavailable, content and navigation still render without the decorative canvas. Reduced-motion preference shows readable text.
- **Backup:** The local `main` and `origin/main` references match at commit `2d2833484e34012d11641f18b5edfb00d0c22854`. The final tagged release is pending.
- **Browser compatibility:** Microsoft Edge was exercised locally and on the hosted site. Another engine still needs testing.

