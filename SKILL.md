---
name: design
description: Apply the Spears System (Spears Sans, Glacier × Paul Tol Daylight/Twilight palette, Spears Fillet squircles, PostHog handbook craft and writing style, Sentry hierarchy, Lucide/Feather optical icons, NN/g feedback & Undo toasts, asymmetric motion, and glide-scroll) to any visual UI, web page, app screen, component, deck, chart, README, doc, or copy.
---

# Spears System design and writing skill

Before building or editing anything visual (web pages, app screens, components, decks, or charts), follow [`DESIGN.md`](./DESIGN.md) and load tokens from [`spears-tokens.css`](./spears-tokens.css).

Before writing or editing any README, doc, landing page, or UI copy, follow [`WRITING.md`](./WRITING.md) (PostHog handbook style).

## Quick workflow

### Visual work
1. **Check for an existing project system first.** If the repo already has its own tokens or design system, extend it and apply Spears System to fill gaps and enforce accessibility.
2. **Import tokens first:** `@import "spears-system"` or inline `/Users/cam/Projects/open-source/spears-system/spears-tokens.css`. Never hardcode hex values in UI components.
3. **Load Spears Sans:** `/Users/cam/Projects/spears-sans/fonts/web/SpearsSans-{Regular,Medium,SemiBold,Bold}.woff2` (`css/spears-sans.css`).
4. **Wire `glide-scroll`** (`npm install glide-scroll`, `catchUpMs: 120`) at the root of web pages/apps for smooth desktop mouse-wheel scrolling.
5. **Verify before calling it done:**
   - Run `python3 /Users/cam/Projects/open-source/spears-system/check-contrast.py` if you add or adjust any color token.
   - Visually inspect in a real browser across **Daylight** and **Twilight** themes, `1440px` / `375px` / `320px` widths, keyboard Tab flow, reduced motion, and `0` console errors.

### Writing (READMEs, docs, and copy)
1. **Follow [`WRITING.md`](./WRITING.md)** (symlinked at `~/.claude/WRITING.md`): direct, honest, active voice, address the reader as "you," sentence case headings, American English, zero corporate buzzwords, zero hedging, zero emoji.
2. **Verify before calling it done (two layers):**
   - Run `python3 /Users/cam/Projects/open-source/spears-system/check-writing.py <file>` and fix every issue.
   - For any non-trivial README, doc, or customer-facing copy change, run a fresh cold-read subagent on the final copy alone to catch clichés, metaphors, warm-up fluff, and AI-sounding phrasing.

Read the full specification, hard rules, color roles, geometry, components, writing rules, and checklist in [`DESIGN.md`](./DESIGN.md) (symlinked at `~/.claude/DESIGN.md`) and [`WRITING.md`](./WRITING.md) (symlinked at `~/.claude/WRITING.md`).
