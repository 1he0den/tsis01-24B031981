# Design

## Sitemap and wireframes

This is one page: Intro → Projects → Experience → Education / Subjects → Activities / Plans → Contact / Privacy. Navigation points to the five main anchors. Editable sketches are in `diagrams/sitemap.mmd`, `diagrams/wireframe-desktop.md` and `diagrams/wireframe-mobile.md`.

## UML diagrams

`diagrams/visitor-sequence.mmd` shows the visitor switching languages and following navigation. `diagrams/components.mmd` shows the React component and content relationships. Both are editable Mermaid source.

## Architecture and page structure

Vite compiles `app/main.tsx`, `app/content.ts`, styles and assets into static `src/` files. `Portfolio` renders semantic `header`, `main`, `section`, `article`, `aside` and `nav` elements. `content.ts` is the translation dictionary. `useScrollReveal.ts` controls scroll-entry animation. UI components live in `app/components/ui/`. The fixed cube canvas is decorative and has `aria-hidden`; content remains in HTML above it. WebGL support is checked before rendering it.

## Navigation and language switching

The dock and logo use ordinary `#id` links. CSS smooth scrolling and top padding prevent anchor headings from hiding. The mobile dock exposes a menu button with `data-testid="menu"`. Buttons with `data-testid="lang-kk"`, `lang-ru`, `lang-en` set React state. An effect also updates `<html lang>`, page title and description. A language switch retains the current page and section. The initial language is Russian; it is not persisted between visits.

## Storage

No localStorage, cookies, database, authentication or analytics. The site does not accept user input. Browser state holds only the current language and temporary animation state.

## Design decisions and trade-offs

| Decision | Benefit | Trade-off / mitigation |
| --- | --- | --- |
| Static Vite build for InfinityFree | Simple upload; no server runtime or secrets | Rebuild and upload after every edit; commit the generated `src/` release |
| One page with anchor navigation | Clear reading path and simple multilingual structure | Long scrolling; dock anchors, smooth scrolling and section headings help orientation |
| Fixed WebGL cube background | Distinct visual identity across sections | Adds JavaScript and GPU work; larger cells, capped pixel ratio, no idle ripples, hidden-tab pause and WebGL fallback reduce cost |
| All translations in one typed object | Same content fields across languages | Copy is manually maintained and needs human language review |

## Reused components

The user supplied Aceternity UI implementations of Background Cubes Grid, 3D Card, Floating Dock and Text Generate Effect; these are adapted to the local React/Vite layout. Tabler icons and Yeseva One are package dependencies. Sources and licenses are listed in `LICENSES.md`.

