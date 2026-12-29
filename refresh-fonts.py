"""Refresh the self-contained web stylesheet from a local Spears Sans checkout."""
import base64
from pathlib import Path
import argparse

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('sans', type=Path)
source = parser.parse_args().sans
css = []
for file, family, weight in (('SpearsSans-Adaptive', 'Spears Sans', '390 700'),
                             ('SpearsSansHeading-Medium', 'Spears Sans Heading', '500')):
    data = (source / 'fonts/web' / f'{file}.woff2').read_bytes()
    if data[:4] != b'wOF2':
        raise ValueError(f'Expected a WOFF2 file for {family}')
    encoded = base64.b64encode(data).decode()
    css.append(f"""@font-face {{
  font-family: '{family}';
  src: url('data:font/woff2;base64,{encoded}') format('woff2');
  font-weight: {weight};
  font-style: normal;
  font-display: swap;
}}
""")
css.append("/*\n" + (source / 'OFL.txt').read_text() + "*/\n")
(root / 'demo/spears-sans.css').write_text(''.join(css))
