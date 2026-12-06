# Deployment and launch

## Hosting platforms (all must use HTTPS)

Required: free InfinityFree hosting and one free InfinityFree subdomain. Source repository: `https://github.com/1he0den/tsis01-24B031981`. Public access was checked through the unauthenticated GitHub API on 2026-12-05 (`private: false`, default branch `main`). Vibe-coding platform: OpenAI Codex in a local workspace; there is no public platform project URL to record.

## Public URL, release tag and launch date

Public URL: `https://r-sabyrov.gt.tc/`. The owner reported the upload complete, and the page returned HTTP 200 over HTTPS in Microsoft Edge on 2026-12-05. Release tag: `v1.0`; obtain its full 40-character commit SHA with `git rev-parse v1.0` for the course form. Launch date: 2026-12-05 (first verified public availability; exact upload time not recorded).

## Screenshots

`evidence/desktop.png` and `evidence/mobile.png` are local build screenshots. Hosted Edge screenshots are `evidence/hosted-desktop.png` and `evidence/hosted-mobile.png`, captured from `https://r-sabyrov.gt.tc/` on 2026-12-05. The screenshots show the rendered page; the URL is recorded here and in `scripts/check_hosted.py`.

## Checks on hosted site

`python scripts/check_hosted.py` passed 19 of 19 checks: HTTPS response, eight assessed blocks, three language switches and metadata, education, three project links, contact/privacy, activities/plans, current role, anchors, desktop and 375 px layout, mobile dock, reduced motion, successful asset requests and clean browser console. The three external project destinations also opened over HTTPS. Results are T-20 through T-38 in `docs/tests.csv`. The URL received InfinityFree's normal `?i=1` browser-verification query on first load; the portfolio then rendered correctly.

## Launch checklist

1. Run `npm ci`, `npm run build`, and `python scripts/check_site.py`; inspect the results and generated `src/`.
2. Push subsequent commits containing source, static `src/`, docs and deliverables. Never push CV PDF, phone, grades, credentials or the assignment PDFs.
3. Create an InfinityFree account and free subdomain. Enable HTTPS and upload **contents** of `src/` to `htdocs/`.
4. Completed in Edge on 2026-12-05: desktop and mobile layout, three languages, anchors, project links, assets, reduced motion and browser console. The owner also reported another person's successful language, menu and project checks on 2026-12-05; device and browser were not specified. A second browser engine remains untested. There is no form or login to test.
5. Site and repository URLs are recorded in `submission.json`, `submission/02_Source.txt`, `submission/04_Demo.txt` and this document. The report and presentation include the recorded evidence and explicitly state that no teacher checkpoint was reported.
6. Tag the final commit as `v1.0`, push the branch and tag, then record the **full** output of `git rev-parse v1.0` for the course form. Submit the Microsoft Forms response before 2026-12-06 23:59 UTC+5.

## Hosting limitations

The site is static and needs no PHP or database. No missing assets or browser console errors were observed in Edge. The decorative WebGL cube field has a CSS fallback when WebGL is unavailable. Browser verification introduced a `?i=1` query on initial access, but the site loaded. No other hosting limitation was observed during this check.

