# Content, privacy and ethics

## Content inventory (kk, ru, en)

All essential copy is in `app/content.ts` under `kk`, `ru`, and `en`: identity, navigation, introduction, three project descriptions, work, education, five subjects, gym activity, career plans, contact action and privacy statement. Project names, company names, technology names and external link labels remain proper nouns. `app/main.tsx` renders each translation with the same structure. The owner supplied school, courses, gym interest, plans, work and project roles in this conversation; the CV supplied public project URLs and professional history.

| Asset or detail | Source / owner | Publication decision |
| --- | --- | --- |
| Portfolio text and contact choices | Rustem Sabyrov | Public, reviewed against the owner's messages |
| Three project names and destination URLs | Rustem Sabyrov's CV and messages | Public; links should be checked again before release |
| Three SVG wordmarks | Local simplified redraws based on screenshots supplied by Rustem | Public; not official files or an ownership claim |
| Yeseva One font | Fontsource package; Jovanny Lemonad | Public under SIL OFL 1.1; see `LICENSES.md` |
| Aceternity UI components | User-supplied component source from Aceternity UI | Reused; attribution and upstream license in `LICENSES.md` |
| Tabler icons | `@tabler/icons-react` | Reused; MIT license in `LICENSES.md` |

## Public / private / omitted

Public: name, KBTU program, previous school, selected courses, project role descriptions, ONMI KZ role, gym interest, future plan, professional email, Telegram and GitHub. Assignment-only identifier: student ID in required repository metadata, never in website copy. Omitted: phone number, grades, CV PDF, home address, private images, credentials and excluded employment. The repository must not contain the CV or the source assignment PDFs.

## Permissions

The owner requested publication of the selected professional links and contact methods. No other person's photograph, name or private work is published. Company and project names are presented as the owner's experience; their appearance is not a claim of endorsement. Before launch, the owner should confirm that the current role wording and public project URLs are still accurate.

## Risk assessment

- **Oversharing:** The website includes only chosen professional contact methods, not phone, grades or private documents.
- **Copyright:** Reused font, icons and components are credited in `LICENSES.md`; simplified project graphics are based on user-supplied references. Verify permission if replacing them with official logos.
- **False claims:** Descriptions are limited to roles stated by the owner; no invented metrics or outcomes are added.
- **Bias and translation:** Generated copy may shift meaning across languages. The owner should personally review Kazakh, Russian and English before release.
- **Account security:** There is no site account or credential storage. Hosting and GitHub credentials must stay outside the repository.

## Contact method

The site links to a professional email address, Telegram and GitHub. There is no contact form or client-side data collection. Clicking an external contact link moves the visitor to that service, which has its own privacy policy.

