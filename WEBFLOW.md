# Webflow handoff

A guide to building this site in Webflow (by hand or with the Webflow MCP) from the code in this repo. The HTML and CSS already follow **Client-First** and Webflow's structure, so the plan is a 1:1 copy: same classes, same values, same variables.

## Files

| File | What it is | In Webflow |
|---|---|---|
| `index.html` | Structure and content, with Client-First classes | Rebuilt in the Designer, element by element |
| `assets/css/webflow.css` | Everything the Designer can do: variables, tag styles, classes, combos, states and breakpoints | Variables + Style panel |
| `assets/css/custom.css` · **Part A** | What the Designer can't express | Client-First `global-styles` embed |
| `assets/css/custom.css` · **Part B** | Local stand-ins for native Webflow features | **Not ported** |
| `assets/js/custom.js` | Custom behaviour (scroll animations, form validation, team bio modals, `data-topic`) | Site settings › Custom code › Footer code |
| `assets/js/webflow-preview.js` | Local stand-ins for Navbar, Tabs, scroll and form submission | **Not ported** |
| `assets/img/*` | Images and logos. File names are lowercase and hyphenated (`team/dennis-sparks.avif`); keep them that way when uploading | Assets panel |
| `tools/patterns/` | Generator for the dot patterns in `assets/img/patterns/`, sampled from the mark (see its README) | **Not ported**; only its SVGs are uploaded |

## Conventions (Client-First)

- **Section structure:** `section_[name]` › `padding-global` › `container-large` › `padding-section-large` (or `-medium`) › content.
  - Stonehaven way lives inside About, after `about_note`: `about_way` (grid 4fr / 7fr, 48px gap; one column from Tablet; a 1px `dark--line` top border with margin and padding 80 / 64 / 56 acts as the divider) holds `about_way-intro` (`section-header_eyebrow is-alternate`, `about_way-heading` h3, `about_way-text`) and the `about_quote` card (135° navy→night gradient at partial opacity, `dark--line` border; Figure: `about_quote-icon`, Blockquote `about_quote-body` › `about_quote-text`, Figcaption `about_quote-author` with "Name, Role").
  - Hero: `section_hero` is `color-dark/navy` with `patterns/hero-bands.svg` (right center, no repeat), a halftone of the mark's three bands sampled from the logo. From Tablet down it swaps to `patterns/hero-bands-mobile.svg` (right bottom), which fades out upward so the dots stay below the copy, around the dashboard.
  - Footer wordmark: `footer_wordmark` holds an Image, `footer_wordmark-image` (`patterns/footer-wordmark.svg`, "Stonehaven" in halftone dots sampled from the rendered Public Sans type), 100.9% wide with a −.9% left margin so the letters line up with the container; the image is the top 62% of the word, so the page bottom cuts it. A second Image with `is-mobile` (`footer-wordmark-mobile.svg`, coarser grid) replaces it from Mobile Landscape down.
  - Audiences: `audiences_component` is a 1fr / hub / 1fr grid. The hub column is 264px on Desktop and 300px from 1280 up, so the side cards give the center more room. `audiences_hub-line-horizontal` matches that width (left −94px / −112px). Its gradient leaves a gap where the node sits (35.6061–64.3939% / 37.3333–62.6667%). If the hub width changes, update the left offset, width and gap together. Hub labels max out at 252px, so each one falls on two lines. They keep 36px from the node so they clear its rings.
  - Reinsurers cards: one continuous dot wave runs through the three `reinsurers_card`s, sitting behind the content. The asset is `patterns/reinsurers-wave.svg`, the mark's middle band rotated 90° (sampled, never redrawn). Its dots are small on the left (readability) and grow gently to the right. Each card uses the same image at `calc(300% + 32px) auto` (three cards plus two 16px gaps; custom property) and shows its own slice: the base is `left bottom`, `is-middle` is `center bottom`, `is-last` is `right bottom`. The gaps hide the image, so the wave reads as passing through the cards. From Tablet down the cards stack, so all three (combos included) swap to `patterns/reinsurers-wave-mobile.svg` at `center bottom`, `100% auto`, the whole wave in each card (`170% auto` from Mobile L down, so it doesn't shrink to a speck). If the grid gap changes, update the `+ 32px`. Below the cards, `reinsurers_facts` uses the same 3-column grid and each `reinsurers_fact` has the cards' inset as horizontal padding (40px; 20px from Mobile L down), so the facts line up with the card content.
  - Claims: `section_claims` is a black band (`#000`, `padding-section-medium`). `claims_component` is a centered row (column on Mobile): the round `claims_icon` (Code Embed with the shield icon; its rings are box-shadow spreads) and `claims_content` (max 560px) with a `section-header_component is-flush is-left` without eyebrow. `is-left` aligns the header left and tightens its gap to 12px; on the text it swaps `balance` for `pretty`, so lines fill the width. The icon glow (`drop-shadow` filter) is in `custom.css`. Current look: the light variant, `is-light` on `section_claims`, `claims_component` and `claims_icon` (mint `green-50` band with `patterns/claims-shield-outline.svg`, six concentric shield outlines in dots, the whole asset (880×1040, shield centered). Position `calc(100% + 440px) center` puts the shield's center on the section's right edge (half shows); from 1440 up `calc(50% + 720px) center` pins it to a 1440 frame, so wide screens show the full width. Both `calc()` values are custom properties; `claims-shield-outline-mobile.svg` top-right from Tablet down; component left-aligned, stacked from Tablet down; white 64px icon with two green rings). The heading drops `is-green` and the text uses `is-green-dark`. Removing the combo classes (and restoring `is-green` on heading and text) brings back the black version.
  - About and Team share `section_about` (Stonehaven way gradient). Team sits in `about_team` (`id="team"`, top margin 144 / 112 / 96px) after `about_family`, with its own `section-header_component is-alternate`.
- **Custom classes:** `[component]_[element]`, for example `hero_dashboard-row` or `platform_signal-label`.
- **Variants:** combo classes prefixed with `is-`, for example `button is-secondary`, `tag is-primary` or `insights_card is-tint`.
- **Global classes** (no underscore): `button`, `tag`, `icon-tile`, `arrow-link_component`, `section-header_component`, `cta-banner_component`.
- **Client-First utility classes:** `page-wrapper`, `main-wrapper`, `padding-global`, `container-large`, `padding-section-large`, `padding-section-medium`.
- **Icons with two classes:** `programs_pillar-icon icon-tile` (custom class + global). The custom class only sets the grid placement (`grid-row: span 2`).
- **Unstyled classes:** some classes only provide structure (`hero_content`, `section-header_title-wrap`…) and have no styles. Create them anyway to keep the structure.
- **Units:** values are in px, matching the approved design. If rem is preferred (Client-First recommends it), the conversion is 1rem = 16px.

## Variables

They all live in `:root` in `webflow.css`. In Webflow, create them with the same names in one collection organised in folders:

- **Colors:** `color-brand/*`, `color-dark/*`, `color-on-dark/*`, `color-light/*`, `color-text/*`, `color-border/*` and the palette folders `color-blue/*`, `color-purple/*`, `color-green/*`, `color-orange/*` and `color-gray/*` (only the steps in use).
- **Typography:** `font/heading` (Public Sans), `font/body` (Inter), `tracking/heading` and `tracking/body`.
- **Radius:** `radius/small` (4px) and `radius/medium` (6px).

The few loose colors outside the variables are only in embedded SVGs or in `custom.css`.

## Breakpoints

| CSS | Webflow |
|---|---|
| base | Desktop (992px+), the starting point |
| `@media (max-width:991px)` | Tablet |
| `@media (max-width:767px)` | Mobile (L) |
| `@media (max-width:479px)` | Mobile |

These are Webflow's four default breakpoints (verified on the test site with the MCP). Two of the large breakpoints are used, each for a single rule:

| CSS | Webflow | Used for |
|---|---|---|
| `@media (min-width:1280px)` | 1280px | Audiences: wider hub column (300px) and its horizontal line |
| `@media (min-width:1440px)` | 1440px | Claims: shield background pinned to a 1440 frame |

1920px is not used. Keep the large breakpoints to these two rules, so the number of breakpoints stays low. That's why the gap between menu links is fixed at 24px: at 30px the menu doesn't fit at 992px.

## Tag styles

In `webflow.css`, sections "Tags" and "Typography scale": `body`, `a`, `h1`–`h6` and `p`. In Webflow they go in the Style panel on Body, All Links, All H1–H6 Headings and All Paragraphs.

## Typography

**Rule:** component classes never change the size of a heading or a paragraph. They only set color, margins, max width or, in a few cases, the font family or weight (for example the quote).

**Headings:** each heading takes the size of its tag. To make it look like another level without changing the semantics, add the matching `heading-style-hX` class (h3 to h6 exist; h1 and h2 are only used as tags, so they have no class), for example `<h3 class="programs_pillar-title heading-style-h5">`.

| Level | Size | Weight | Line height | Font |
|---|---|---|---|---|
| h1 | clamp(2.5rem, 4vw, 3.375rem) | 600 | 1.12 | Public Sans |
| h2 | clamp(2.125rem, 3.25vw, 2.75rem) | 600 | 1.08 | Public Sans |
| h3 / `heading-style-h3` | clamp(1.75rem, 2.6vw, 2.2rem) | 600 | 1.2 | Public Sans |
| h4 / `heading-style-h4` | clamp(1.5rem, 2.05vw, 1.75rem) | 600 | 1.3 | Public Sans |
| h5 / `heading-style-h5` | clamp(1.25rem, 1.6vw, 1.375rem) | 600 | 1.3 | Public Sans |
| h6 / `heading-style-h6` | .9rem | 600 | 1.2 | Inter |

h1 to h5 use `tracking/heading` and h6 uses `tracking/body`.

On desktop (from about 1360px) the sizes are 54 / 44 / 35.2 / 28 / 22px, roughly a 1.25 step between levels; h1 to h5 shrink gradually on narrower screens down to 40 / 34 / 28 / 24 / 20px. h6 sits outside the ratio on purpose: it's a small Inter label that matches the section eyebrow.

**Paragraphs:** body text is 1rem with a 1.6 line height, inherited across the site. On top of that there are two utility sizes:

| Class | Size | Line height |
|---|---|---|
| `text-size-small` | .9rem | 1.6 (inherited) |
| `text-size-tiny` | .8125rem | 1.5 |

**Exception:** the text inside illustrations (hero dashboard, Platform portal, Who we work with node), tags and list links is UI, not reading text. These keep their own sizes in their component class.

## Icons

- **Library:** [Lucide](https://lucide.dev) (ISC license, free for commercial use). The site's SVGs come from `lucide-static@0.460.0`.
- **Adding a new one:** copy the SVG from lucide.dev, remove its class, keep `stroke="currentColor"` and add `aria-hidden="true"`. In Webflow it can go inline (the MCP converts it to DOM elements) or inside a Code Embed with the class on the embed.
- **Stroke width** by size, so every icon looks like it has a similar stroke (about 1.5px):

| Size | `stroke-width` | Where |
|---|---|---|
| 32px | 1.5 | Claims icon (`claims_icon`) |
| 22–24px | 1.75 | Content icons (`icon-tile`, `proof_icon`, `about_quote-icon`) |
| 18px | 2 | Hero dashboard |
| 16px | 2.25 | `arrow-link` arrow |
| 14px | 2.5 | Platform signals |

- **Icons in use:** arrow-right, clock, shield, cpu, search-check, award, users, quote, user, trending-up, briefcase, house, layers, map-pin, file-check, coins, eye, shield-check, triangle-alert, check, x (modal close), arrow-up-right (external link) and chevron-down (select arrow, in `assets/img/select-chevron.svg`).
- **Not from Lucide:** the Ledgebrook and Stonehaven marks and the LinkedIn logo (team bio modal) are brand logos, not icons, and are not replaced.

## Native elements

| Part of the site | Webflow element | Notes |
|---|---|---|
| Header | **Navbar** | `navbar_component` (Navbar) › `navbar_container` › `navbar_logo-link` (Brand), `navbar_menu` (Nav Menu) with `navbar_link` (Nav Links), `navbar_divider`, `navbar_login`, `navbar_button`, and `navbar_menu-button` (Menu Button) with two Lucide icons, `navbar_menu-icon` (menu) and `navbar_menu-icon is-close` (x), replacing Webflow's default icon. Collapses on Tablet. |
| MGAs / Reinsurers switch | **Tabs** | `hero_tabs` (Tabs) › `hero_tabs-menu` (Tabs Menu) with `hero_tab-link` (Tab Links), `hero_tabs-content` (Tabs Content) with two `hero_tab-pane`. The active tab is styled in the Current state (`.w--current`). |
| Form | **Form Block** | Sits in `contact_form-wrapper`, a light card on the right of `contact_component` (a 900px dark container with 32px padding and gap, and `contact_content` on the left; they stack from Tablet down). The submit button is `button is-blue`, the variant for light surfaces. `form_component` (Form Block) › `form_form` (Form), `form_message-success` (Success Message), `form_message-error` (Error Message). Fields: `form_input`, `form_input is-select` and `form_input is-text-area`. Two columns (First name | Last name, Work email | Inquiry type) and the message full width (`form_field-wrapper is-full`); one column on Mobile. |
| About cards with a link | **Link Block** | `about_family-card` › `about_family-header` (`about_family-logo` + `about_family-name`), `about_family-role`, `about_family-footer` (`about_family-url` + `about_family-icon`, the ↗ arrow). The Stonehaven card is a Div, not a link: its footer shows the URL without the icon and takes `is-current`, like its card and role. |
| Lists | **List / List Item** | `proof_list`, `about_family-list`, `insights_*-list`, `footer_link-list`, `programs_orbit-steps` |
| Team grid | **List / List Item** | `team_list` is a wrapping flex row centered horizontally, and every `team_card` is a quarter of the width minus the gaps (a third on Tablet, half on Mobile): 4, 4 and 3 cards, with the last row centered. Each card with a photo has `team_card-blur` (three `team_card-blur-layer` Divs, `is-2` and `is-3` blur more) between the photo and `team_card-overlay`: a progressive blur behind the text. |
| Icons, Platform and hero charts, Ledgebrook logos | **Code Embed** | The class goes on the embed (for example `proof_icon` or `platform_chart-plot`) and the `<svg>` goes inside. |
| Team bio modal | **Custom Element** (tag `dialog`) | One per member, inside its `team_card` (List Item): `team_modal` › `team_modal-content` › `team_modal-media` (`team_modal-image`, `team_modal-linkedin`), `team_modal-body` (`team_modal-name heading-style-h5`, `team_modal-role`, `team_modal-bio` as Rich Text) and `team_modal-close`. Don't set `display` on `team_modal`: the browser hides a closed dialog. The card's `team_card-button` opens it. A member without a bio (David Shleifer) has no modal, and the card's button is a link to LinkedIn. |
| Platform ring | **Code Embed** | `programs_orbit-embed` with the `<svg class="orbit-svg">`. The animation is in `custom.css`. |

## Recommended components

- **Navbar** and **Footer.**
- **CTA banner** (`cta-banner_component`). Used three times, with props for title, text, button text, button link, `id` and `data-topic`. Style: `color-dark/night` with `button is-purple` (Programs, Platform and Careers inside About) and a background image: `patterns/cta-dots.svg` (right center, no repeat) on Desktop, swapped for `patterns/cta-dots-mobile.svg` (right bottom) from Tablet down. The dots are a halftone sampled from the mark's own three bands (never redrawn curves) behind the button and fade out before the copy. Careers also takes `is-team-row`, which narrows it to the width of the last row of cards (three of four) on Desktop; full width from Tablet down.
- **Section header** (`section-header_component`). Props: eyebrow, title and text. The `is-alternate` variant is for dark blue sections and `is-green` for the green theme (Reinsurers: green eyebrow, pure white heading, no blue tint). `is-compact` / `is-flush` control the bottom margin. In the green theme, card titles, fact values and `button is-green` (white fill, dark green text) also use pure white instead of `color-on-dark/primary`.

## Interactions to build

1. **Navbar on scroll** (Page scroll, from about 40px). Mirrors Part B of `custom.css`:
   - `navbar_background`: 60px tall, background `rgba(255,255,255,.92)`, shadow `0 1px 0` `color-border/primary` and blur.
   - `navbar_container`: 60px tall.
   - `navbar_logo`: 36px tall, and the light logo swaps for the dark one (`navbar_logo is-dark`).
   - Navbar text switches to `color-text/primary`.
   - `navbar_divider`: background `rgba(30,52,75,.3)`.
   - `navbar_button`: background `color-brand/blue` and white text (hover `color-brand/blue-dark`).
2. **Open navbar on Tablet and Mobile:** `color-dark/night` background, links stacked with a 12px gap, `navbar_divider` as a full-width line, and Partner login (left) and Contact us (right) on one row. The values are in Part B of `custom.css`.

## Custom code

- **`custom.css` Part A**, in the `global-styles` embed:
  - Focus outline and smooth scrolling.
  - Menu button: swaps the menu icon for the close icon while the menu is open (`.w--open`).
  - Arrow link hover: underline and icon nudge, also when hovering the card.
  - Ring pulse on `audiences_hub-node` and `claims_icon` (keyframes that animate the box-shadow rings; off with reduced motion); `claims_icon is-light` has its own two-ring pulse and no glow.
  - Audiences cards gradient border (`is-blue` from the top-left, `is-green` from the top-right): a transparent border plus two background layers clipped to padding box and border box.
  - Top light ("lamp") on Programs (blue) and Reinsurers (green): `::before` wash and `::after` lit bar; each section's `padding-global` sits above them (`z-index:1`).
  - Success message fade-in.
  - Platform ring.
  - Press items: cover zoom and blue title on hover of `insights_press-card`.
  - Team cards: the `team_card-button` covers the whole card (`::after`), photo zoom and arrow-link hover on card hover.
  - Team bio modal: backdrop, fade-in, no page scroll while open, and no margin under the last bio paragraph.
  - Scroll animations: hidden state, keyframes and timing variables (`--anim-duration`, `--anim-distance`, `--anim-ease`).
  - Chart lines that draw in (`data-draw`) once their animated ancestor is revealed.
  - Platform charts: hovering a legend item or a line highlights that series and dims the other (`data-series`, with `:has()`).
- **`custom.js`:**
  - Scroll animations: reveals `[data-animate]` elements the first time they enter the viewport and staggers the ones that enter together (90ms apart).
  - Preselects the inquiry type from the `data-topic` attribute.
  - Team bio modals: opens the dialog named in `data-modal-open`; the close button, Esc and a backdrop click close it.
  - Form validation. Runs before Webflow's submission and stops it if there are errors.
- **Head code** (Site settings › Custom code › Head code):
  - The scroll-animations `<script>` from the `<head>` of `index.html`. It adds `anim-ready` to `<html>` so animated elements start hidden, skips it for reduced motion and shows everything if `custom.js` hasn't run after 3s. Without it nothing animates, and nothing stays hidden either.
  - `<meta name="robots" content="noindex, nofollow">` while the site is in review. Also turn on Site settings › SEO › "Disable Webflow subdomain indexing" for the webflow.io staging domain.
- **Custom attributes to add:**
  - Scroll animations, reusable on any element:
    - `data-animate="fade-up"` animates the element; `data-animate-children="fade-up"` animates each direct child (use it on lists, grids and section headers).
    - Types: `fade-up` (default), `fade`, `fade-left` (enters from the left), `fade-right` (enters from the right) and `scale`.
    - `data-animate-delay="150"` adds a delay in ms.
    - Charts (inside the Code Embeds): `data-draw` on a line reveals it from left to right, `data-draw="fade"` fades a fill or a secondary line in after it. Used on the hero chart and both Platform charts.
  - Platform chart series: `data-series="actual"` / `data-series="plan"` on each `platform_legend-item` and on its matching `<path>`.
    - In use: every `section-header_component`, the hero (`hero_tabs-menu`, `hero_heading`, `hero_tabs-content`, `hero_dashboard`), `proof_list`, `audiences_component`, `programs_pillar-list`, `programs_orbit`, every `cta-banner_component`, `reinsurers_cards`, `reinsurers_facts`, `platform_portal`, `about_family-list`, `about_note`, `about_way`, `team_list`, `insights_component` and `contact_component` (one block, so the form enters with its intro).
  - `data-topic` on the buttons that preselect the inquiry type.
  - `data-modal-open="bio-<slug>"` and `aria-haspopup="dialog"` on each `team_card-button`, the matching `id` and `aria-labelledby` on its `team_modal`, and `data-modal-close` plus `autofocus` on `team_modal-close`.
  - Anchor ids: `#programs`, `#reinsurers`, `#platform`, `#about`, `#team`, `#insights`, `#contact`, `#contact-sec`, `#portal`, `#careers`, `#press`, `#industry-insights` and `#claims-philosophy`.
  - The `aria-*` and `role` attributes in the HTML.

## Properties without a Style panel control

In `webflow.css` they're marked with `/* custom property */`. Add them with "+ Add custom property" in the Style panel:

- `text-wrap: balance`
- `clip` (accessible step list)
- `appearance: none` (select)
- `resize: vertical` (textarea)
- `mask-image` and the `-webkit-` prefixes for `backdrop-filter` and `mask-image` (team card blur)
- `background-position` with `calc()` (Claims shield: `calc(100% + 440px) center`, and `calc(50% + 720px) center` from 1440 up)
- `background-size` with `calc()` (Reinsurers cards wave: `calc(300% + 32px) auto`)

## MCP connection checks

Test run on Nov 15, 2026 on the "Website Test" site, building the Reinsurers section with `data_whtml_builder` (HTML + CSS in one step).

**Confirmed:**
- [x] **Breakpoints:** Desktop (base), Tablet ≤991, Mobile (L) ≤767 and Mobile ≤479. Tablet styles are saved to their breakpoint.
- [x] **`clamp()`:** saved as-is in `font-size`.
- [x] **`line-height: normal`:** accepted.
- [x] **Radial `70% 60% at 90% 0%` + linear background:** accepted.
- [x] **`text-wrap: balance`:** saved as a class property.
- [x] **Combo classes** (`section-header_eyebrow is-alternate`, `icon-tile is-dark`) and **stacked classes** (`reinsurers_card-title heading-style-h4`).
- [x] **States:** the `button` `:hover` is saved.
- [x] **Attributes:** `id`, `aria-*` and `data-topic` are kept.
- [x] **Tags:** `section`, `h2`/`h3` (Heading with its level), `p` (Paragraph) and `a` (Link).
- [x] **Inline SVG:** converted to DOM elements (`svg`, `path`, `circle`) with their attributes, no Code Embed needed, and keeps `currentColor`.

**Watch out for:**
- **Fonts:** Inter and Public Sans aren't installed automatically ("missing_font"). Add them in Site settings › Fonts (Google Fonts) before building. Also, `font-family` is saved without the fallback list (just "Inter" or "Public Sans").
- **Unstyled classes:** not created. The structural wrappers (`section-header_title-wrap`, `reinsurers_fact-content`) ended up as Divs with no class. To keep them, create them first with `data_style_tool > create_style`, even with no properties.
- **Tag styles:** the test didn't load styles for `h1`–`h6` or `p`, so the heading classes included `margin-top: 0` to override Webflow's default margin. In the real build, tag styles go first.

**Pending:**
- [ ] **Tabs:** confirm the Designer allows the "What we offer" text inside the Tabs Menu and the `h1` between the menu and the content. If not, move the label out of the menu.
- [ ] **Webflow default styles** to override:
  - `.w-input` and `.w-select` are 38px tall with a bottom margin: set height auto and margin 0 (already in `form_input`).
  - `label` is bold by default.
  - `.w-form` has a margin.
  - `.w-form-done` and `.w-form-fail` have their own background and padding.
- [ ] **Team bio modal:** confirm the Custom Element accepts the `dialog` tag. If it doesn't, use a Div with `role="dialog"` and `aria-modal="true"`, and have `custom.js` toggle it and handle focus.
- [ ] **Success message:** in Webflow the form hides and the message appears. `form_success-content` has a 428px min height so the box doesn't change size on desktop.

## Before launch

- Remove the `concept-banner`.
- Remove the `noindex, nofollow` robots meta tag from the head code.
- Use an absolute URL for `og:image`.
- Replace the bracketed placeholders in the Reinsurers facts note: the AM Best rating `[date]` and `[Domicile and licensing disclosures pending Legal and Compliance review.]`.
- Give real URLs to the links that still point to `#`: "View all insights" (Industry insights), the footer links Claims, Complaints and Policyholder notices, and the legal links Privacy Notice, Terms of Use, Accessibility and Fraud warning.
- Later: move Press, Insights and Team to the CMS without changing the current classes. Press fields: title, date, link (Ledgebrook press release or the outside article), cover image (the press cover from ledgebrook.com/press, files in `assets/img/press/`); show the latest three. Team fields: name, slug, role, photo, bio (Rich Text), LinkedIn URL; show the modal and the "Read bio" button only when the bio is set.
