"""Baut index.html aus template.html, der Karte des Dashboards und den Fotonachweisen."""
import json, pathlib
root = pathlib.Path(__file__).parent
land = json.loads((root/'../dashboard/data/land.json').read_text())
credits = json.loads((root/'../photos/credits.json').read_text())
paths = ''.join(f'<path d="{v}" fill="var(--land)"/>' for v in land.values() if isinstance(v, str))
used = ['sabah-sepilok', 'sabah-labuk', 'sabah-kinabatangan', 'sabah-kundasang', 'sabah-kk-resort', 'beach-perhentian', 'penang-georgetown', 'ch-boh', 'kl-klcc', 'penang-mkt-chulia']
names = '; '.join(f'{credits[k][1]} ({credits[k][2]})' for k in used) + '.'
html = (root/'template.html').read_text()
html = html.replace('__LAND__', json.dumps({k: land[k] for k in ('W', 'H', 'B')}))
html = html.replace('__PATHS__', paths).replace('__CREDITS__', names)
(root/'index.html').write_text(html)
print(len(html))
