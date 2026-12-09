---
name: design
description: Apply the Spears System (Spears Sans, Glacier × Paul Tol Daylight/Twilight palette, Spears Fillet squircles, PostHog handbook craft, Sentry hierarchy, Lucide/Feather optical icons, NN/g feedback & Undo toasts, asymmetric motion, and glide-scroll) to any visual UI, web page, app screen, component, deck, or chart.
---

# Spears System Design Skill

Before building or editing anything visual (web pages, app screens, components, decks, or charts), follow the canonical specification in [`DESIGN.md`](./DESIGN.md) and load tokens from [`spears-tokens.css`](./spears-tokens.css).

## Quick workflow
1. **Check for an existing project system first.** If the repo already has its own tokens or design system, extend it and apply Spears System to fill gaps and enforce accessibility.
2. **Import tokens first:** `@import "spears-system"` or inline `/Users/cam/Projects/open-source/spears-system/spears-tokens.css`. Never hardcode hex values in UI components.
3. **Load Spears Sans:** `/Users/cam/Projects/spears-sans/fonts/web/SpearsSans-{Regular,Medium,SemiBold,Bold}.woff2` (`css/spears-sans.css`).
4. **Wire `glide-scroll`** (`npm install glide-scroll`, `catchUpMs: 120`) at the root of web pages/apps for smooth desktop mouse-wheel scrolling.
5. **Verify before calling it done:**
   - Run `python3 /Users/cam/Projects/open-source/spears-system/check-contrast.py` if you add or adjust any colour token.
   - Visually inspect in a real browser across **Daylight** and **Twilight** themes, `1440px` / `375px` / `320px` widths, keyboard Tab flow, reduced motion, and `0` console errors.

Read the full specification, hard rules, colour roles, geometry, components, writing rules, and checklist in [`DESIGN.md`](./DESIGN.md) (symlinked at `~/.claude/DESIGN.md`).
