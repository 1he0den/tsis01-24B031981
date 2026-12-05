# AI workflow and agentic review

## Context given to the agent

The owner supplied the two assignment PDFs, course template, CV, school and course details, project role corrections, current job description, contact choices and Aceternity component source. The agent worked in the local `tsis01-24B031981` project. The owner explicitly excluded one previous job from all public copy. Repository map, requirements and constraints are recorded in `README.md`, `AGENTS.md` and `docs/01_requirements.md`.

## Review findings

The table documents decisions visible in the local implementation. It is **not** yet a transcript of a separate, complete agentic review. Before final submission, capture a real review prompt and full response in `ai/`, then update this table with the exact findings and verification.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Add complete KK/RU/EN language controls and update document language | accepted | Required for multilingual access | `app/content.ts`, `app/main.tsx`, T-03–T-05 |
| R-02 | Respect reduced-motion settings | accepted | Animated introduction must remain readable | `app/main.tsx`, `app/useScrollReveal.ts`, T-14 |
| R-03 | Make background fixed across scroll | accepted | Owner requested a continuous cube field | `app/style.css`, T-16–T-19 |
| R-04 | Use a one-time reveal on scroll | corrected | Owner reported that the first reveal did not work for navigation | `app/useScrollReveal.ts`, T-09; manual animation verification still advisable |
| R-05 | Publish every CV detail on the site | rejected | Phone, grades and CV PDF are unnecessary and excluded by assignment privacy rules | `app/main.tsx`, `docs/02_content_privacy.md` |

These rows are implementation observations; the required formal agentic-review evidence remains pending until the full review exchange is preserved.
