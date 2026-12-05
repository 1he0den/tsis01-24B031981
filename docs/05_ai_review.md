# AI workflow and agentic review

## Context given to the agent

The owner supplied the two assignment PDFs, course template, CV, school and course details, project role corrections, current job description, contact choices and Aceternity component source. The agent worked in the local `tsis01-24B031981` project. The owner explicitly excluded one previous job from all public copy. Repository map, requirements and constraints are recorded in `README.md`, `AGENTS.md` and `docs/01_requirements.md`.

## Review findings

Six real exchanges, including the broad requirements and template audit in `ai/exchange-06.md`, were recovered from the local Codex session log. Each file now contains its exact user prompt and all user-facing assistant messages through the final answer. The agent inspected requirements, security/privacy, accessibility and maintainability against the code and local browser checks. The findings below are decisions from this iterative review; their implementation is independently traceable to source and tests.

- **Requirements:** All eight assessed `data-section` blocks exist; the three language buttons update content and metadata. Verified by `app/main.tsx`, `app/content.ts`, T-01, T-03–T-05 and hosted tests.
- **Security/privacy:** The static site has no form, login or client secrets. Contact links are public choices; private CV details remain out of site copy. Verified by `app/main.tsx`, `docs/02_content_privacy.md` and a source scan.
- **Accessibility:** Semantic landmarks, navigation labels, decorative image alternatives and reduced-motion handling are present. Verified by source inspection and T-14/T-34. A second browser and a dedicated screen-reader test remain desirable.
- **Maintainability:** Translations are separate from layout; unused direct `framer-motion` dependency was removed. Verified by `app/content.ts`, `package.json` and successful build.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Add complete KK/RU/EN language controls and update document language | accepted | Required for multilingual access | `app/content.ts`, `app/main.tsx`, T-03–T-05 |
| R-02 | Respect reduced-motion settings | accepted | Animated introduction must remain readable | `app/main.tsx`, `app/useScrollReveal.ts`, T-14 |
| R-03 | Make background fixed across scroll | accepted | Owner requested a continuous cube field | `app/style.css`, T-16–T-19 |
| R-04 | Use a one-time reveal on scroll | corrected | Owner reported that the first reveal did not work for navigation | `app/useScrollReveal.ts`, T-09; manual animation verification still advisable |
| R-05 | Keep Background Cubes Grid on the intro screen only | rejected | The owner requested the cube field stay fixed across the full page | `ai/exchange-02.md`, `app/main.tsx`, T-16–T-19 |

The original assistant response describing the intro-only background is preserved in `ai/exchange-02.md`; the later owner correction is visible in the conversation history. No teacher approval is inferred from this agent review.
