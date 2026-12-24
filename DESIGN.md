# Your Council Wireframes — Design System

Status: **Stage 1 — Wireframes (black & white, structure only)**
Owner: John Kelly
Last updated: 2026-12-24

> **This file describes the system as it is built.** The two sites are the source of truth for markup and CSS; this document explains and records them. When you change a component, a token, a page or a file name in either site, change the matching line here at the same time. §14 lists everything that is not yet built, not yet documented, or knowingly inconsistent — check it before promising a component to anyone.

## 1. Purpose

**Your Council** is a front-end framework for local government websites: county, district, unitary and parish councils. It takes its structural discipline from GOV.UK and the GDS Service Manual — plain language, a single content column, real heading hierarchy, visible focus, no colour carrying meaning — and then deliberately loosens one thing GOV.UK does not: **page composition**.

GOV.UK is optimised for transactional, one-question-per-page services. A council site also has to carry marketing-shaped content: a leader's message, a campaign landing page, a "help with the cost of living" hub, a push on a new recycling scheme, a town-centre regeneration showcase. Those pages need a page header band, icon task tiles, browsable service cards and a help callout in a way a GOV.UK page never would. So the framework keeps GDS's accessibility and typographic rules and widens the set of blocks a page can be assembled from.

Ideally you get both from one system: the same header, footer, callout and feedback band wrap a transactional "pay your council tax" page and a marketing hub, and only the body region changes.

The system is being built in three stages:

1. **Wireframes (this stage)** — black, white and grey only. Structure, hierarchy and component behaviour. No colour, no brand, no final iconography.
2. **Style guide** — apply a real visual language (palette, type, icons, brand) on top of the same components.
3. **Component suite** — harden the components into a documented, reusable library that council front-end teams can build sites from, ideally compatible with, or informed by, standard Jadu components, since Jadu is the CMS these concepts were drawn from.

Everything here is written so it still holds true at stages 2 and 3. Keep colour and imagery **absent**, not **impossible**: no `wireframe-` prefixes in class names, no greyscale hex values inside components (use the semantic aliases), no assumptions baked into markup that a skinned version could not satisfy.

## 2. Format

Plain HTML, CSS and vanilla JS. No build step, no framework, no preprocessor and no dependency: you can open either site's `index.html` straight in a browser.

- Styles are written by hand as **compact single-line rules** in one stylesheet per site. Keep that style — no reformatting to one-declaration-per-line, and no CSS nesting, since the files are read as well as served.
- Exactly two behaviours use JavaScript, both in `js/components.js`: the accordion, and the header's Menu and Search toggles. Everything else is static markup and CSS.
- The docs site adds one more file, `js/docs.js`, which builds the copyable code sample under each preview. It is documentation tooling, not part of the design system, and no demo page loads it.
- Fonts come from Google Fonts via a `<link>` in each page `<head>`, with a system-stack fallback. There is no self-hosted webfont yet.

## 3. Source concepts

Three concepts were sketched for a "Transport and Streets" service page, each proposing a different way to organise a council service area. They exist as images in `/Concepts` (`Concept 1.png`, `Concept 2.png`, `Concept 3.png`) and are the visual reference the built pages were drawn from — note that the concept images are in colour while the built system is greyscale on purpose.

| Concept | Organising principle | Landing pattern |
|---|---|---|
| 1. Service directory | By service or topic (Jadu-style) | Search + popular tasks + service cards |
| 2. Task-based navigation | By what the user needs to do | "What do you need to do today" task quadrants |
| 3. Status and actions hub | By current status and quick action | Live updates feed + quick actions + accordions |

These are not three products — they are three navigational strategies for the *same* page. A section might use any of them depending on how often its content changes: Concept 3 suits areas with live disruption (transport, bins in bad weather); Concept 1 suits stable, reference-heavy areas (planning, council tax); Concept 2 suits transactional services. The component library lets a page be assembled from any strategy without rebuilding shared parts.

The built demo follows **Concept 1**: `transport-and-streets.html` is the Concept 1 page as drawn. The full journey for one piece of content is built: homepage → Transport and Streets → Roads and highways → Report a pothole. That path covers all four page types in `SITEMAP.md`.

## 4. Global page anatomy

Every page in both sites shares one outer shell. Only the body region changes.

The site map and navigation follow four levels: **Homepage > Category/section > Topic > Subject (content)**. The “three clicks” rule is outdated, but on a large local government site this structure still keeps every page a few steps from the homepage.

```
Skip link (hidden until focused)
┌───────────────────────────────────────────────────────────────┐
│ Utility bar (black):  Accessibility · Cymraeg · My account     │
├───────────────────────────────────────────────────────────────┤
│ [Logo] Your Council                      [⌄ Menu]  [⌕ Search]  │  primary bar
├───────────────────────────────────────────────────────────────┤
│ Menu panel   — opens in the flow: Services and information |    │  (one panel
│ Search panel   Council activity        label + search field    │   open at once)
├───────────────────────────────────────────────────────────────┤
│ Breadcrumb (optional): Home › Section — not on the homepage   │  page background
│                                                                │
│ H1 Page title                                                  │
│ Intro paragraph (optional)                                     │
│                                                                │
│ ── page body: sections, grids, accordions, callout ──          │
├───────────────────────────────────────────────────────────────┤
│ Page feedback:  Is this page useful?  [Yes] [No]   [Report…]   │  outside <main>
├───────────────────────────────────────────────────────────────┤
│ Site footer: logo lockup · two link groups · legal links · ©   │
└───────────────────────────────────────────────────────────────┘
```

Two variants of the top of the page, and they are not interchangeable:

- **Homepage** — a full-width tinted band (`.home-header`) placed directly inside `<main>`, with no breadcrumb: a breadcrumb on the site homepage would only point back to itself. The `h1`, intro and in-page search stack vertically in that order, with a visible label (`.search-label`) above the search and the large search variant (`.search--lg`). One column on small screens; from 40rem the band is a three-column grid and the content wrapper spans the first two columns, so the third column stays empty. The band has extra vertical padding. The rest of the page sits in `<div class="container">`. Used by `index.html`.
- **Standard page** — no breadcrumb, then `h1` and intro: `<main id="main-content" class="container">`. The default variant stays available for documents and inner standard pages, in the body on the page background.
- **Service or topic homepage** — a full-width tinted band (`.page-header`, `--color-page-header-bg`) carrying `breadcrumb--in-header`, the `h1` and an optional one-line intro. Used by `transport-and-streets.html`. The band is placed directly inside `<main>`, *outside* the container, so its background runs edge to edge while the content still lines up; the rest of the page then sits in `<div class="container">`.
- **Content page** — one question or one task, and no page below it. No band. The default breadcrumb sits in its own standard `.container` directly inside `<main>`, at the top of the page, so its left edge and its distance below the header match the in-header breadcrumb. The `h1` and body then sit in a separate `<div class="container container--narrow">`, which caps the text column at 40rem plus the gutters. Used by `report-a-pothole.html` (`<main id="main-content">`).

A **topic homepage** (`roads-and-highways.html`) uses the same band and full `.container` as a category homepage, so the breadcrumb, `h1` and intro sit in the same place at both levels. Its body is a set of link lists, not cards; `.link-list` caps each list at 40rem so the rows stay readable.

The **page not found** page (`404.html`, in both sites) follows the GOV.UK pattern and the GOV.UK Design System guidance: no breadcrumb, no feedback band, an `h1` of “Page not found” and three short paragraphs in `container--narrow`. It does not blame the user and shows no error code. The last paragraph links onward: Contact on the demo, Overview in the docs.

The header, both panels and the footer are **structurally identical on every demo page**; the feedback band is on every page except `404.html`. Footer, feedback and callout are identical in the docs site too (the docs header and footer deliberately have a reduced variant — see §5.1 and §7).

## 5. Component inventory

Each component is a class in the shared stylesheet plus the markup pattern that uses it. Live previews and copyable markup for all of them are in `docs/components.html`; §5.6 tabulates what exists where.

### 5.1 Shell and chrome

- **Skip link** (`.skip-link`) — visually hidden, appears on keyboard focus, jumps to `#main-content`. First thing in `<body>` on every page. Not previewable in the docs because it only appears on focus.
- **Utility bar** (`.utility-bar`) — thin black bar above the primary bar, right-aligned list, hairline dividers between items at `--border-width-thin`, focus ring inverted to the bar's text colour. Demo: Accessibility · Cymraeg · My account (with a person glyph). Docs: a single "View demo site" link.
- **Primary bar** (`.global-header__bar`) and **logo** (`.logo` + `.logo__mark`) — logo lockup left, toggles in `.global-header__actions` on the right, minimum height 3.5rem. `.logo__mark` is a square grey placeholder standing in for a crest; the footer lockup uses `.footer-logo__mark` at double size.
- **Header toggle** (`.header-toggle`) — borderless text-and-icon button (`Menu`, and a search button labelled only for assistive technology). Two icons per toggle: `.svg--closed` and `.svg--open`, swapped by `[aria-expanded]` in CSS. Hover is `--color-surface-muted`; the open state takes the panel background plus a 4px inset underline in `--color-border-strong`. One panel open at a time; Escape closes it and returns focus to the toggle; opening the search panel moves focus into its input.
- **Header panel** (`.header-panel`, `.header-panel__title`) — opens **in the page flow**, pushing content down rather than covering it. Does not close on outside click. Two panels: `#menu-panel` (`.header-nav`, two groups — "Services and information" as a 12-item link list, `.header-nav__cols`, two columns from the large breakpoint, "Council activity" with four links and one-line descriptions; the panel is 2fr/1fr from the same point) and `#search-panel` (label + `.search`).
  - Progressive enhancement: page markup is authored **expanded** (`aria-expanded="true"`, panels visible, both icons present). `js/components.js` collapses them on load. Without JavaScript the menu and search stay open and usable.
- **Homepage header** (`.home-header`, `.home-header__inner`, `.home-header__content`, `.home-header__intro`, `.home-header__search`) — the tinted welcome band at the top of the homepage: `h1`, intro and a labelled `.search--lg` stacked in one column. See §4. The search input takes its label from `.search-label` (see §5.2).
- **Page header** (`.page-header`, `.page-header__intro`) — the tinted band described in §4. Intro is optional and capped at 40rem.
- **Breadcrumb** (`.breadcrumb`, `.breadcrumb--in-header`) — one component, two variants. Default: sits at the top of `<main>` in a standard `.container` on the page background, above the `h1`, and lists the ancestors with no `aria-current`, because the `h1` below names the page; used by `report-a-pothole.html`. In-header: no background of its own, ancestors only, extra bottom padding inside the band; used by the category and topic homepages. Both variants share the same left edge and the same top padding, so the breadcrumb does not move as the user goes from page to page. Add `aria-current="page"` to the last crumb only where a page has no `h1`.
- **Contact / help callout** (`.callout`, `.callout__text`) — icon in a large inverted circle, heading, one line of text, trailing-chevron button, on `--color-surface-muted`. Same structure, three statement copy variants: "If you need help to access a service", "If you need help to find a service", "If you cannot find what you need". The title is a statement, never a question (§10). Bottom of the page body, above the feedback band.
- **Page feedback** (`.feedback`, with `.feedback__inner`, `.feedback__title`, `.feedback__option`, `.feedback__report`) — "Is this page useful?" with Yes/No and a "Report a problem with this page". A labelled `<section>` **outside `<main>`**, between main and footer, in its own white band with a hairline top border.
  - Type: the whole band uses `--text-16` (16px), like GOV.UK's component, set once on `.feedback`. The question inherits it (`font-size: inherit`), so there is no second type declaration to keep in step. The buttons pick it up through their own `font: inherit`.
  - Small screens: the question and Yes/No share one row, as on GOV.UK — a `1fr auto auto` grid, question left, Yes and No flush right. The report button spans the full width on the row below (`grid-column: 1 / -1`), so it can never sit beside Yes/No, and its 262px label holds one line down to 320px. At 320px the question column is only 144px, so the question wraps to two lines and Yes/No stay put; from about 330px it is on one line again (154px column at 330px, 215px at 390px).
  - Large screens (from 40rem): flex row, with the report button pushed to the right (`margin-left: auto`). All four items fit on one line from 640px up: 153px question + 60px + 60px + 262px report + three 16px gaps = 583px of the 608px available, measured at 641px. Yes/No carry `min-width: 3.75rem` so the pair stays equal even though "Yes" is 4px wider than "No".
- **Site footer** (`.site-footer`) — 8px black top rule, centred square logo lockup, two labelled `<nav>` groups ("Services and information" as a 12-item 2×6 column list from the large breakpoint, "Council activity" as 8 links), each with a ruled heading; then `.footer-bottom` holding `.footer-meta` (seven legal links) and `.footer-copy`. Link groups are `.footer-nav`, and the two-column list is `.footer-nav__cols`. No crown, coat of arms or OGL logo.
  - **Note variant** (`.site-footer__note`) — the docs site uses a one-line footer instead: `<footer class="site-footer"><div class="container"><p class="site-footer__note">…</p></div></footer>`. Use it for reference/documentation pages, never for a page meant to look like a real council site.

### 5.2 Navigation and finding things

- **Search bar** (`.search`, `.search--lg`) — input plus filled icon submit button, used inline in the page body (homepage only) and inside `#search-panel`. The input has `type="search"`, `role="search"` on the form, and a **visible** `<label for>` above the field in `.search-label` (bold, `--space-2` below). `.search--lg` enlarges the input type to `--text-24` and the button to 4rem for the homepage header. **No form in either site uses placeholder text** (§10). Category and topic homepages rely on the header Search toggle, so a page never has a second search.
- **Task icon tile** (`.task-tile`) — icon over a bold centred label. Six per grid, in `.grid--6` on both the homepage and a section page. In wireframes the icon is a letter or glyph inside `.icon`; the concept mockups show outline pictograms (see §11).
- **"View all X" link** (`.view-all`) — label plus trailing chevron, pushed to the foot of a card with `margin-top: auto` so cards of unequal length still align. Also used as a plain, unadorned text link under a grid (as on `transport-and-streets.html`, "View all tasks and services").

### 5.3 Content grouping

- **Copy list** (`.copy-list`) — a plain bulleted or numbered list in body copy: what you need, steps, a list of points. Each item gets `--space-1` (4px) bottom margin, the nearest token on our scale to the 5px GOV.UK puts on a standard list item; GOV.UK's 10px is only its extra-spaced variant. Component lists (utility bar, header nav, breadcrumb, service cards, link lists, footer, docs nav) do not use this class and keep their own gaps or hairlines. Used by `report-a-pothole.html` and the docs prose.
- **Service card** (`.service-card`) — heading, optional icon in the heading slot, plain list of links, "View all" link at the foot. With an icon it reads as a **task category card** (Concept 2's "Report something" / "Apply or request"); it is the same component, not a second one.
- **Link list** (`.link-list`) — the content pages of a topic, on a topic homepage: one link per row, hairline between rows, trailing chevron, the whole row clickable. A long topic is grouped under `h2` headings ("Report a problem", "Roadworks and maintenance") rather than listed flat. The list is capped at 40rem so the rows stay readable in the wide container. Used by `roads-and-highways.html`.
- **Accordion** (`.accordion`, `.accordion__heading`, `.accordion__trigger`, `.accordion__panel`) — a real `<button aria-expanded aria-controls>` inside an `<h3>` controls the panel; the `+`/`−` marker is CSS generated content. Panels are authored open and readable without JS; `js/components.js` collapses every panel on load, so all accordions start closed. Trigger titles are statements, never questions ("How long a repair takes", "Reporting a pothole on a pavement"), because no input follows them (§10). Used on `report-a-pothole.html` ("Common questions").
- **Update list item** (`.update-list`, `.update-list__text`, `.update-list__title`, `.update-list__summary`) — a bordered panel of one or more updates: icon, bold title, one line of detail, trailing chevron, each row a link. Give each update type its own icon so status is never carried by colour. Used by `transport-and-streets.html` for "Current updates"; it is also Concept 3's "Current travel and service updates".

### 5.4 Actions

- **Button** (`.button`) — one visual style: 2px `--color-border-strong` border, white fill, black text. No primary/secondary distinction yet, that is a style-guide decision. Structural variants that do exist: `.button--lg` and `.button--chevron` (trailing `›`).
- **Icon circle** (`.icon`) — 1.5rem circle, 1px `currentColor` border, glyph inside; 2rem inside a task tile, 3rem inverted (white glyph on black) inside a callout. It is a *placeholder* for real iconography, and it is `aria-hidden` whenever adjacent text carries the meaning.

### 5.5 Layout primitives

- `.container` — 75rem max width, `--space-4` side gutters.
- `.container--narrow` — a modifier on the container for content pages and the 404 page: `max-width: calc(40rem + 2 * var(--space-4))`, so the text column is 640px and centred on a wide screen. The only place the 75rem width is overridden. A content page is one question or one task, so it reads better in one narrow column than across 1200px.
- `.section` — vertical rhythm between body blocks (`--space-12` top and bottom); `.section h2` drops to the 24pt step so section headings do not compete with the page title.
- `.grid` with `.grid--2`, `.grid--4`, `.grid--6` — see §6.

### 5.6 Coverage: what exists where

`CSS` = in both stylesheets · `Demo` = used on a demo page · `Docs` = previewed and documented in `docs/components.html`

| Component | CSS | Demo | Docs | Note |
|---|---|---|---|---|
| Skip link | ✅ | ✅ | — | focus-only, not previewable |
| Utility bar | ✅ | ✅ | ✅ | inside the header sample |
| Primary bar + logo | ✅ | ✅ | ✅ | |
| Header toggle | ✅ | ✅ | ✅ | |
| Header panel + nav | ✅ | ✅ | ✅ | |
| Page header band | ✅ | ✅ | ✅ | category and topic homepages |
| Homepage header | ✅ | ✅ | ✅ | homepage: welcome text and labelled search |
| Breadcrumb (default) | ✅ | ✅ | ✅ | content page |
| Breadcrumb (in-header) | ✅ | ✅ | ✅ | |
| Search bar | ✅ | ✅ | ✅ | page body and header panel |
| Task tile (stacked) | ✅ | ✅ | ✅ | |
| Service card | ✅ | ✅ | ✅ | with and without icon |
| View all link | ✅ | ✅ | ✅ | |
| Link list | ✅ | ✅ | ✅ | topic homepage |
| Copy list | ✅ | ✅ | ✅ | body copy in demo and docs |
| Accordion | ✅ | ✅ | ✅ | common questions on Report a pothole |
| Update list | ✅ | ✅ | ✅ | current updates panel on Transport and Streets |
| Callout | ✅ | ✅ | ✅ | |
| Page feedback | ✅ | ✅ | ✅ | |
| Site footer | ✅ | ✅ | ✅ | full variant |
| Footer note variant | ✅ | — | ✅ | docs site chrome |
| Button (`--lg`, `--chevron`) | ✅ | ✅ | ✅ | chevron on the category pages, `--lg` on the content page |
| Icon circle | ✅ | ✅ | ✅ | |
| Container / section / grid | ✅ | ✅ | ✅ | |
| Narrow content column | ✅ | ✅ | ✅ | content page and 404 |
| Docs chrome (`docs.css`) | — | — | — | docs site only, not part of the system |

Anything marked `Docs ✅` and `Demo —` exists in the library and is documented, but no page demonstrates it in context. Add it to a demo page before treating it as proven.

## 6. Layout and grid

Small screens first. The concepts were drawn at a phone width (~360–500px), so every component is designed at that width first.

**Two sizes, as in GOV.UK: small screens and large screens.** There is one breakpoint, 40rem (640px). Small screens are below it and get the default values; large screens are wider than it and get the large values. No component invents a third step.

| Class | Small screens (< 40rem) | Large screens (≥ 40rem) | Used for |
|---|---|---|---|
| `.grid` | 1 column, `--space-4` gap | same | default stack |
| `.grid--2` | 1 column | 2 columns | service cards |
| `.grid--4` | 1 column | 4 columns | in the library, no page uses it |
| `.grid--6` | 1 column | 3 columns (two rows) | popular tasks, homepage and section page — six tiles, the same style on both |

- The breakpoint is a provisional token (`--bp-large: 40rem`) but media queries use the literal rem value, because CSS custom properties do not work in media query conditions. Change both together.
- Max content width `--content-max-width: 75rem`, gutters `--space-4`.
- Vertical rhythm comes from `.section` and the spacing scale. Never a one-off margin or pixel value.
- The homepage header (`.home-header__inner`) is a three-column grid from 40rem: `.home-header__content` spans columns one and two, and column three is empty. Below 40rem there is one column.
- A page never gets its own grid. If a new arrangement is needed, add a `.grid--n` modifier here.

## 7. Two sites, one system

The project is two **independent, self-contained static sites**, both built from the same design system:

| Folder | What it is | Deployed |
|---|---|---|
| `Your Council Wireframes – Demo` | A worked example of a real council site: the thing to click through and judge. | https://your-council-wireframes-demo.space.fast/ (linked from the docs utility bar) |
| `Your Council Wireframes – Docs` | Documentation: the project overview, every component with a live preview and copyable markup, and the token tables. | https://your-council-wireframes-docs.space.fast/ (nothing links to it yet — share the URL directly) |

Splitting them keeps docs cruft (sidebar nav, code blocks, reference tables) off pages that are meant to look like a real council site, and stops the docs from having to pretend to be one.

```
Your Council/
├── DESIGN.md                     this file
├── SITEMAP.md                    the page structure the demo is building towards (§14)
├── Concepts/                      three concept mockups (PNG, colour) — reference only
├── Your Council Wireframes – Demo/
│   ├── index.html                 council homepage: home header band with welcome text and labelled search, popular tasks, services, callout
│   ├── transport-and-streets.html the one fully built section page (Concept 1), with a current updates panel
│   ├── roads-and-highways.html    topic homepage: page header band, intro, three link lists
│   ├── report-a-pothole.html      content page: default breadcrumb, narrow column, common questions accordion, start button
│   ├── 404.html                   page not found: h1 and three paragraphs, no breadcrumb, no feedback
│   ├── css/
│   │   └── styles.css             the whole design system: tokens, base, layout, components
│   └── js/
│       └── components.js          accordion + header toggles
└── Your Council Wireframes – Docs/
    ├── index.html                 overview, how to use the system, navigation concepts
    ├── components.html            every component: live preview + copyable markup
    ├── tokens.html                tokens as reference tables (ramp, aliases, type, spacing, structure)
    ├── roadmap.html               where the system is now and what comes next
    ├── 404.html                   page not found, reduced docs shell
    ├── css/
    │   ├── styles.css             byte-identical mirror of the demo stylesheet
    │   └── docs.css               docs-only chrome, additive on the shared tokens
    └── js/
        ├── components.js          byte-identical mirror of the demo behaviour file
        └── docs.js                builds the copyable samples (docs tooling only)
```

**The mirror rule.** Each site has to stay deployable on its own, so neither links across to the other's files. `css/styles.css` and `js/components.js` therefore exist **twice, and must stay byte-identical**. There is no build step to enforce that, so it is a manual rule:

> Change a component → change it in `Demo/css/styles.css` **and** `Docs/css/styles.css` in the same commit. Same for `js/components.js`. If the two ever diverge, the docs are lying about the demo.

There is no `/components` folder of isolated partials, and no `assets/icons` folder yet: `docs/components.html` replaced the partials with a live preview next to its markup, and icons are still placeholder glyphs (§11).

Folder names contain spaces and an en dash, which is awkward for scripts and URLs. Keep them for now (both sites are published from these folders); when the framework is packaged for other teams, rename to `demo/` and `docs/`.

### 7.1 Hosting and URLs

Both sites are published as plain static files on **Spacefast**, uploaded folder by folder: `index.html` at the site root, with `css/` and `js/` preserved as subfolders. There is no server logic and no build step, so the same two folders are the deployable artefact for any static host.

| Environment | URL |
|---|---|
| Demo (live) | https://your-council-wireframes-demo.space.fast/ |
| Docs (live) | https://your-council-wireframes-docs.space.fast/ |

**Source and deployment.** Each site has its own repo in the `your-council` GitHub organisation: `your-council/your-council-wireframes-demo` and `your-council/your-council-wireframes-docs`. Shared records live in `your-council/your-council-design`. Both site repos are connected to their Spacefast spaces, and the first build from each repo is live at the URLs above. **Spacefast builds are started by hand** with the "Build Now" button in the space's Builds page. Auto build is off for now. To publish a change: commit and push to `main` in the site repo, open the Spacefast Builds page, then click Build Now. The five hard-coded demo URLs do not change while the sites stay on Spacefast.

Checked against the live sites on 2026-12-07: all five pages return 200, `css/*.css` and `js/*.js` are byte-identical to the local files, and no page loses content in transit. The host adds markup at serve time — an editor script, an `og:image`/`twitter:card` pair from its screenshot service, and a data-URI favicon — so **"View source" is not the file on disk**. Copy markup from the folder, never from the browser.

**The host rewrites `.html` to extensionless URLs.** `transport-and-streets.html` 308-redirects to `/transport-and-streets`, `index.html` to `/`, `components.html` to `/components`, `tokens.html` to `/tokens`, `roadmap.html` to `/roadmap`. That canonical form has no trailing slash, which is why relative `css/` and `js/` paths still resolve there.

> **Keep the `.html` extension in the source.** Both hosts serve `/page.html`; only Spacefast also serves `/page`. A link written `components.html` works on both, a link written `components` works on one. The redirect is a host convenience, not a URL scheme to adopt.

**Only the demo's origin is hard-coded**, in five places: the docs utility bar on `index.html`, `components.html`, `tokens.html` and `roadmap.html`, and the URL table above. Everything else is relative, so either site also works from a subpath such as `https://<user>.github.io/<repo>/` without a single link change.

**Indexing is blocked by the host, not by the files.** Spacefast serves `robots.txt` with `Disallow: /` plus an `x-robots-tag: noindex, nofollow` header while the content is still being developed. Neither travels with the folder: on another host both sites become indexable unless a `robots.txt` and a `<meta name="robots" content="noindex">` are added.

**Cache.** Pages come back `s-maxage=600, max-age=0, must-revalidate`: browsers revalidate on every load, but the host edge may keep serving a copy for up to ten minutes after an upload. A change that does not appear is cache, not a failed upload.

**Google Fonts is the only third-party request** (§2). If it is blocked, every page falls back to the system stack, and the type specimen on `tokens.html` no longer shows the real face.

**Moving to GitHub Pages** — one repo per site: push the *contents* of each folder to the repo root so `index.html` is top level, add an empty `.nojekyll` to skip Jekyll, add a `.gitignore` containing `.DS_Store` (macOS recreates it, and it must not be published), then update the five demo URLs above.

## 8. Design tokens

No colour beyond a greyscale ramp. This keeps every future skin (light, dark, high-contrast, branded) equally possible, and forces layout decisions to be justified by contrast and spacing instead of colour. **Components reference the semantic aliases, never the raw greys** — the style guide stage is then a token swap, not a component rewrite.

```css
:root {
  /* Greyscale ramp — swap for brand colour at style-guide stage */
  --grey-0: #fff;
  --grey-10: #f5f5f5;
  --grey-20: #e0e0e0;
  --grey-40: #b0b0b0;
  --grey-60: #757575;
  --grey-80: #333;
  --grey-100: #000;

  /* Semantic aliases — reference these in components, not the raw greys */
  --color-page-bg: var(--grey-10);          /* page background, open header panel, active toggle */
  --color-surface: var(--grey-0);           /* cards, header, inputs, feedback, footer */
  --color-surface-muted: var(--grey-20);    /* callout, code blocks, toggle hover */
  --color-page-header-bg: var(--grey-20);   /* full-width page header band */
  --color-border: var(--grey-40);           /* input borders, callout edge */
  --color-border-subtle: var(--grey-20);    /* cards, tiles, header/footer hairlines */
  --color-border-strong: var(--grey-100);   /* buttons, active toggle underline, footer rule */
  --color-text: var(--grey-100);
  --color-text-muted: var(--grey-60);
  --color-focus: var(--grey-100);
  --color-topbar-bg: var(--grey-100);
  --color-topbar-text: var(--grey-0);
  --color-action-bg: var(--grey-100);       /* search submit button */
  --color-action-text: var(--grey-0);

  --font-body: "Atkinson Hyperlegible", system-ui, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;

  /* GOV.UK type scale. Small-screen values; large screens override from 40rem. */
  --text-16: 1rem;        --leading-16: 1.25rem;
  --text-19: 1.1875rem;   --leading-19: 1.5625rem;
  --text-24: 1.3125rem;   --leading-24: 1.5625rem;
  --text-27: 1.3125rem;   --leading-27: 1.5625rem;
  --text-36: 1.6875rem;   --leading-36: 1.875rem;
  --text-48: 2rem;        --leading-48: 2.1875rem;
  --text-80: 3.3125rem;   --leading-80: 3.4375rem;

  /* Spacing scale (4px base) */
  --space-1: .25rem;
  --space-2: .5rem;
  --space-3: .75rem;
  --space-4: 1rem;
  --space-6: 1.5rem;
  --space-8: 2rem;
  --space-12: 3rem;

  /* Structure */
  --radius: .375rem;              /* 6px, softened corners on cards, tiles, buttons, inputs, callouts */
  --border-width: 2px;            /* component edges — borders define shape and take up space */
  --border-width-thin: 1px;       /* hairlines and small icon circles */
  --content-max-width: 75rem;
  --bp-large: 40rem;              /* one breakpoint: small screens, then large */
}
@media (min-width: 40rem) {
  :root {
    --text-24: 1.5rem;    --leading-24: 1.875rem;
    --text-27: 1.6875rem; --leading-27: 1.875rem;
    --text-36: 2.25rem;   --leading-36: 2.5rem;
    --text-48: 3rem;      --leading-48: 3.125rem;
    --text-80: 5rem;      --leading-80: 5rem;
  }
}
```

Notes on the values, so nobody "fixes" them by accident:

- `--radius` is **6px, not 0**. The concept mockups use softened corners and the built pages follow them; the earlier "sharp corners" idea was dropped.
- `--border-width` is 2px so component edges are visible against a 1px-hairline world; `--border-width-thin` exists specifically for dividers and small circles.
- The focus outline is a hard-coded 3px in `:focus-visible`, not a token: outlines are reserved for keyboard focus and must never be reused as a component edge.
- `--color-page-bg` is grey-10 and `--color-surface-muted` is grey-20. Cards, header, feedback and footer are white and sit *on* the grey page, so surfaces read as raised without shadows.
- The type scale is the [GOV.UK type scale](https://design-system.service.gov.uk/styles/type-scale/); every line height is a multiple of 5px. `24` and `27` are intentionally the same size below 40rem (21px) — that is how the GOV.UK scale behaves; 27 is for exceptional use only.
- The old named sizes (`--text-xs` … `--text-2xl`) are gone. Do not reintroduce them.

**Typeface.** Atkinson Hyperlegible, free, designed by the Braille Institute to maximise legibility for low-vision readers — which puts real weight behind §10 rather than just documenting it. It does not read as final branding, so it stays honest as a placeholder. Only 400 and 700 exist; there is **no medium weight token**, and a request for one renders as regular. It is one token (`--font-body`), so a council's brand face is a one-line change later, with a system-stack fallback so no page is ever left without a legible face.

## 9. Naming conventions

- **CSS**: BEM-ish — `.component`, `.component__part`, `.component--variant` (`.accordion`, `.accordion__trigger`, `.breadcrumb--in-header`). Variants modify the shared component; they never duplicate it.
- **Files**: kebab-case. Demo pages are named after the service slug (`transport-and-streets.html`). Docs pages are named after their subject (`components.html`, `tokens.html`). One stylesheet per site plus one docs-only stylesheet; there are no per-component files.
- **Tokens**: `--category-noun` (`--color-border-subtle`, `--space-4`), and the numeric step is the value's role, not its pixel count. Type tokens are `--text-<px>` / `--leading-<px>` at the small-screen size.
- **Icons**: when real icons arrive, name them for meaning, not appearance (`icon-pothole.svg`, not `icon-triangle.svg`), so a later icon swap does not require renaming references.
- **Concept files** live in `/Concepts` as images and are reference-only; they are not pages and do not get built.

## 10. Accessibility (non-negotiable, even in wireframes)

Wireframe stage is exactly when structural accessibility is cheapest. Retrofitting semantics after visual design is far more expensive.

- Real heading hierarchy on every page: one `h1`, no skipped levels. Section headings are `h2`; card and accordion headings are `h3`. Never fake a heading with a styled `<div>` or `<strong>`.
- Icon-only controls carry visually hidden text (`.visually-hidden`). Placeholder `.icon` glyphs next to real text are `aria-hidden="true"`.
- **Forms use visible labels, never placeholder text.** Every field has a `<label for>` that stays visible above it (`.search-label`). Placeholder text disappears as soon as the user types and is not a reliable label for assistive technology or translation, so no form in either site uses the `placeholder` attribute.
- Header toggles are `<button aria-expanded aria-controls>`; panels are authored open and collapsed by JS, so menu links and search survive with no JavaScript. Escape closes an open panel and returns focus to its toggle.
- The accordion is a real button with `aria-expanded` and `aria-controls` inside a heading; its content is in the DOM in the markup, not injected by script. Panels are authored open and collapsed by JS on load, so all accordions start closed.
- Focus is always visible: a 3px solid `--color-focus` outline with 2px offset, inverted (`--color-topbar-text`, offset −3px) on the black utility bar. Check every interactive component with keyboard only.
- Colour must never be the only signal. There is none yet, and when colour arrives, update types, statuses and errors must also carry an icon and text.
- Contrast: body text is grey-100 on white or grey-10. Muted text (grey-60) clears 4.5:1 **on white only** — it is 4.2:1 on the grey-10 page background, so `--color-text-muted` belongs on white surfaces (it is currently used only by `.site-footer__note`). Don't go lighter than grey-60 for text anywhere.
- The page feedback band is a labelled `<section>` with its own `h2`, outside `<main>`, so it reads after the page content and before the footer links.
- **Questions only when an input follows.** Write headings, section names and callout titles as statements. Use a question only when it sits directly above a form control, such as "Is this page useful?" with Yes and No buttons. GOV.UK content design guidance says headings should not be questions: they are hard to frontload, and users want answers. Example: the callout title is "If you need help to access a service", not "Not sure where to start?".

## 11. What is deliberately out of scope right now

- **Colour, brand marks, imagery and real iconography.** Task tiles, the callout and the badges all use letter/glyph placeholders inside `.icon`; the concept mockups show outline pictograms, and `assets/icons` does not exist yet.
- **Marketing page patterns.** §1 argues these are the framework's differentiator, but none are built: no hero, no feature panel, no campaign band, no image-with-text block. Do not add them ad hoc to the demo — add them as components with a docs entry first.
- **Final copy and microcopy.** Labels are illustrative.
- **CMS binding.** Components take static props; data-binding is a stage 3 concern, alongside evaluating Jadu alignment.
- **More breakpoints than small and large**, and dark or high-contrast modes. Both need real content and a palette first.
- **A shared build or a shared stylesheet file.** The mirror rule (§7) is manual by design until there is a build step.

## 12. Roadmap

1. ✅ Three navigational concepts sketched (`/Concepts`).
2. ✅ Shared greyscale component CSS written.
3. ✅ Split into a demo site and a docs site.
4. ✅ Header and card styling taken from the concept mockups, still greyscale.
5. ✅ Header Menu and Search work as in-flow toggles.
6. ✅ Page feedback band and the full footer.
7. ✅ Page header band for service/topic homepages, with the in-header breadcrumb variant.
8. ✅ Typeface documented separately; type scale aligned to GOV.UK.
9. ✅ Design-system audit: this document rewritten to match both sites, truncated docs samples repaired, component coverage tabulated (§5.6).
10. ✅ Both sites published on Spacefast and verified live (§7.1): every page 200, stylesheets and scripts byte-identical, no content lost in the upload.
11. ✅ The full journey for one piece of content is built: homepage → Transport and Streets → Roads and highways → Report a pothole. Every page type in `SITEMAP.md` now exists once.
12. ✅ Homepage header: a bold welcome and a labelled search stacked in the first two columns of a three-column band; placeholders removed from every form.
13. ✅ Callout edge and component coverage tidied: the callout border uses `--color-border`; the update list is built and used on Transport and Streets; the accordion is used on Report a pothole; unused docs-only variants are removed (§5.6, §14).
14. ✅ Breadcrumb position fixed from page to page: the content page breadcrumb now sits in a standard container at the top of the page, level with the in-header breadcrumb on the homepages (§4, §5).
15. **Now**: build out the rest of the demo — a second section page using Concept 2 (task-based) or Concept 3 (status hub), or an alternate homepage to compare strategies.
16. Build the first marketing-shaped pattern (hero / campaign band) once the skeleton above is settled.
17. Pick or blend a navigation strategy per content type with stakeholders, using the working demo.
18. **Style guide**: real palette, type and iconography into `css/styles.css`, replacing the ramp and the placeholder glyphs. Component markup should need little or no change.
19. **Component suite**: document props, variants and accessibility notes properly, and align with standard Jadu components so it can plug into the CMS.
20. **GitHub Pages**: one repo per site, published from the folder contents with `.nojekyll` and a `.DS_Store` gitignore, and the five hard-coded demo URLs updated (§7.1).

## 13. How to change something

**A token** → edit `:root` in `Demo/css/styles.css`, mirror it into `Docs/css/styles.css`, update the matching table in `docs/tokens.html`, and update §8 here. Remember `--leading-*` alongside every `--text-*`.

**A component's CSS** → its one section in `css/styles.css`, tokens only (no hard-coded colours or pixel sizes), in both sites. If a page needs a variation, add a `--modifier` to the shared component; never fork the CSS for one page.

**Document a component** → add a `<section aria-labelledby>` to `docs/components.html` with a `<p>` explanation, a `<div class="preview" data-sample>` holding the exact markup (`.preview--flush` for full-width things like the header, page header, feedback and footer), and accessible ids that don't collide with the demo's. `docs.js` turns the preview's `innerHTML` into the copyable sample, so the preview must be copy-paste correct on its own.

**A new demo page** → copy the shell from `transport-and-streets.html`, keep header, page header/breadcrumb, callout, feedback and footer untouched, change only the body region inside `.container`. Wire it into the header menu, the footer and the homepage cards so it is reachable, and add it to the matching section in `SITEMAP.md`.

**New behaviour** → `js/components.js`, framework-free, no dependencies, both copies identical, loaded with a plain `<script defer>`. If it can be done in CSS, it should be: no component gets a script habit.

**A published URL** → the demo's origin is hard-coded in exactly five places (§7.1); change all five together or the docs point at a site that has moved. After an upload, allow for the host's ten-minute edge cache, then load `/` and one sub-page: a renamed page surfaces as a 404 through the `.html` rewrite, not in the local file listing.

**Then** → update §5 and §5.6 here in the same change.

## 14. Known gaps and inconsistencies

Honest list, so nobody has to rediscover these:

- **`js/docs.js` samples can carry docs-specific ids.** The previews are copy-paste markup, so duplicated `id`s (e.g. `doc-q`) must stay unique per page; check before adding a preview.
- **The docs header and footer are reduced variants** (§5.1) with no Menu/Search and no link columns. That is intentional, but it means `components.html` is the only place the full header is demonstrable — and it must stay repaired.
- **`grep` for `tokens.css` / `components.css` will find nothing**: those filenames from earlier drafts no longer exist. The single stylesheet is `css/styles.css`.
- **The site map is a plan, not a build.** `SITEMAP.md` is a plain markdown list of the sections and the pages under them. It changes no page in either site. Four demo pages exist: `index.html`, `transport-and-streets.html`, `roads-and-highways.html` and `report-a-pothole.html`. Everything else in that file is a proposal.
- **Nothing links to the docs.** The demo has no documentation link, so the docs URL is share-only until that is added.
- **No `favicon.ico` in either folder.** The host injects one; on GitHub Pages `/favicon.ico` will 404 on every page.
- **`404.html` is in both folders, but only GitHub Pages is known to serve it.** Unknown paths on Spacefast got the host's own default page at the audit, not the styled one. Check this again after the move.
- **Index-blocking is a host setting, not a file** (§7.1), so indexability changes silently the moment either site moves host.
- **The served HTML is not the file on disk** — the host injects a script, share-image meta and a favicon. Never diff live source against the repo, and never copy a snippet out of "View source".
- **Folder names have spaces and an en dash**, so paths must be quoted in every shell command (§7).
