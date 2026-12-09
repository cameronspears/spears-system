# Spears System writing guide (`WRITING.md`)

Every README, doc, landing page, and UI label follows **PostHog's public handbook** ([docs style guide](https://posthog.com/handbook/docs-and-wizard/docs-style-guide), [writing for developers](https://posthog.com/handbook/growth/marketing/writing-for-developers), [brand voice](https://posthog.com/handbook/company/brand), and [`STYLEGUIDE.md`](https://github.com/PostHog/posthog.com/blob/master/STYLEGUIDE.md)).

**Precedence:** what Cameron says in chat → a project's own style guide (if it already has one) → this file.

---

## 1. Core principles

1. **Assume almost nothing.** Features that feel obvious to you are new to the reader. Call out prerequisites and link to context on first mention.
2. **Assume readers are busy.** Get straight to the point in the first sentence. Cut warm-up intros, throat-clearing, and "Introducing..." fluff.
3. **Write like a smart friend.** Direct, honest, human, and occasionally slightly weird. Never talk down, and never sound like a stiff sales deck. Clear always beats clever.
4. **Honest over polished.** State limitations and tradeoffs upfront. People trust blunt honesty over slick marketing claims.
5. **Avoid hedging.** Ban "it depends" and "it's complicated." Take a stance, give a concrete example, or research until you can.
6. **Don't be boring.** People scan before they read. Use short paragraphs (2–4 sentences), clear headings, tables, and real examples.

---

## 2. Voice, grammar, and mechanics

- **Address the reader as "you."** Never write "the user," "users can," or "developers can."
  - Do: `You can export logs as CSV.`
  - Don't: `Users can export logs as CSV.`
- **Use imperative commands for steps.** Drop "you can" when telling someone what to do.
  - Do: `Run python3 check-writing.py README.md.`
  - Don't: `You can run python3 check-writing.py README.md.`
- **Use active voice and present tense.** Say who does what, right now.
  - Do: `The script checks contrast in both themes.`
  - Don't: `Contrast is checked in both themes by the script.`
- **Use contractions.** Write `don't`, `it's`, and `you'll`. Starting a sentence with `And` or `But` is fine.
- **Plain words (grade 6–8).** Pick the simpler word every time (`use` over `utilize`, `start` over `commence`, `notifications` over `webhook config`).
- **American English.** Always use American spelling, grammar, and date formats (`color`, `center`, `behavior`, `optimize`, `January 1`).
- **Sentence case for titles and headings.** Capitalize only the first word and proper nouns (`Documentation style guide`, never `Documentation Style Guide`).
- **Capitalize specific product names only.** Proper noun products get capitals (`Spears Sans`, `PostHog Session Replay`); general categories stay lowercase (`design systems`, `session replay tools`, `feature flags`).
- **Oxford comma.** Always use it (`tokens, docs, and linters`).
- **Inclusive terms.** Use `allowlist` and `denylist` instead of `whitelist` and `blacklist`.
- **Numerals with units.** Write `3 invites pending`, `24 pairs`, `1.2 KB`, `5 seconds`.
- **No emoji.** Never put emoji in READMEs, docs, headings, or UI copy.
- **Link on first mention.** Link the first mention of a tool, file, or concept on a page to its source or doc.

---

## 3. Banned words and phrases

Delete or rewrite these on sight:

- **Corporate buzzwords:** `synergy`, `leverage`, `utilize`, `streamline`, `robust`, `seamless`, `holistic`, `best-in-class`, `cutting-edge`, `game-changing`, `revolutionary`, `supercharge`, `world-class`, `next-generation`, `turnkey`, `mission-critical`, `paradigm`, `ecosystem` (unless literal).
- **Empty filler verbs:** `helps you to`, `enables you to`, `empowers teams to`, `allows you to unlock`. State the action directly (`Export CSVs`, not `Enables you to unlock CSV exporting`).
- **Hedges and softeners:** `it depends`, `it's complicated`, `basically`, `simply`, `in order to` (use `to`).
- **Warm-up fluff:** `Introducing...`, `Welcome to...`, `In this guide, we will...`, `As we all know...`.
- **Apologies and blame in errors:** `Oops`, `Sorry`, `Whoops`, `Something went wrong`, `Invalid input` (without saying what to fix).

---

## 4. README structure

Keep READMEs short and useful. A README explains what the project does, how to use it, and stops where the code takes over. If a README grows huge, split deep reference into `docs/` or simplify the interface.

1. **Title + one-sentence pitch.** Say what it is and why it exists. No badges wall, no slogan fluff.
2. **Quick start (install + first working example).** Copy-pasteable commands that work on the first try.
3. **What's inside / how it works.** Short bullet list or table with links to key files.
4. **Configuration or options** (only if needed). Table of flags, defaults, and what they do.
5. **Development / verification.** Exact commands to run tests or checks.
6. **License.** One line.

For internal directory READMEs, describe the general flow and stop where the code is self-explanatory.

---

## 5. Docs structure

Organize product and technical docs in layers so readers jump straight to what they need:

1. **Overview:** What it does, when to use it, and when not to use it.
2. **Get started:** Prerequisites + smallest working path end to end.
3. **Core concepts / usage:** Concrete examples, real inputs and outputs, no lorem ipsum.
4. **Reference:** Tables of options, endpoints, or tokens.
5. **Troubleshooting:** Symptom → cause → exact fix.

---

## 6. UI copy, errors, and marketing copy

- **Buttons:** Verb + noun (`Save draft`, `Delete project`), never `OK` or `Submit`.
- **Errors:** State what failed and how to fix it in plain words (`Password needs at least 12 characters.`). Never apologize or blame the reader.
- **Empty states:** Say what belongs here and how to add the first item.
- **Landing pages and announcements:** Lead with the concrete outcome or problem solved, not a feature list. Show the real product, real numbers, and honest tradeoffs.

---

## 7. Check before calling it done (two-layer verification)

Never rely on one check. PostHog pairs an automated linter with a fresh reviewer so mechanical mistakes and unnatural phrasing both get caught:

1. **Layer 1 — Mechanical linter (`check-writing.py`):** Run it on every README, doc, or markdown file you write or edit and fix every issue:

```bash
python3 /Users/cam/Projects/open-source/spears-system/check-writing.py README.md
```

2. **Layer 2 — Fresh cold-read voice check:** For any customer-facing copy, README, or doc edit bigger than a typo, spawn a fresh subagent that sees **only** the final copy (never your reasoning or earlier drafts) and ask it to flag:
   - Clichés, cute metaphors, or phrasing written just to dodge a banned word ("Your bank sets the pace").
   - Warm-up sentences or throat-clearing that should be cut so the real answer comes first.
   - Anything that sounds like AI filler, corporate copy, or a stiff manual instead of a smart friend talking plainly.
   - Any sentence a reader would have to re-read to understand.

Fix every valid catch before shipping.
