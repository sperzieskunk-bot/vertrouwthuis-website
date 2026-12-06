"""Maakt een voorbeeldversie van site/ in preview/ om als artifact te publiceren.

- index.html wordt zonder <!doctype>/<html>/<head>/<body> geschreven (het artifact voegt die zelf toe).
- Elke pagina krijgt bovenaan een melding dat dit een voorbeeldversie is.
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "docs", ROOT / "preview"

NOTE = ('<div class="preview-note">Voorbeeldversie van de nieuwe website. '
        'De formulieren zijn nog niet gekoppeld en de huidige site op vertrouwthuis.nl is nog niet aangepast.</div>\n')

if OUT.exists():
    shutil.rmtree(OUT)
shutil.copytree(SRC, OUT)

for page in OUT.glob("*.html"):
    html = page.read_text(encoding="utf-8")
    html = html.replace('<a class="skip"', NOTE + '<a class="skip"', 1)
    if page.name == "index.html":
        head = re.search(r"<head>(.*?)</head>", html, re.S).group(1)
        keep = "\n".join(
            m.group(0)
            for m in re.finditer(r"<title>.*?</title>|<link rel=\"(?:icon|apple-touch-icon|preconnect|stylesheet)\"[^>]*>", head)
        )
        body = re.search(r"<body>\n?(.*)</body>", html, re.S).group(1)
        html = keep + "\n" + body
    page.write_text(html, encoding="utf-8")

print("preview klaar:", sorted(p.name for p in OUT.glob("*.html")))
