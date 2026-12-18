# Your Council Wireframes — Design System

Status: **Stage 1 — Wireframes (black & white, structure only)**
Owner: John Kelly
Last updated: 2026-12-18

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

- **Homepage** — a full-width tinted band (`.home-header`) placed directly inside `<main>`, with no breadcrumb: a breadcrumb on the site homepage would only point back to itself. The `h1`, intro and in-page search stack vertically in that order, with a visible label (`.search-label`) above the search and the large search variant (`.search--lg`). One column on small screens; from 40rem the band is a three-column grid and the content wrapper spans the first two columns, so the third column stays empty. The band has extra vertical padding. The rest of the page sits in `<div class="container page-body">`. Used by `index.html`.
- **Standard page** — no breadcrumb, then `h1` and intro: `<main id="main-content" class="container page-body">`. The default variant stays available for documents and inner standard pages, in the body on the page background.
- **Service or topic homepage** — a full-width tinted band (`.page-header`, `--color-page-header-bg`) carrying `breadcrumb--in-header`, the `h1` and an optional one-line intro. Used by `transport-and-streets.html`. The band is placed directly inside `<main>`, *outside* the container, so its background runs edge to edge while the content still lines up; the rest of the page then sits in `<div class="container page-body">`.
- **Content page** — one question or one task, and no page below it. No band: the default breadcrumb sits in the page body on the page background, above the `h1`, and the container carries `container--narrow`, which caps the text column at 40rem plus the gutters. Used by `report-a-pothole.html` (`<main id="main-content" class="container container--narrow page-body">`).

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
- **Page header** (`.page-header`, `.page-header__intro`, `.page-body`) — the tinted band described in §4. Intro is optional and capped at 40rem.
- **Breadcrumb** (`.breadcrumb`, `.breadcrumb--in-header`) — one component, two variants. Default: sits in the page body on the page background, above the `h1`, and lists the ancestors with no `aria-current`, because the `h1` below names the page; used by `report-a-pothole.html`. In-header: no background of its own, ancestors only, extra bottom padding inside the band; used by the category and topic homepages. Add `aria-current="page"` to the last crumb only where a page has no `h1`.
- **Contact / help callout** (`.callout`, `.callout__text`) — icon in a large inverted circle, heading, one line of text, trailing-chevron button, on `--color-surface-muted`. Same structure, three copy variants across the concepts: "Not sure where to start?", "Can't find what you need?", "Need help?". Bottom of the page body, above the feedback band.
- **Page feedback** (`.feedback`, with `.feedback__inner`, `.feedback__title`, `.feedback__option`, `.feedback__report`) — "Is this page useful?" with Yes/No and a "Report a problem with this page". A labelled `<section>` **outside `<main>`**, between main and footer, in its own white band with a hairline top border.
  - Type: the whole band uses `--text-16` (16px), like GOV.UK's component, set once on `.feedback`. The question inherits it (`font-size: inherit`), so there is no second type declaration to keep in step. The buttons pick it up through their own `font: inherit`.
  - Small screens: the question and Yes/No share one row, as on GOV.UK — a `1fr auto auto` grid, question left, Yes and No flush right. The report button spans the full width on the row below (`grid-column: 1 / -1`), so it can never sit beside Yes/No, and its 262px label holds one line down to 320px. At 320px the question column is only 144px, so the question wraps to two lines and Yes/No stay put; from about 330px it is on one line again (154px column at 330px, 215px at 390px).
  - Large screens (from 40rem): flex row, with the report button pushed to the right (`margin-left: auto`). All four items fit on one line from 640px up: 153px question + 60px + 60px + 262px report + three 16px gaps = 583px of the 608px available, measured at 641px. Yes/No carry `min-width: 3.75rem` so the pair stays equal even though "Yes" is 4px wider than "No".
- **Site footer** (`.site-footer`) — 8px black top rule, centred square logo lockup, two labelled `<nav>` groups ("Services and information" as a 12-item 2×6 column list from the large breakpoint, "Council activity" as 8 links), each with a ruled heading; then `.footer-bottom` holding `.footer-meta` (seven legal links) and `.footer-copy`. Link groups are `.footer-nav`, and the two-column list is `.footer-nav__cols`. No crown, coat of arms or OGL logo.

  - **Note variant** (`.site-footer__note`) — the docs site uses a one-line footer instead: `<footer class="site-footer"><div class="container"><p class="site-footer__note">…</p></div></footer>`. Use it for reference/documentation pages, never for a page meant to look like a real council site.

### 5.2 Navigation and finding things

- **Search bar** (`.search`, `.search--lg`) — input plus filled icon submit button, used inline in the page body (homepage only) and inside `#search-panel`. The input has `type="search"`, `role="search"` on the form, and a **visible** `<label for>` above the field in `.search-label` (bold, `--space-2` below). `.search--lg` enlarges the input type to `--text-24` and the button to 4rem for the homepage header. **No form in either site uses placeholder text** (§10). Category and topic homepages rely on the header Search toggle, so a page never has a second search.
- **Task icon tile** (`.task-tile`) — one component, two variants: stacked (default; icon over bold centred label) and `.task-tile--inline` (icon left). Six per grid, in `.grid--6` on both the homepage and a section page. In wireframes the icon is a letter or glyph inside `.icon`; the concept mockups show outline pictograms (see §11).
- **"View all X" link** (`.view-all`) — label plus trailing chevron, pushed to the foot of a card with `margin-top: auto` so cards of unequal length still align. Also used as a plain, unadorned text link under a grid (as on `transport-and-streets.html`, "View all tasks and services").

### 5.3 Content grouping

- **Copy list** (`.copy-list`) — a plain bulleted or numbered list in body copy: what you need, steps, a list of points. Each item gets `--space-1` (4px) bottom margin, the nearest token on our scale to the 5px GOV.UK puts on a standard list item; GOV.UK's 10px is only its extra-spaced variant. Component lists (utility bar, header nav, breadcrumb, service cards, link lists, footer, docs nav) do not use this class and keep their own gaps or hairlines. Used by `report-a-pothole.html` and the docs prose.
- **Service card** (`.service-card`) — heading, optional icon in the heading slot, plain list of links, "View all" link at the foot. With an icon it reads as a **task category card** (Concept 2's "Report something" / "Apply or request"); it is the same component, not a second one.
- **Link list** (`.link-list`) — the content pages of a topic, on a topic homepage: one link per row, hairline between rows, trailing chevron, the whole row clickable. A long topic is grouped under `h2` headings ("Report a problem", "Roadworks and maintenance") rather than listed flat. The list is capped at 40rem so the rows stay readable in the wide container. Used by `roads-and-highways.html`.
- **Accordion** (`.accordion`, `.accordion__heading`, `.accordion__trigger`, `.accordion__panel`) — a real `<button aria-expanded aria-controls>` inside an `<h3>` controls the panel; the `+`/`−` marker is CSS generated content. Panels are authored open and readable without JS; `js/components.js` applies the collapsed state. Built and documented, but **not yet used on a demo page** (Concept 3 only).
- **Update list item** — icon, heading, one line, trailing chevron, inside a bordered panel (Concept 3's "Current travel and service updates"). **Not built.** When built, each update type needs a distinct outline icon so status is never carried by colour.

### 5.4 Actions

- **Button** (`.button`) — one visual style: 2px `--color-border-strong` border, white fill, black text. No primary/secondary distinction yet, that is a style-guide decision. Structural variants that do exist: `.button--lg`, `.button--chevron` (trailing `›`), and icon-left by putting a `.icon` first.
- **Icon button** (`.icon-button`) — square 2.5rem, icon only, with visually hidden text. Documented; the demo header uses `.header-toggle` instead, so this is currently a docs-only component.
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
| Task tile (inline) | ✅ | — | ✅ | docs only |
| Service card | ✅ | ✅ | ✅ | with and without icon |
| View all link | ✅ | ✅ | ✅ | |
| Link list | ✅ | ✅ | ✅ | topic homepage |
| Copy list | ✅ | ✅ | ✅ | body copy in demo and docs |
| Accordion | ✅ | — | ✅ | not on a demo page yet |
| Update list item | — | — | — | Concept 3 only, to build |
| Callout | ✅ | ✅ | ✅ | |
| Page feedback | ✅ | ✅ | ✅ | |
| Site footer | ✅ | ✅ | ✅ | full variant |
| Footer note variant | ✅ | — | ✅ | docs site chrome |
| Button (`--lg`, `--chevron`, icon-left) | ✅ | ✅ | ✅ | chevron on the category pages, `--lg` on the content page; icon-left docs only |
| Icon button | ✅ | — | ✅ | docs only |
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
