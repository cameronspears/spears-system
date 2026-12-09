# Spears System (`DESIGN.md`)

An opinionated, anti-SaaS design system built around **Spears Sans**, **Glacier × Paul Tol** empirical color, **PostHog's handbook** (posthog.com/handbook), **Sentry's product craft** (sentry.design), and strict **WCAG 2.2 + APCA** accessibility.

**Precedence:** what Cameron says in chat → a project's own design system (if it already has one) → this file.

**Bar:** don't stop at "looks fine". Ship something with a real point of view that passes every hard rule below in Daylight and Twilight and at `320px` phone width, and has one unmistakable detail only this project would have.

---

## 1. Point of view (tie-breakers)

1. **Taste over polish.** (PostHog) Polish is smooth gradients and trendy SaaS templates. Taste is having a real point of view, caring about details people feel before they name, and rejecting played-out tech tropes.
2. **Less, but better.** (Dieter Rams) If removing something changes nothing, remove it. One Glacier blue accent per screen, used to guide attention—never to decorate.
3. **The grid is the argument.** (Josef Müller-Brockmann) Everything sits on a `4px` base. Alignment tells people what belongs together.
4. **Tactile, machined controls.** (Don Norman + PostHog + Sentry) Buttons look pressable with crisp `1px` borders, a subtle top inner highlight (`--bevel-top`), and a physical `2px` bottom lip (`--shadow-press`)—never flat rectangles and never heavy cartoon outlines. Links are underlined. Fields have visible edges. Nothing important hides behind hover.
5. **Brand-to-product continuity.** (PostHog + Sentry S.C.R.A.P.S.) Never leave the app sterile while marketing gets the personality. Carry Spears Sans, tactile depth, and a human, slightly weird voice into tool screens, empty states, and dense views.

---

## 2. How to work (wireframe straight to code)

1. **Skip polished mockups.** Go straight from a rough sketch or wireframe into real code using `spears-tokens.css`. Treat every website and doc like a live product.
2. **Name the subject, audience, and page's one job** in one sentence. Pull at least one concrete detail from the subject's own world.
3. **Write or import tokens first.** Every color, font, space, radius, shadow, motion, and Z-index reads from CSS variables (`spears-tokens.css`). Zero raw hex values in UI components.
4. **Show one real screen early.** Real copy and real numbers—never lorem ipsum.
5. **Measure, then ship.** Run the checks in section 10. "Done" means checked in a browser, not just built.

---

## 3. Hard rules (pass or fail)

| Rule | Pass | Source |
|---|---|---|
| Body text contrast | `4.5:1` WCAG 2.2 **and** APCA `\|Lc\| ≥ 75` (muted/tags `\|Lc\| ≥ 60`) in both themes | WCAG 2.2 + APCA |
| Large text (`24px+`, or `19px+` bold) | `3:1` or more | WCAG 2.2, 1.4.3 |
| Control edges, icons, focus rings, chart marks | `3:1` against adjacent color | WCAG 2.2, 1.4.11 |
| Smallest text | `12px`. Running text `16px` or more | Rello et al., CHI 2016 |
| Line length | `45` to `75` characters, aim for `66` | Bringhurst |
| Body line height | `1.4` to `1.6` (`24px` on `16px`) | WCAG 2.2, 1.4.12 |
| Hit area | `24px` min anywhere; `44px+` on touch screens | WCAG 2.2, 2.5.8 |
| Focus | Every interactive element shows a visible `2px` ring on Tab | WCAG 2.2, 2.4.7 |
| Color alone | Never the only signal. Status gets a word and an icon shape | WCAG 2.2, 1.4.1 |
| Colorblind safety | Status & chart hues use Paul Tol Muted / Okabe-Ito pairs (Pine teal, never grass green) | Paul Tol (SRON); Okabe & Ito |
| Keyboard | Everything works without a mouse, in sensible order | WCAG 2.2, 2.1.1 |
| Motion | Respects `prefers-reduced-motion`; UI motion stays under `400ms` | WCAG 2.2, 2.3.3 |
| Phones | Works at `320px` wide with zero sideways scrolling | WCAG 2.2, 1.4.10 |
| Both themes | Daylight and Twilight each designed and measured, not inverted | |
| Solid surfaces | Solid backgrounds by default; zero SaaS gradient backgrounds | PostHog Brand |
| Original art | Zero AI-generated stock illustrations or generic vector clichés | PostHog Brand |

---

## 4. Color (Glacier × Paul Tol — empirical nature)

Built in OKLCH from **Paul Tol's Muted Scheme** (distinguishable across protanopia, deuteranopia, and tritanopia) and tuned with **APCA** to prevent glare in Daylight and halation blur in Twilight. Name colors by job, never by hue.

- **Daylight:** Low-glare chalk mist (`#F1F3F2` canvas, `#FAFBF9` cards, `#E4E8E7` sunken wells), deep slate ink (`#141B1F`), muted slate (`#4B575E`), **Glacier blue** accent (`#1B658A`), distinct inline link (`#165475`).
- **Twilight (anti-halation dark):** Lifted basalt slate (`#13171A` canvas, `#1B2126` cards, `#0D1012` sunken wells), soft off-white ink (`#E6ECEF`, APCA `Lc −93.9`), muted mist (`#ACB9C2`, APCA `Lc −62.5`), **Glacier cyan** accent (`#7AC4E6` with dark `#13171A` text), inline link (`#89CCE9`).
- **Four-hue Trail Spectrum (charts, categories & status):** Glacier blue (`--accent`), **Pine teal** (`--success`: `#1D6E5C` / `#6CD4BF`), **Larch amber** (`--warning`: `#8F5A0E` / `#E5BD67`), **Alpenglow rose** (`--danger`: `#A33A5A` / `#F5A6BC`), each with a `-tint` ground.
- **One accent per view:** If two things compete for Glacier blue, demote one. Never use accent for errors.

---

## 5. Type (Spears Sans)

- **Primary family:** **Spears Sans** (`"Spears Sans", "Atkinson Hyperlegible Next", system-ui, sans-serif`). Sharp Swiss geometry, hyperlegible look-alikes (`I l 1`, `O 0`, `6 9`, `Q J`, `q`), circular dots, and `17%` G1 outer fillets.
- **Font files:** `/Users/cam/Projects/spears-sans/` (`css/spears-sans.css` and `fonts/web/SpearsSans-{Regular,Medium,SemiBold,Bold}.woff2`, ~14 KB per weight). Always load or embed via `@font-face`.
- **Mono family:** `"Atkinson Hyperlegible Mono", ui-monospace, monospace` for code and tokens. Use `font-variant-numeric: tabular-nums` on Spears Sans for aligned dashboard and price numbers.
- **Classic typographer's scale (4px-snapped):** `12/16`, `14/20`, `16/24`, `18/28`, `21/28`, `24/32`, `36/44`, `48/52`, `72/76`.
- **Tracking:** headings tighten as they grow (`−0.01em` at `24px` down to `−0.03em` at `72px`). Uppercase eyebrows loosen to `+0.08em` via CSS only. Sentence case everywhere.
- Headings get `text-wrap: balance`; paragraphs get `text-wrap: pretty`.

---

## 6. Space, shape, depth, motion & scrolling

- **Spacing (`4px` base):** `4, 8, 12, 16, 24, 32, 48, 64, 96`. Use flex or grid with `gap`, not margins on children.
- **Curves (Spears Fillet — Bar & Neta 2006 + Spears Sans `17%` fillet):** `--radius-sm: 4px` (tags, checkboxes), `--radius-md: 8px` (buttons, inputs), `--radius-lg: 14px` (cards, dialogs), `--radius-full: 9999px` (switches, avatars only). Pair with `corner-shape: squircle` (progressive enhancement; keep true circles `corner-shape: round`).
- **Concentric nesting:** `R_inner = max(2px, R_outer − inset)` so corner gaps never bloat by `√2`.
- **Optical icon-button padding:** Shave `4px` off the icon side of icon+text buttons (`12px` icon side / `16px` text side); keep text-only buttons symmetric. Align asymmetric icons by visual centroid.
- **Layered tactile depth:** Quiet `1px` `--border` hairlines + `--bevel-top` inner highlight + graduated 3-layer ambient shadows (`--shadow-1..3`) on cards. Interactive buttons pair `--bevel-top` with a `2px` bottom lip (`--shadow-press`) that depresses on click (`translateY(1px) scale(0.985)`).
- **Control heights:** `32px` dense desktop, `40px` default, `48px` touch and primary CTAs.
- **Layout widths & Z-index stack:** Reading `680px` (~66ch), workspace `960–1120px`, dense dashboards `100%`. Fixed 5-tier stack: `--z-base: 0`, `--z-sticky: 100`, `--z-popover: 200`, `--z-overlay: 300`, `--z-toast: 400`.
- **Asymmetric motion (Emil Kowalski + Apple HIG):** Exits run ~25% faster than enters (`--dur-micro: 100ms`, `--dur-enter: 240ms` with `--ease-out: cubic-bezier(0.23,1,0.32,1)`, `--dur-exit: 180ms` with `--ease-in: cubic-bezier(0.4,0,1,1)`). Never animate instant data/tab switches.
- **Scrolling (`glide-scroll`):** Use `glide-scroll` (`npm install glide-scroll`, `catchUpMs: 120`) for smooth desktop mouse-wheel scrolling. Zero dependencies, `1.2 KB` gzipped, respects reduced motion, auto-disables on slow devices.

---

## 7. Components, iconography, overlays & charts

- **Buttons:** Verb labels ("Save draft", "Delete project"), never "OK" or "Submit". Main action last, quiet Cancel before it. Never disable a button to hide why—leave it enabled and explain on press.
- **Text fields:** Visible label above (placeholder is not a label). Validate on blur or submit, never per keystroke. Errors show icon + `2px` danger border + plain fix.
- **Checkbox vs switch:** Checkbox applies on form submit; switch applies immediately.
- **Status tags:** 1–3 words + distinct icon shape per tone (dot, circle-check, triangle, octagon). Never interactive.
- **Alerts:** Lead with outcome, then fix, with a date or number. Warning and danger use `role="alert"`. At most two stacked.
- **Dense views & progressive disclosure (Sentry pattern):** Four clear zones: (1) headline signal, (2) action bar, (3) compact metadata strip on `--surface-sunken`, (4) collapsible `<details>` drawers for raw logs/traces.
- **Iconography (Lucide / Feather + Phosphor rules):** One monoline family (`24×24` grid, round caps/joins). Scale stroke optically by `1/12` (`16px` → `1.5px`, `20px` → `1.75px`, `24px` → `2px`). Shift weight/fill on active states instead of muddy opacity.
- **Feedback, loading & Undo (NN/g thresholds):** `<100ms` no loader; `100–400ms` skip loader to avoid flash; `>400ms` layout-matched **skeleton screens** (zero CLS). Spinners only for blocking actions. **Optimistic UI** with rollback on reversible toggles. Routine deletes/archives execute immediately with a 5-second **Undo Toast** (`--ink` background, `--accent-inverse` action text).
- **Overlays & `⌘K`:** Popovers for non-blocking contextual edits, Side Drawers (`240ms` in / `180ms` out) to inspect beside a list, Modals strictly for irreversible high-blast-radius actions, and `⌘K` Command Palette for keyboard-first navigation.
- **Charts (PostHog rules):** One chart, one point. Strip redundant gridlines, ticks, borders, and boxed legends. Label lines/bars directly. Summary number above detail in tabular figures.

---

## 8. Writing (PostHog handbook rules)

Full spec for READMEs, docs, UI labels, and marketing copy lives in [`WRITING.md`](./WRITING.md). Every piece of writing follows PostHog's public handbook:

- **Assume almost nothing, assume readers are busy.** Get straight to the point in the first sentence. Cut warm-up intros and "Introducing..." fluff.
- **Write like a smart friend.** Direct, honest, human, occasionally slightly weird. State limitations upfront—clear always beats clever.
- **Ban hedging and buzzwords.** No "it depends," "it's complicated," "leverage," "seamless," "robust," "streamline," or "enables you to."
- **Active voice, present tense, imperative commands.** Address the reader as **"you,"** never "the user." Use contractions.
- **Mechanics:** Grade 6–8 plain words, American English, sentence case for headings, Oxford comma, capitalize specific product names only, `allowlist`/`denylist`, numerals with units, zero emoji.
- **READMEs and docs:** Pitch in one sentence → quick start → what's inside → verification → license. Stop where the code takes over.
- **Errors:** State what failed and how to fix it—no apologies, no "Oops," no blame.
- **Verify (two layers):** Run `python3 check-writing.py <file>` for mechanical rules, then run a fresh cold-read subagent on the final copy to catch clichés, metaphors, and AI filler before calling it done.

---

## 9. Avoid the generated look

Never use unless explicitly asked: generic SaaS gradient heroes or glassmorphism blur cards; near-black with acid-green neon; emoji icons; everything centered; big soft drop shadows on every block; cards with colored left-border stripes; numbered `01 / 02 / 03` markers on non-sequential content; filler KPI tiles; `100vh` hero walls pushing content below the fold.

---

## 10. Check before calling it done

1. **Contrast:** Run `python3 check-contrast.py` (verifies WCAG 2.2 + APCA `Lc` in both themes).
2. **Writing:** Run `python3 check-writing.py <file>` on every README, doc, or markdown file you wrote or edited.
2. **Widths:** Check `1440px`, `375px`, and `320px`—no sideways scroll, clipping, or overlap.
3. **Themes:** Both Daylight and Twilight verified.
4. **Keyboard:** Tab through every control; `2px` focus ring shows and order makes sense.
5. **Reduced motion:** Turn it on; nothing important breaks.
6. **Console:** Zero errors.
7. **Squint test:** Most important thing reads first; Glacier blue accent appears once.
8. **Thumb test:** Cover the name/logo; it still feels unmistakably like this project.

---

## 11. Tokens

Import `spears-tokens.css` (`@import "spears-system"`) from this repo. Never duplicate raw hex values in components.
