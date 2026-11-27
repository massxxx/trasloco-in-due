#!/usr/bin/env python3
"""Costruisce www/index.html: three.js e font dentro la pagina, cosi' il gioco funziona senza rete."""
import base64, json, pathlib, re
q = pathlib.Path(__file__).parent
cfg = json.loads((q/'app.json').read_text())
html = (q/'index.html').read_text()
three = (q/'vendor'/'three.min.js').read_text()
html = re.sub(r'<script src="https://cdn\.jsdelivr\.net/npm/three@[^"]+"></script>', lambda m: '<script>' + three + '</script>', html)
html = re.sub(r'<link rel="(preconnect|stylesheet)" href="https://fonts\.(googleapis|gstatic)\.com[^"]*"( crossorigin)?>\n?', '', html)
html = re.sub(r"@import url\('https://fonts\.googleapis\.com[^']*'\);", '', html)
ff = ''
for fam, file, w in cfg['fonts']:
    d = base64.b64encode((q/'font'/file).read_bytes()).decode()
    ff += "@font-face{font-family:'%s';font-weight:%d;font-style:normal;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}" % (fam, w, d)
html = html.replace('<head>', '<head><style>' + ff + '</style>', 1)
assert 'cdn.jsdelivr' not in html and 'fonts.googleapis' not in html
out = q/'www'; out.mkdir(exist_ok=True)
(out/'index.html').write_text(html)
print('www/index.html', len(html), 'byte')
