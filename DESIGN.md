# Spears System

Start with the thing someone came to see. On an issue page, that's what broke and who it affected. Put the error code and stack trace one step away. Keep design credits, font checks, and instructions for building the page in the docs.

Follow the request first, then the project's own design system. Use these rules for everything else.

## Build a real screen

1. Put the most useful fact in one headline. Keep the next action close. Try them with real data and the longest likely labels.
2. Import [spears-tokens.css](./spears-tokens.css) once. Load [Spears Sans](https://github.com/cameronspears/spears-sans) in weights 400, 500, 600, and 700, plus Spears Sans Heading in Medium (500). Use the project's font files or the [embedded faces](./demo/spears-sans.css).
3. Add `.spears` to the app root for the shared typography, layout, and controls. Existing systems can use the variables directly. Keep colors, type, spacing, curves, depth, and motion in the stylesheet.
4. Start with type and space. Add a divider where the subject changes, an edge where someone needs to find a field, and a shadow where something floats. Remove each detail once. Keep it if losing it makes a task harder.
5. Check a second screen before adding an exception. Fix common problems in the shared rules.

[Linear's 2024 redesign](https://linear.app/changelog/2024-03-20-new-linear-ui) made tabs, headers, and filters quieter while making the current view and available actions easier to spot. Apply that test here. Keep the Spears Sans letterforms, Glacier blue, and the feel of pressing a button.

## Type and alignment

Use the named roles as CSS font shorthands, such as `font: var(--type-body)`. Sizes below assume a 16px browser default. Respect larger defaults and zoom.

| Role | Size / line height | Weight | Use |
| --- | --- | --- | --- |
| `--type-display` | 48 / 52 | 500 | Large headlines in Spears Sans Heading |
| `--type-title` | 32 / 40, then 28 / 36 at 40rem and below | 500 | Page titles in Spears Sans Heading |
| `--type-section` | 24 / 32 | 600 | A new subject |
| `--type-heading` | 21 / 28 | 600 | A group within a section |
| `--type-lead` | 18 / 28 | 400 | Impact or long reading |
| `--type-body` | 16 / 24 | 400 | Explanations, fields, and errors |
| `--type-label` | 14 / 20 | 500 | Controls, chart labels, and metadata |
| `--type-caption` | 12 / 16 | 400 | Short, optional notes only |

- Use Spears Sans across the product. Reserve Spears Display for poster titles and covers. For big headlines, start with Spears Sans Heading Medium. In Spears Sans Heading the corner radius drops from 24% of the stroke width to 6%. Keep the rounder text font for controls and paragraphs. Check the bars on `I`, the curl on `l`, and the foot on `1` together.
- Use `.s-headline` for a single fact in a large heading. Wrap it in `.s-hero` to size it to the available width. In the [ferry example](demo/index.html), the route and day sit together above “The last ferry leaves at 6:45 pm.” Space separates the details. Skip the box and divider.
- Set headings in sentence case. Use `--track-display`, `--track-title`, and `--track-heading` with their matching roles. At 80px, bring letters 2px closer together. At 32px, bring them 0.5px closer. Leave body spacing alone. Balance headings and keep paragraphs near 66 characters per line.
- Use `.s-number` for tabular figures. Align numbers by place value. Reserve `--font-mono` for code and identifiers.
- Use `.s-page` for a centered 60rem workspace, `.s-stack` for related items, `.s-row` for wrapping label and action pairs, and `.s-section` between subjects. Line up headings, facts, and controls along one edge.
- Space in multiples of 4px. Try 4 or 8px within a fact, 16px between related items, and 32 or 48px between sections. Let rows wrap and long addresses break. Keep body copy at 16px or larger.

### When to share a rule

Start with two screens. The portfolio navigation and the tabs in the [demo](./demo/index.html) both need to mark a selection without moving the other links. Use the adaptive upright with `.s-emphasis` and keep the underline. The extra weight fades above 600 and stops at 700. Use a checkmark or another visible cue when weight alone would carry the meaning.

Keep a rule local when the second screen needs different behavior. For example, use `.s-id` for order IDs read over the phone. Use `.s-number` for prices. The zeros keep their usual shape in prices.

For essays, use `.s-reading` on the article body. Its paragraphs use the lead size and stop at 65ch. Let a diagram or photograph fill the available width and keep the explanation beside it.

## Color and depth

Use `data-palette="mono"` on `html` for the portfolio. Use the default Glacier palette in tools. Both keep the same focus, press, and keyboard behavior. Show status words in both palettes.

Set `data-theme="light"` or `data-theme="dark"` on `html`. Omit it to follow the device. Daylight uses deep slate ink on chalk. Twilight uses soft white on basalt. Use solid backgrounds. Keep the canvas clear of gradients, decorative stripes, and stock art.

| Job | Tokens |
| --- | --- |
| Page, input or floating panel, code | `--surface`, `--surface-raised`, `--surface-sunken` |
| Headline and body, secondary labels | `--ink`, `--ink-muted` |
| Group divider, required control edge | `--border`, `--border-strong` |
| Main action, its label, keyboard ring | `--accent`, `--on-accent`, `--focus` |
| Underlined text link | `--link` |
| Success, warning, failure | `--success` (Pine), `--warning` (Larch), `--danger` (Alpenglow) |

Save Glacier blue for one main action, such as “Preview updates.” Keep times and prices in ink. Underline selected tabs. Draw the measured series in ink and dash the target. Keep the Paul Tol palette for distinct meanings. Pair every status with words and a distinct shape. Use a tint only when the message needs a separate background.

- **Spears Fillet.** Keep 4px for small controls, 8px for buttons and fields, and 14px for larger panels. Use `corner-shape: squircle` where supported. Subtract the inset from the outer radius for nested corners, down to 2px. Reserve full rounding for circles and switches.
- **Depth.** Use a single `.s-panel` inside `.s-page` when a task needs a boundary. Leave ordinary sections flat (`--shadow-1`). Use `--shadow-2` for a popover and `--shadow-3` for a dialog. Layers run from base through sticky, popover, overlay, and toast in steps of 100.
- **Press.** A primary `.s-button` sits flat and moves down 2px under a finger or the Space key. Keep the text at full size. A `.secondary` button gets a single edge. A quiet action needs a clear verb and a visible focus ring.
- **Icons.** Use one family with rounded ends and joins. On a 24-unit grid, aim for a 2px stroke at 24px and 1.5px at 16px. Align an icon with the first line of a long message. Keep the full hit area.

## Interaction

- Put the impact first and the state beside or below it. Change the word, icon, and action together from one value. Use a persistent [status region](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA22.html) next to the action. Update the state in place so the headline and open details stay put. Keep focus on the button. Use native `details` for traces. Wrap paths and keep the original text available to copy.
- Leave controls available so people can find out what needs fixing. Keep the primary action last in a group. Offer Undo for reversible changes and restore the previous state if saving fails. Confirm irreversible changes in a dialog. Return focus when it closes.
- Keep fast operations immediate. After 400ms, show progress in the space the result will occupy. Use an alert for an urgent new failure and a polite status for routine feedback.
- Use 100ms for a press, 240ms to enter, and 180ms to exit. Switch tabs and data immediately. With reduced motion, remove movement and keep the inset edge. If using [glide-scroll](https://github.com/cameronspears/glide-scroll) for desktop wheels, set `catchUpMs` to 120 and leave reduced motion, keyboard, and touch scrolling native.

## Forms

- Use `.s-form` for a single column up to 34rem wide. Group each label, hint, `.s-field`, and `.s-error` in `.s-group`. Put the label and any format rules above the field. Accept harmless differences in spacing or case when the meaning is clear. Show the result before saving.
- Group related choices in a [fieldset with a short legend](https://www.w3.org/WAI/tutorials/forms/grouping/). Wrap each checkbox or radio and its text in `label.s-row`. Use checkboxes for multiple choices and radios for one. Use `.s-options` for a short row of radios that can wrap. For a list with switches on the right, wrap each checkbox and its text in `label.s-toggle`. Keep a short label next to a frequency menu.
- Wait for submit before showing an error. Keep all answers. Focus the first field that needs a fix, set `aria-invalid`, and add the error ID to `aria-describedby`. Clear the error and its ID as soon as the answer works.
- Check the preview with none, one, and all of the options selected. In the [notification form](./demo/settings.html), list the names of the checked events. Changing delivery from daily to weekly keeps the same list.

## Charts

Put the latest value, unit, date, and distance from the target together. Label lines directly. Use a solid line for a series and dashes for a target. Include an accessible summary. When exact values matter, build the plot and a table from the same data. Drop duplicate legends and gridlines.

Scale only the marks inside `.s-plot`. Use its HTML `.s-label` elements for values. Set `--level` to the value's percentage above the baseline. Leave space above and below the plot. If two labels collide, move one to the other end of the line or show fewer dates. Never shrink the labels with the graphic.

If a table needs more room, wrap it in `.s-table`. Give each row a heading and each `td` a `data-label` matching its column heading. Below 20rem, the values stack under the row heading with their labels.

## Check the result

- Run `python3 check-contrast.py`. Check actual screens too. Aim for WCAG 2.2 AA (4.5:1 for text, 3:1 for large text, necessary edges, chart marks, and focus). Spears also requires absolute APCA Lc of 75 for body text and 60 for labels.
- Check Daylight and Twilight at 1440, 375, and 320px. Test long errors, zoom, and a dense screen. Look for clipped focus rings, overlaps, tiny charts, and sideways scrolling.
- Use Tab, Shift+Tab, arrows, Enter, and Space. Check a visible 2px ring, logical order, and at least 24px targets, 44px on touch. Try both directions of a state change with reduced motion and without color. Measure the headline position each time.
- Check the console and run the [writing checks](./WRITING.md). Hide the product name. Can you still recognize Spears Sans, the corners, Glacier blue, and the way the main button moves when pressed?
