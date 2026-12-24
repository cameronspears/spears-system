---
name: design
description: Apply Spears System to screens, charts, decks, docs, and UI copy. Use Spears Sans, Glacier blue, Spears Fillet corners, and controls that press down. Check both themes, keyboard use, and small screens.
---

# Spears System design and writing skill

Read the request and the project's own guides first. Follow [DESIGN.md](./DESIGN.md) for visual work and [WRITING.md](./WRITING.md) for copy. If this skill is a symlink, resolve it and read both files beside the original.

## Build the screen

1. Lead with the subject and the most useful fact. When something fails, name the failure and its impact. Keep design explanations in the docs.
2. Import [spears-tokens.css](./spears-tokens.css) or `@import "spears-system"`. Load Spears Sans at 400, 500, 600, and 700. Add `.spears` to the app root, or map the shared variables to existing components.
3. Align headings, facts, and actions. Use space before adding borders. Keep body copy at 16px or larger. Save Glacier and the 2px press for the main action. Keep the corners that echo Spears Sans.
4. Put format rules above the field. Show short lists of choices with a label beside each control. Wait for submit to flag errors. Keep the answers and clear each error when the answer works. Check the preview with none, one, and all selected.
5. Try the longest status and error. Keep the headline and open trace in place. Leave keyboard focus on the action. Change the state word and shape together. Announce only what changed. A status edit tells you nothing about recovery.
6. Read the chart without looking at the line. Check the latest value, date, and comparison against the data. Try a second screen and fix shared problems in the stylesheet.

## Verify the result

- Check Daylight and Twilight at 1440, 375, and 320px. Try Tab, Shift+Tab, arrows, Enter, and Space. Reverse the action. Check focus, layout, and feedback without color and with reduced motion. Read the console.
- Run `python3 check-contrast.py` from the system directory. Check the actual colors on screen too.
- Run `python3 check-writing.py <file>` on each changed doc and copy file. For substantial changes, give a fresh reviewer the final text alone. Fix unclear claims, filler, and forced jokes.
