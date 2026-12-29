#!/usr/bin/env python3
"""Verify Spears System color pairs against WCAG 2.2 and Spears APCA targets.

Usage:
  python3 check-contrast.py                  # audits all built-in Spears System Daylight + Twilight tokens
  python3 check-contrast.py '#141B1F' '#F1F3F2' ...   # audits custom fg/bg pairs
"""
import re
import sys
from pathlib import Path

def hex_to_rgb(h):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return [int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4)]

def wcag_ratio(fg, bg):
    def lum(h):
        c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in hex_to_rgb(h)]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    hi, lo = sorted([lum(fg), lum(bg)], reverse=True)
    return (hi + 0.05) / (lo + 0.05)

def apca_lc(fg, bg):
    def y_apca(h):
        r, g, b = hex_to_rgb(h)
        y = 0.2126729 * (r ** 2.4) + 0.7151522 * (g ** 2.4) + 0.0721750 * (b ** 2.4)
        return y if y >= 0.022 else y + (0.022 - y) ** 1.414
    yt, yb = y_apca(fg), y_apca(bg)
    if abs(yb - yt) < 0.0005:
        return 0.0
    if yb > yt:
        s = (yb ** 0.56 - yt ** 0.57) * 1.14
        return 0.0 if s < 0.1 else (s - 0.027) * 100
    s = (yb ** 0.65 - yt ** 0.62) * 1.14
    return 0.0 if s > -0.1 else (s + 0.027) * 100

def palettes():
    css = Path(__file__).with_name('spears-tokens.css').read_text()
    def colors(selector):
        block = css.split(selector + ' {', 1)[1].split('}', 1)[0]
        return dict(re.findall(r'--([\w-]+):\s*(#[a-fA-F0-9]{6});', block))

    dark = colors(':root[data-theme="dark"]')
    if dark != colors(':root:not([data-theme="light"])'):
        sys.exit('Twilight colors differ between automatic and manual themes.')
    themes = {'DAYLIGHT': colors(':root'), 'TWILIGHT': dark}
    mono = css.split(':root[data-palette="mono"] {', 1)[1].split('}', 1)[0]
    pairs = re.findall(r'--([\w-]+): light-dark\((#[\da-fA-F]{6}), (#[\da-fA-F]{6})\)', mono)
    aliases = re.findall(r'--([\w-]+): var\(--([\w-]+)\)', mono)
    for mode, index in [('DAYLIGHT', 1), ('TWILIGHT', 2)]:
        values = {pair[0]: pair[index] for pair in pairs}
        for name, ref in aliases:
            values[name] = values[ref]
        themes['PORTFOLIO ' + mode] = values
    return themes


CHECKS = [
    ('ink', 'surface', 4.5, 75),
    ('ink', 'surface-raised', 4.5, 75),
    ('ink-muted', 'surface', 4.5, 60),
    ('ink-muted', 'surface-raised', 4.5, 60),
    ('on-accent', 'accent', 4.5, 60),
    ('accent-inverse', 'ink', 4.5, 60),
    ('link', 'surface', 4.5, 60),
    ('border-strong', 'surface-raised', 3.0, 30),
    ('border-strong', 'surface', 3.0, 30),
    ('focus', 'surface', 3.0, 30),
    ('focus', 'surface-raised', 3.0, 30),
    ('accent', 'surface', 4.5, 60),
    ('success', 'surface', 4.5, 60),
    ('success', 'surface-raised', 4.5, 60),
    ('danger', 'surface-raised', 4.5, 60),
    ('danger', 'surface', 4.5, 60),
    ('accent', 'accent-tint', 4.5, 60),
    ('success', 'success-tint', 4.5, 60),
    ('warning', 'warning-tint', 4.5, 60),
    ('danger', 'danger-tint', 4.5, 60),
]

def main():
    args = sys.argv[1:]
    if args:
        for fg, bg in zip(args[::2], args[1::2]):
            w, a = wcag_ratio(fg, bg), apca_lc(fg, bg)
            grade = 'AAA' if w >= 7 else 'AA' if w >= 4.5 else 'UI' if w >= 3 else 'FAIL'
            print(f'{fg} on {bg}: WCAG {w:.2f}:1 ({grade}) | APCA Lc {a:+.1f}')
        return

    themes = palettes()
    failed = 0
    for mode, t in themes.items():
        print(f'=== {mode} ===')
        for fg, bg, req_w, req_a in CHECKS:
            w, a = wcag_ratio(t[fg], t[bg]), apca_lc(t[fg], t[bg])
            ok = w >= req_w and abs(a) >= req_a
            if not ok:
                failed += 1
            print(f'  {fg:14s} on {bg:14s}: WCAG {w:5.2f}:1 | APCA Lc {a:+6.1f} | {"PASS" if ok else "FAIL"}')
    total = len(themes) * len(CHECKS)
    print(f'\nResult: {total - failed}/{total} pairs passed WCAG 2.2 + APCA.')
    sys.exit(1 if failed else 0)

if __name__ == '__main__':
    main()
