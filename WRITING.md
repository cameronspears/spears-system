# Spears System writing guide

Start with what your reader needs to know. If checkout timed out, say how long it took and how many people it affected. Leave the name of the design pattern in your notes.

We follow **PostHog's public handbook** ([docs style guide](https://posthog.com/handbook/docs-and-wizard/docs-style-guide), [writing for developers](https://posthog.com/handbook/growth/marketing/writing-for-developers), [brand voice](https://posthog.com/handbook/company/brand), and [`STYLEGUIDE.md`](https://github.com/PostHog/posthog.com/blob/master/STYLEGUIDE.md)).

**Precedence:** what Cameron says in chat → a project's own style guide (if it already has one) → this file.

---

## 1. Core principles

1. **Give the answer first.** Name the action or outcome. Explain prerequisites before the first step that needs them.
2. **Be specific about what you know.** Say who changed what, when, and how you know. If you haven't checked whether service recovered, say so. Keep estimates and limits visible.
3. **Sound like someone who can help.** Use everyday words and contractions. “Your draft is right where you left it” works if you actually saved the draft. Skip jokes when someone is stuck, worried, or about to lose work.
4. **Cut the running commentary.** A control rarely needs to explain its own shape, location, or interaction. “Stack trace (3 frames)” works with a mouse, keyboard, or screen reader.
5. **Keep the facts that change a decision.** Cut repetition before cutting context. Give numbers their units and comparisons a date or baseline.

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
- **Plain words (grade 6–8).** Pick the simpler word every time (`use` over `utilize`, `start` over `commence`, `end` over `terminate`).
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

## 6. UI copy and errors

- **Invitation.** Include the fact someone needs to say yes. “There’s room for two more bikes” tells you whether you and a friend can ride together.
- **Failure.** Give the outcome first, then the impact. Add a next step when you know one. Keep the exact code and trace available for investigation.
- **Validation.** Put the rule above the field. When an answer fails, name the part to fix. If someone enters `-checkout`, say “Start and end with a letter.” Keep what they typed.
- **Previews.** Show the result of the choices. If someone enters “Checkout API,” show `https://example.com/checkout-api`. Keep the name they entered in the field.
- **Action.** Use a verb and its object. “Preview address” tells someone what the button does. “Mark as resolved” makes clear that the action changes a record.
- **Confirmation.** Confirm the change you made. Keep the original facts in view. If a check ran, report the result separately with its time and scope.
- **Empty state.** Say what belongs here and how to add the first item. If nothing needs attention, let that be enough.
- **Announcements.** Lead with the concrete outcome. Show the real product, measurements, and limits.

### One issue, three moments

| Moment | Copy |
| --- | --- |
| First report | Checkout timed out after 12.4 seconds. 48 people affected. |
| Marked resolved | You marked this issue as resolved. Checkout hasn’t been retested. |
| Marked unresolved | You marked this issue as unresolved. |

Say “Checkout hasn’t been retested” only when you know no retest ran. When all you know is the status, stop after the first sentence.

## 7. Check the writing

Run [check-writing.py](./check-writing.py) on every doc and copy file you edit.

```bash
python3 check-writing.py README.md
```

For anything more than a typo, give a fresh reviewer only the final text. Ask them to flag clichés, strained metaphors, warm-up lines, claims without evidence, and anything they had to read twice. Fix the valid catches and run the check again.
