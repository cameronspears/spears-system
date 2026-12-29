---
name: design
description: Apply Spears System to screens, charts, decks, docs, and UI copy. Use Spears Sans, Glacier blue, Spears Fillet corners, and controls that press down. Check both themes, keyboard use, and small screens.
---

# Spears System design and writing skill

Read the request and the project's own guides first. Follow [DESIGN.md](./DESIGN.md) for visual work and [WRITING.md](./WRITING.md) for copy. If this skill is a symlink, resolve it and read both files beside the original.

## Build the screen

1. Lead with the subject and the most useful fact. When something fails, name the failure and its impact. Keep design explanations in the docs.
2. Import [spears-tokens.css](./spears-tokens.css) or `@import "spears-system"`. Load adaptive Spears Sans at 390 to 700, plus Spears Sans Heading at 500. Use 390 for portfolio titles, 500 for app headings, `.s-id` for order IDs, and `.s-number` for prices. Add `.spears` to the app root, or map the shared variables to existing components.
3. Put the key fact in one sentence. Group details with space before adding borders. Use Spears Sans Heading Medium for large headlines and the rounder Sans for body text at 16px or larger. Save Spears Display for covers and posters. Keep prices and times in ink. Give the main action a flat Glacier button with a 2px press.
4. Put format rules above the field. Show short lists of choices with a label beside each control. Show errors when someone submits the form. Keep their answers and clear each error as they fix it. Make the preview name each choice. Check it with none, one, and all selected.
5. Try the longest status and error. Keep the headline and open trace in place. Leave keyboard focus on the action. Change the state word and shape together. Announce only what changed. A status edit tells you nothing about recovery.
6. Read the chart without looking at the line. Check the latest value, date, and comparison against the data. Try a second screen and fix shared problems in the stylesheet.

## Verify the result

- Check Daylight and Twilight at 1440, 375, and 320px. Check that I, l, and 1 stay distinct. Try Tab, Shift+Tab, arrows, Enter, and Space. Reverse the action. Check focus, layout, and feedback without color and with reduced motion. Read the console.
- Run `python3 check-contrast.py` from the system directory. Check the actual colors on screen too.
- Run `python3 check-writing.py <file>` on each changed doc and copy file. For substantial changes, give a fresh reviewer the final text alone. Fix unclear claims, filler, and forced jokes.
