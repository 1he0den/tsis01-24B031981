# TSIS #01 — Rustem Sabyrov's portfolio

Personal, single-page website for the Software Engineering TSIS #01 assignment. It presents education, selected courses, projects, experience, activities, career plans and contact details in Kazakh, Russian and English.

## Student

- Rustem Sabyrov, student ID `24B031981`, group `Thu, 14 - 17` (Thursday 2 PM).
- KBTU, BSc Information Systems.

## Links and release status

- Public site: https://r-sabyrov.gt.tc/ (InfinityFree HTTPS; verified in Edge on 2026-12-05).
- Public GitHub repository: https://github.com/1he0den/tsis01-24B031981 (public access checked through the unauthenticated GitHub API on 2026-12-05).
- Vibe-coding platform: OpenAI Codex; this local workspace has no public project URL.
- Release: `v1.0` identifies the submitted commit; use `git rev-parse v1.0` for its full SHA in the form.

Use the real public URLs above and the full SHA returned by `git rev-parse v1.0` in the submission form. See [deployment checklist](docs/06_deployment.md).

## Run locally

Requires Node.js and npm. From this directory:

```sh
npm ci
npm run dev
npm run build
```

`npm run build` writes the deployable static website to `src/`. Upload the **contents** of `src/` to InfinityFree's `htdocs/`. For browser checks, run `python scripts/check_site.py` after building; it serves `src/` locally and needs Playwright plus Microsoft Edge. Local loopback HTTP is used for testing only; the public site must use HTTPS.

Run `python scripts/check_hosted.py` to check the deployed HTTPS site and update the hosted rows in `docs/tests.csv`. The script also saves hosted desktop and mobile screenshots in `docs/evidence/`.

`python scripts/build_submission.py` rebuilds the report PDF, AI evidence PDF and PowerPoint from `docs/` and `ai/`. It requires Python packages `reportlab` and `python-pptx`. No teacher feedback was reported; the report states this without claiming an approval.

## Repository map

| Path | Purpose |
| --- | --- |
| `app/` | React/TypeScript source, translations and styles |
| `public/` | Original project logo recreations and font license |
| `src/` | Static release artifact for `htdocs/` |
| `docs/` | Requirements, design, tests, review, deployment and reflection sources |
| `ai/` | AI exchange records; incomplete records must not be presented as complete evidence |
| `submission/` | Required final deliverables and links |

The source and build output are both retained because the course template requires `src/` to match the uploaded website. Rebuild before each release and commit the changed build output. No authentication, forms or server-side storage are used.

> This repository is intended to be public. Never commit passwords, tokens, test logins, phone numbers, grades, private photos or hosting credentials. Use HTTPS for all public hosting and links.
