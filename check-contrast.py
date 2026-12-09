#!/usr/bin/env python3
"""Verify Spears System colour pairs against both WCAG 2.2 and APCA (WCAG 3).

Usage:
  python3 check-contrast.py                  # audits all built-in Spears System Daylight + Twilight tokens
  python3 check-contrast.py '#141B1F' '#F1F3F2' ...   # audits custom fg/bg pairs
"""
import sys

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

THEMES = {
    'DAYLIGHT': {
        'surface': '#F1F3F2', 'surface-raised': '#FAFBF9', 'surface-sunken': '#E4E8E7',
        'border-strong': '#667274', 'ink': '#141B1F', 'ink-muted': '#4B575E',
        'accent': '#1B658A', 'on-accent': '#FAFBF9', 'accent-tint': '#DFEEF5',
        'accent-inverse': '#7AC4E6', 'link': '#165475',
        'success': '#1D6E5C', 'success-tint': '#DDF2EC',
        'warning': '#8F5A0E', 'warning-tint': '#FAF0D7',
        'danger': '#A33A5A', 'danger-tint': '#FBE7EE',
    },
    'TWILIGHT': {
        'surface': '#13171A', 'surface-raised': '#1B2126', 'surface-sunken': '#0D1012',
        'border-strong': '#74838E', 'ink': '#E6ECEF', 'ink-muted': '#ACB9C2',
        'accent': '#7AC4E6', 'on-accent': '#13171A', 'accent-tint': '#152C38',
        'accent-inverse': '#1B658A', 'link': '#89CCE9',
        'success': '#6CD4BF', 'success-tint': '#112C27',
        'warning': '#E5BD67', 'warning-tint': '#30250E',
        'danger': '#F5A6BC', 'danger-tint': '#361923',
    },
}

CHECKS = [
    ('ink', 'surface', 4.5, 75),
    ('ink', 'surface-raised', 4.5, 75),
    ('ink-muted', 'surface', 4.5, 60),
    ('ink-muted', 'surface-raised', 4.5, 60),
    ('on-accent', 'accent', 4.5, 60),
    ('accent-inverse', 'ink', 4.5, 60),
    ('link', 'surface', 4.5, 60),
    ('border-strong', 'surface-raised', 3.0, 30),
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

    failed = 0
    for mode, t in THEMES.items():
        print(f'=== {mode} ===')
        for fg, bg, req_w, req_a in CHECKS:
            w, a = wcag_ratio(t[fg], t[bg]), apca_lc(t[fg], t[bg])
            ok = w >= req_w and abs(a) >= req_a
            if not ok:
                failed += 1
            print(f'  {fg:14s} on {bg:14s}: WCAG {w:5.2f}:1 | APCA Lc {a:+6.1f} | {"PASS" if ok else "FAIL"}')
    total = len(THEMES) * len(CHECKS)
    print(f'\nResult: {total - failed}/{total} pairs passed WCAG 2.2 + APCA.')
    sys.exit(1 if failed else 0)

if __name__ == '__main__':
    main()
