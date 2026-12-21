"""Merge rendered page PDFs into the public media kits.

Usage (from ops/monthly-refresh):
  node render.js "$PWD/mediakit" Fiyatsiz-1.dc.html Fiyatsiz-2.dc.html Fiyatsiz-3.dc.html \
       EN-1.dc.html EN-2.dc.html EN-3-NoPrice.dc.html
  node measure.js "$PWD/mediakit" <same files>   # every page must stay 1056px high
  python3 assemble.py
Outputs mediakit/gulcan-sevindik-media-kit-{tr,en}.pdf
"""
import os
from pypdf import PdfReader, PdfWriter

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mediakit")
KITS = {
    "tr": (["Fiyatsiz-1", "Fiyatsiz-2", "Fiyatsiz-3"], "Gülcan Sevindik — Medya Kiti"),
    "en": (["EN-1", "EN-2", "EN-3-NoPrice"], "Gülcan Sevindik — Media Kit"),
}

for lang, (pages, title) in KITS.items():
    w = PdfWriter()
    for p in pages:
        for page in PdfReader(os.path.join(HERE, p + ".pdf")).pages:
            w.add_page(page)
    w.add_metadata({"/Title": title, "/Author": "Gülcan Sevindik"})
    out = os.path.join(HERE, f"gulcan-sevindik-media-kit-{lang}.pdf")
    with open(out, "wb") as f:
        w.write(f)
    print(out, len(w.pages), "pages")
