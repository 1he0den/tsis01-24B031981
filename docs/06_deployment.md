# Deployment and launch

## Hosting platforms (all must use HTTPS)

Required: free InfinityFree hosting and one free InfinityFree subdomain. Source repository: `https://github.com/1he0den/tsis01-24B031981`. The user reports pushing it, and the local `main` and `origin/main` references match; public visibility could not be independently checked because GitHub was unreachable from this workspace. Vibe-coding platform: OpenAI Codex in a local workspace; there is no public platform project URL to record.

## Public URL, release tag and launch date

**Pending.** No InfinityFree URL, `v1.0` tag, final 40-character SHA or launch date has been verified in this workspace. Leave the site URL blank in `submission.json` and `submission/04_Demo.txt` until it exists. Do not use the sample `https://` prefix as if it were a URL.

## Screenshots

`evidence/desktop.png` and `evidence/mobile.png` are local build screenshots produced by `scripts/check_site.py`. After deployment, add hosted screenshots with distinct names and capture the browser URL bar or record the exact HTTPS URL alongside them.

## Launch checklist

1. Run `npm ci`, `npm run build`, and `python scripts/check_site.py`; inspect the results and generated `src/`.
2. Confirm the existing GitHub repository is public. Push subsequent commits containing source, static `src/`, docs and deliverables. Never push CV PDF, phone, grades, credentials or the assignment PDFs.
3. Create an InfinityFree account and free subdomain. Enable HTTPS and upload **contents** of `src/` to `htdocs/`.
4. Visit the public HTTPS URL in a desktop and mobile browser. Check all three languages, anchors, project and contact links, SVG and font assets, 375 px width and the browser console. Check Kazakh and Cyrillic rendering. Record exact results and hosted screenshots. There is no form or login to test.
5. Update `submission.json`, `submission/02_Source.txt`, `submission/04_Demo.txt`, this document and the final report with actual links, launch date and limitations.
6. Tag the final commit: `git tag v1.0`, push the branch and tag, then record the **full** output of `git rev-parse v1.0` for the course form. Submit the Microsoft Forms response before 2026-12-06 23:59 UTC+5.

## Hosting limitations

Not yet measurable. The site is static and needs no PHP or database. Record any real InfinityFree cache, upload or HTTPS issue only after deployment.

