"""Copia in src/img/ le immagini usate dal sito, prendendole dal vecchio fratellirossitti.com.
Va eseguito PRIMA di spegnere il vecchio Drupal. Poi: python build.py
Meglio ancora: sostituisci i file in src/img/ con gli originali ad alta risoluzione
(quelli sul vecchio sito sono spesso piccoli), mantenendo gli stessi nomi.
"""
import urllib.parse
import urllib.request
from pathlib import Path

import build

dest = Path(__file__).parent / "img"
dest.mkdir(exist_ok=True)
for key, src in build.IMAGES.items():
    url = src if src.startswith("http") else build.OLD + src
    parts = urllib.parse.urlsplit(url)
    url = parts._replace(path=urllib.parse.quote(parts.path)).geturl()
    out = dest / f"{key}.{build.img_ext(src)}"
    if out.exists():
        continue
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    out.write_bytes(urllib.request.urlopen(req, timeout=30).read())
    print("ok", out.name)
