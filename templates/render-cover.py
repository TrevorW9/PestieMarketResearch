#!/usr/bin/env python3
"""Render an official-font Pestie market research cover; fail closed on missing assets.

Dependencies: reportlab, svglib, fonttools, poppler (pdffonts).
Font files stay in an authorized local asset directory, never in this repo.
"""
import argparse
import subprocess
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from fontTools.ttLib import TTFont as InspectFont


def assert_font(path: Path, required_words):
    if not path.is_file():
        raise RuntimeError(f"Required approved font unavailable: {path}")
    face = InspectFont(str(path))
    names = []
    for record in face["name"].names:
        if record.nameID in (1, 4, 6):
            try:
                names.append(record.toUnicode().lower())
            except Exception:
                pass
    joined = " ".join(names)
    if not all(part in joined for part in required_words):
        raise RuntimeError(f"Font does not match approved face {required_words}: {path.name}")
    return joined


def main():
    a = argparse.ArgumentParser()
    for name in ("logo", "tiempos", "regular", "bold", "output", "category", "title", "research-type", "date"):
        a.add_argument("--" + name, required=True)
    v = a.parse_args()
    paths = {name: Path(getattr(v, name)) for name in ("logo", "tiempos", "regular", "bold")}
    for label, path in paths.items():
        if not path.is_file():
            raise RuntimeError(f"Required {label} asset unavailable: {path}")

    assert_font(paths["tiempos"], ("tiempos", "black"))
    assert_font(paths["regular"], ("neue", "haas", "regular"))
    assert_font(paths["bold"], ("neue", "haas", "bold"))
    pdfmetrics.registerFont(TTFont("PestieDisplay", str(paths["tiempos"])))
    pdfmetrics.registerFont(TTFont("PestieRegular", str(paths["regular"])))
    pdfmetrics.registerFont(TTFont("PestieBold", str(paths["bold"])))

    drawing = svg2rlg(str(paths["logo"]))
    if drawing is None:
        raise RuntimeError("Official SVG logo could not be rendered")
    source_ratio = drawing.width / drawing.height
    expected_ratio = 355.8 / 101.79
    if abs(source_ratio / expected_ratio - 1) > 0.01:
        raise RuntimeError("Logo aspect ratio differs from approved vector source")

    output = Path(v.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    page = canvas.Canvas(str(output), pagesize=letter)
    page.setTitle(f"{v.title} | {v.research_type} | Pestie")
    W,H = letter
    scale = 134/drawing.width
    drawing.scale(scale, scale)
    renderPDF.draw(drawing, page, 67, H-107-(drawing.height*scale))

    page.setFillColor(HexColor("#008060"))
    page.setFont("PestieBold", 11)
    page.drawString(67, 463, v.category.upper())

    page.setFillColor(HexColor("#004C40"))
    page.setFont("PestieDisplay", 43)
    # Wrap only between words; conserve the original two-line layout.
    words = v.title.split()
    lines = []
    while words:
        candidate = []
        while words and pdfmetrics.stringWidth(" ".join(candidate+[words[0]]),"PestieDisplay",43) <= 465:
            candidate.append(words.pop(0))
        if not candidate:
            raise RuntimeError("Single title word is too long for the cover: shorten title")
        lines.append(" ".join(candidate))
    if len(lines) > 3:
        raise RuntimeError("Title exceeds approved three-line cover allowance")
    for i,line in enumerate(lines):
        page.drawString(65,392-i*53,line)

    page.setFillColor(HexColor("#333333"))
    page.setFont("PestieRegular",15)
    page.drawString(67, 295, v.research_type)
    page.setStrokeColor(HexColor("#D9E4E0"))
    page.setLineWidth(.8)
    page.line(67,137,W-67,137)
    page.setFont("PestieRegular",11)
    page.drawString(67,112,v.date)
    page.showPage()
    page.save()

    check = subprocess.run(["pdffonts", str(output)], capture_output=True, text=True, check=True)
    embedded = [line for line in check.stdout.splitlines()[2:] if line.strip()]
    expected = ("PestieDisplay", "PestieRegular", "PestieBold")
    if len(embedded) < 3 or not all("yes" in line.split()[3:5] for line in embedded):
        raise RuntimeError("Embedded font check failed; do not approve output")
    print(f"Created verified-font cover: {output}")
    print(check.stdout)


if __name__ == "__main__":
    main()
