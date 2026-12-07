"""Baut dist/index.html aus src/template.html und den Daten in data/."""
import json, pathlib
root = pathlib.Path(__file__).parent
data = {k: json.loads((root/'data'/f'{k}.json').read_text()) for k in ('items','route','land')}
data['items'] = data['items']['items']
blob = json.dumps(data, ensure_ascii=False, separators=(',',':')).replace('<','\\u003c')
html = (root/'src/template.html').read_text().replace('__DATA__', blob)
(root/'dist').mkdir(exist_ok=True)
(root/'dist/index.html').write_text(html)
print(len(html))
