# Requirements baseline

## Target audience and goals

The audience is classmates, the instructor and potential collaborators or recruiters. Visitors should quickly understand who Rustem is, his KBTU education, selected courses, practical projects, current role, interests and how to contact him. The instructor must be able to verify the three-language, mobile, accessibility and engineering evidence requirements.

## Scope and constraints

The product is an original one-page static portfolio in Kazakh, Russian and English. It has eight marked content blocks: intro, education, subjects, activities, projects, plans, contact and privacy. Experience is an additional section. It uses React, TypeScript, Vite and Tailwind; the production files in `src/` must run on InfinityFree without a backend. Public hosting must use an InfinityFree free subdomain and HTTPS. The course requires the exact template layout, CSV columns, at least 8 functional and 6 non-functional requirements, 6 stories and two iterations. See `requirements.csv` for stable FR, NFR, US and AC IDs.

## Risks and exclusions

Risks: animation may reduce readability or performance; translations may drift; third-party links can change; release artifacts may be stale; personal data may be overshared. Mitigations are reduced-motion handling, shared translation structure, link checks, rebuild before upload and an explicit privacy inventory. There is no login, form, private gallery, analytics, stored personal data or purchased host. The student's phone number, grades and private documents are excluded.

## Prioritized backlog and iterations

| Iteration | Priority | Work | Outcome |
| --- | --- | --- | --- |
| 1 | High | Personal content, education, courses, projects, contact, privacy, basic responsive layout | Implemented locally |
| 2 | High | Complete translations, accessible navigation, smooth reveal, reduced motion, browser checks, release preparation | Implemented locally; public launch pending |
| 2 | Medium | Background performance and asset cleanup | Background grid spacing and pixel ratio adjusted; final asset audit pending |

No teacher supervision checkpoint has been confirmed. Changes after each real checkpoint must be added to `08_checkpoints.md`; local revisions are not teacher approvals.

