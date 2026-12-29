# Spears System

Spears System gives web apps a shared type scale, colors, controls, and writing rules.

## Try it

[Download the project](https://github.com/cameronspears/spears-system/archive/refs/heads/main.zip), unzip it, and open `demo/index.html` in your browser. Edit the ferry headline. Switch between Medium and Regular to see how the ends of the letters change. Choose **Controls & charts**. Open the stack trace and change the issue status. Narrow the window to the width of a phone and try **Notification settings**. Both pages work offline.

To compare versions, [download the blind test](https://github.com/cameronspears/spears-system/releases/download/v1.0.0/compare.html) or open `research/compare.html` from the ZIP. Try both versions before reading the [measurements and sources](./research/README.md).

## Use it in a project

Copy [spears-tokens.css](./spears-tokens.css) and the [Spears Sans faces](./demo/spears-sans.css) beside your page.

```html
<link rel="stylesheet" href="spears-tokens.css">
<link rel="stylesheet" href="spears-sans.css">
<main class="spears">
  <section class="s-page s-section s-stack">
    <h1 class="s-headline">The last ferry leaves at 6:45 pm.</h1>
    <p>There’s room for two more bikes.</p>
  </section>
</main>
```

The font stylesheet includes four weights of Spears Sans and one sharper Medium for headlines. Add `.s-hero` to the section to scale the headline with its width. Older font stylesheets fall back to the rounder Spears Sans Medium.

If you already have the package, import the tokens with `@import "spears-system"`. Load the fonts with `@import "spears-system/fonts.css"`. Use the variables directly or add `.spears` for the shared styles.

The theme follows your device. Set `data-theme="light"` or `data-theme="dark"` on `html` to choose Daylight or Twilight.

## Guides and checks

- [Design](./DESIGN.md) covers layout, controls, charts, and accessibility.
- [Writing](./WRITING.md) covers UI copy, docs, and READMEs.
- [The design skill](./SKILL.md) gives coding agents the same rules. Point your agent to this file in the checkout so it can find the guides and stylesheet.

Run the [contrast checks](./check-contrast.py) and [writing checks](./check-writing.py) from the project directory with Python 3.

```bash
python3 check-contrast.py
python3 check-writing.py README.md DESIGN.md WRITING.md SKILL.md demo/index.html demo/settings.html demo/preview.js research/README.md research/compare.html
```

## License

[MIT](./LICENSE)
