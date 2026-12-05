# Reflection — pre-launch draft (approximately 470 words)

This reflection describes work completed in the local project. It must be updated after the real InfinityFree launch before submission.

## From first prompt to launch

The project began with a simple question: what kind of personal website would satisfy TSIS #01? After reading the assignment and the supplied template, I chose a single-page portfolio. Its job is to give a visitor a clear path through my background, education, selected coursework, projects, work, interests, future plans and contact methods. I provided the content details myself, including my school, courses, current role and my exact contributions to three projects. I also chose which professional links could be public. The design was revised through several prompts as I compared the result with the idea in my head.

The first usable site established the content and the three-language structure. Later changes focused on the experience rather than adding more claims. I supplied four Aceternity UI components and asked for a fixed cube background, project cards, a dock and animated introduction. I tried different fonts and selected Yeseva One across the site. I also asked for translucent surfaces and a slower scroll reveal. An early animation implementation did not visibly work as expected when I clicked the navigation. The reveal logic was changed to observe elements entering the viewport and to replay after anchor navigation. The cube field was reduced twice and then tuned further so it spends less work while the page is idle.

## What I verified

The implementation separates translation content from layout. Language buttons update the visible copy, page title, description and the document language. The page uses a static Vite build so the deployed files need no server-side code. A local browser check ran against the built `src/` directory in Microsoft Edge. It passed 19 assertions, including section presence, project links, three language switches, mobile navigation, 375 px width, reduced-motion copy, no browser errors and a fixed background at the top and bottom of the page. Desktop and mobile screenshots were saved. I also checked that the published website copy excludes private details that the assignment warns against. These results are evidence for the local build; they are not proof that the public host works yet.

## Remaining limitations

The site has not yet been uploaded to InfinityFree, so no public HTTPS URL, hosted screenshot, final tag or commit SHA can honestly be recorded. Testing with another person and teacher supervision checkpoints also remain to be done. The local automated check covers one browser engine; a second browser and human review of all three translations would make the evidence stronger. The animated cube field is decorative but still increases JavaScript and GPU work on devices that support WebGL. External project and contact sites can change independently of this portfolio.

## Next improvement

Before release I would have another person use the site on mobile and desktop, record their observations, fix any concrete issue and repeat the local checks. I would then upload the exact built files to a free InfinityFree subdomain, check the live HTTPS URL in all three languages and capture hosted evidence. After that I would update this reflection with the real launch result, finish the AI evidence and presentation, tag the release, and submit the full commit SHA. Longer term, I would add a lightweight background option for low-power devices while preserving the current visual identity.

