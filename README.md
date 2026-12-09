# spears-system

An opinionated, anti-SaaS design and writing system built around **[Spears Sans](https://github.com/cameronspears/spears-sans)**, **Glacier × Paul Tol** empirical color, **[PostHog's handbook](https://posthog.com/handbook)**, **[Sentry's product craft](https://sentry.design)**, and **[glide-scroll](https://github.com/cameronspears/glide-scroll)**.

## What's in this repo

- [`spears-tokens.css`](./spears-tokens.css) — Zero-dependency CSS variables for Daylight & Twilight themes (24/24 pairs pass both WCAG 2.2 and APCA), Spears Fillet curves (`4 / 8 / 14px` + `squircle`), 3-layer machined depth, asymmetric motion (`100ms / 240ms / 180ms`), and 5-tier Z-index tokens (`0..400`).
- [`DESIGN.md`](./DESIGN.md) — Complete agent-ready design specification for Claude Code, Antigravity, Cursor, and Codex.
- [`WRITING.md`](./WRITING.md) — PostHog-style writing guide for READMEs, docs, UI labels, and marketing copy.
- [`SKILL.md`](./SKILL.md) — Agent Skill wrapper pointing agents cleanly to `DESIGN.md`, `WRITING.md`, and `spears-tokens.css`.
- [`check-contrast.py`](./check-contrast.py) — Zero-dependency Python 3 verifier for WCAG 2.2 + APCA `Lc` contrast.
- [`check-writing.py`](./check-writing.py) — Zero-dependency Python 3 linter for PostHog writing rules (buzzwords, hedges, sentence case, American English, emoji).
- [`demo/index.html`](./demo/index.html) — Live interactive specimen with embedded Spears Sans (`400 / 500 / 600 / 700`).

## Usage

### In a web app
```css
@import "spears-system";
```
Toggle themes manually by setting `data-theme="light"` or `data-theme="dark"` on `<html>`.

### For AI coding agents
Symlink `DESIGN.md`, `WRITING.md`, and `SKILL.md` into your agent config so every agent reads one source of truth:
```bash
ln -sf "$(pwd)/DESIGN.md" ~/.claude/DESIGN.md
ln -sf "$(pwd)/WRITING.md" ~/.claude/WRITING.md
ln -sf "$(pwd)/SKILL.md" ~/.claude/skills/design/SKILL.md
```

### Verify contrast and writing
```bash
python3 check-contrast.py
python3 check-writing.py README.md DESIGN.md WRITING.md
```

## License

MIT
