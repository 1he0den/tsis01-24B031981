# Reflection — launch draft (400–600 words)

The website was publicly available at `https://r-sabyrov.gt.tc/` on 2026-12-05. Another person's manual test was reported by the owner on the same date; teacher feedback has not occurred.

## From first prompt to launch

The project began with a simple question: what kind of personal website would satisfy TSIS #01? After reading the assignment and the supplied template, I chose a single-page portfolio. Its job is to give a visitor a clear path through my background, education, selected coursework, projects, work, interests, future plans and contact methods. I provided the content details myself, including my school, courses, current role and my exact contributions to three projects. I also chose which professional links could be public. The design was revised through several prompts as I compared the result with the idea in my head.

The first usable site established the content and the three-language structure. Later changes focused on the experience rather than adding more claims. I supplied four Aceternity UI components and asked for a fixed cube background, project cards, a dock and animated introduction. I tried different fonts and selected Yeseva One across the site. I also asked for translucent surfaces and a slower scroll reveal. An early animation implementation did not visibly work as expected when I clicked the navigation. The reveal logic was changed to observe elements entering the viewport and to replay after anchor navigation. The cube field was reduced twice and then tuned further so it spends less work while the page is idle.

## What I verified

The implementation separates translation content from layout. Language buttons update the visible copy, page title, description and the document language. The page uses a static Vite build so the deployed files need no server-side code. A local browser check ran against the built `src/` directory in Microsoft Edge and passed 19 assertions. After uploading the built files to InfinityFree, I opened the public HTTPS URL in Edge and ran 19 more checks. They covered three languages, section navigation, 375 px layout, reduced-motion copy, successful assets, no browser errors and the three external project destinations. All passed. Desktop and mobile screenshots were saved for both local and hosted versions. I also checked that the public website copy excludes private details identified in the assignment.

## Remaining limitations

The owner reported that another person used language switching, the menu and project links successfully, but did not provide the tester's device or browser. Teacher supervision checkpoints have not occurred. The current automated checks cover one browser engine; a second browser and human review of all three translations would make the evidence stronger. The final tag and commit SHA are not recorded because the submission evidence is still being completed. The animated cube field is decorative but still increases JavaScript and GPU work on devices that support WebGL. On devices without WebGL, the content remains available with a CSS background. External project and contact sites can change independently of this portfolio.

## Next improvement

Before final submission I would record any teacher feedback and, if available, the tester's device and browser. I would also review the Kazakh, Russian and English copy with a human reader, update the presentation with any real feedback, tag the release, and submit the full commit SHA. Longer term, I would add a lightweight background option for low-power devices while preserving the current visual identity.

