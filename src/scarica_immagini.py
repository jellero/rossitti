"""Copia in src/img/ tutte le immagini usate dal sito, prendendole dai vecchi siti
(fratellirossitti.com e restaurotecnologico.it).

Va eseguito PRIMA di spegnere i vecchi siti:
  python build.py            (genera immagini.json, la lista delle immagini usate)
  python scarica_immagini.py
  python build.py            (versione definitiva con le immagini locali)

Se Pillow è installato (pip install pillow) le foto vengono ridotte a 1600 px e compresse
(sotto i 350 KB circa): pagine più veloci su telefono, cosa che Google premia.
"""
import json
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
OLD = "https://www.fratellirossitti.com/sites/default/files/"
RT = "https://www.restaurotecnologico.it/sites/default/files/"
EXTRA = {"https://www.fratellirossitti.com/Logo%20VELOXY%C2%AE.png": "logo-veloxy.png"}

try:
    from PIL import Image
except ImportError:
    Image = None

dest = ROOT / "img"
dest.mkdir(exist_ok=True)
lista = json.loads((ROOT / "immagini.json").read_text(encoding="utf-8"))
sorgenti = {}
for p, n in lista.items():
    if p.startswith("rt:"):
        sorgenti[RT + urllib.parse.quote(p[3:])] = n
    else:
        sorgenti[OLD + urllib.parse.quote(p)] = n
sorgenti |= EXTRA

for url, nome in sorgenti.items():
    out = dest / nome
    if out.exists():
        continue
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    out.write_bytes(urllib.request.urlopen(req, timeout=60).read())
    if Image and out.suffix in (".jpg", ".png"):
        im = Image.open(out)
        if max(im.size) > 1600 or out.stat().st_size > 350_000:
            im.thumbnail((1600, 1600))
            if out.suffix == ".jpg":
                im.convert("RGB").save(out, quality=78, optimize=True, progressive=True)
            else:
                im.save(out, optimize=True)
    print("ok", nome)
print(f"{len(sorgenti)} immagini in {dest}")
