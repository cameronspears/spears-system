# What changed in the demos

[Download the blind test](https://github.com/cameronspears/spears-system/releases/download/v1.0.0/compare.html) and open it in your browser before reading the results.

The original notification preview counted the delivery schedule as an extra event. With every box clear, it still promised updates for one event. The revision counts only the checked boxes named `event`.

## What the browser measured

The test includes both demos as they appeared on December 24, 2026. The original is the working copy from the start of the review. Both versions use the same font.

| Check | Original | Revision |
| --- | ---: | ---: |
| Wrong event counts across all 192 combinations | 192 | 0 |
| Spellings that produce `checkout-api` on the first try | 1 of 6 | 6 of 6 |
| Scroll needed to see the full settings link at 375 × 812px | 262px | 0px |
| Gap between the first checkbox and its label at 1440px | 728px | 8px |
| Movement of the preview button when leaving an invalid name at 375px | 88px | 0px |
| Movement of an open stack trace after resolving an issue at 375px | 64px | 0px |
| Movement of the first swatch after copying a color at 375px | 40px | 0px |

Chrome 159 ran the same checks at the default text size. The checkbox gap fell to 1/91 of its original width. The blind test shows which version was faster for you.

We checked both themes at 320, 375, and 1440px, plus double the default text size at 320px. Chrome passed mouse and keyboard checks. WebKit passed simulated taps at both phone widths and keyboard checks with controls focused directly. Its test browser sent mouse clicks outside the window and skipped buttons on Tab. We couldn’t verify WebKit mouse clicks or the full tab order. We haven’t timed anyone using the demos yet.

## Why these changes

Fixing only the count would have left the choices far from their labels. A separate review page would have added another step. We kept the preview on the form.

- **Put settings near the issue.** Following [Apple’s design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), the issue now links directly to notification settings. The full link fits on the first screen at all three sizes.
- **Keep related choices together.** The [W3C form guide](https://www.w3.org/WAI/tutorials/forms/grouping/) pairs each group with a short legend. [GOV.UK](https://design-system.service.gov.uk/components/select/) recommends showing short lists as radio buttons. All three schedules now appear beside their labels. Changing the schedule takes one click.
- **Accept the name someone already has.** [GOV.UK’s question guide](https://www.gov.uk/service-manual/design/designing-good-questions) recommends accepting different formats when the meaning is clear. The address preview turns “Checkout API” into `checkout-api` and leaves the typed name alone.
- **Give the rule before the error.** [Seckler and colleagues](https://research.google/blog/simple-is-better-making-your-web-forms-easy-to-use-pays-off/) tested a set of form improvements with 65 people. More people succeeded on the first try. The demos put rules above fields and [wait until submit](https://design-system.service.gov.uk/patterns/validation/) to show errors. We removed the [Reset buttons](https://www.nngroup.com/articles/reset-and-cancel-buttons/) so a stray click can’t erase the form.
- **Keep feedback where the action happened.** [Apple](https://developer.apple.com/design/human-interface-guidelines/feedback/) recommends showing results near the item that changed. The status updates in place. The issue shows whether anyone retested checkout. When you copy a color, “Copied” appears beside its value.
- **Make the chart answer a question.** The [Office for National Statistics](https://service-manual.ons.gov.uk/data-visualisation/guidance/chart-text) recommends describing the main finding in words. The chart now shows how far the latest value sits below the target. A [table](https://www.w3.org/WAI/tutorials/images/complex/) gives the exact value for each day.
- **Keep values readable at larger text sizes.** At twice the default text size on a 320px screen, the contrast table ran past the right edge. The [U.S. Web Design System](https://designsystem.digital.gov/components/table/) puts column labels beside each value when a row needs to stack. The revised table fits at that width.

## How to read your score

The test randomly assigns the original and revision to A and B. Both tasks start on **Controls & charts**. Each version goes first on one task to [reduce the effect of practice](https://www.nngroup.com/articles/between-within-subjects/). Practice can still affect your time.

Timing starts once the demo loads and stops when you submit the right settings or project address. Each incorrect submission counts as one miss. You can edit as much as you like before submitting. The test checks your choices directly, so the original counting bug never counts against you. Skipping a round leaves the total incomplete. Results stay in the tab.

## How to repeat the checks

- For notifications, try every combination of the six checkboxes with each of the three schedules. Compare the number in the preview with the number of checked event boxes. Zero should give no updates.
- For scrolling, open **Controls & charts** at the top of the page, outside the timed test. Measure how far the bottom of the settings link falls below the window. At 320 × 568px, the original needed 506px of scrolling. At 1440 × 900px, it needed 170px. The revision needed none at either size.
- For addresses, try `checkout-api`, `Checkout API`, `Checkout-API`, `CHECKOUT API`, `checkout api` with two spaces at each end, and `checkout   api` with three spaces between words. Both versions rejected `abc` (too short), `-path` (starts with a hyphen), `Path 99` (contains digits), and a string of 41 letters (too long).
- For movement, record each item’s top edge before and after the action. Include the page’s scroll offset. The color test simulates a successful copy to leave the system clipboard untouched. For the label gap, measure from the edge of the checkbox to the nearest edge of the text. Keep the browser width and text size the same.
