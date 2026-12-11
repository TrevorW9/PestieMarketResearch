#!/usr/bin/env python3
"""Render a one-page Pestie cover with verified embedded brand fonts.

Requires weasyprint, fonttools, and poppler's pdffonts.
Use licensed font files and the official logo from an authorized local asset directory.
Never commit font files to this repository.
"""
import argparse
import html
import subprocess
from pathlib import Path

from fontTools.ttLib import TTFont
from weasyprint import HTML


def verify_font(path, name_parts):
    if not path.is_file():
        raise RuntimeError(f"Approved font not available: {path}")
    font = TTFont(str(path))
    names = []
    for entry in font["name"].names:
        if entry.nameID in (1, 4, 6):
            try:
                names.append(entry.toUnicode().lower())
            except Exception:
                pass
    joined = " ".join(names)
    if not all(part.lower() in joined for part in name_parts):
        raise RuntimeError(f"Unexpected font identity at {path.name}")
    fs_type = font["OS/2"].fsType
    if fs_type & 0x0002 or fs_type & 0x0200:
        raise RuntimeError(f"Font embedding is restricted by file metadata: {path.name}")


def render(args):
    logo, display, regular, bold = (
        Path(args.logo).resolve(), Path(args.tiempos).resolve(),
        Path(args.regular).resolve(), Path(args.bold).resolve())
    if not logo.is_file() or "<svg" not in logo.read_text(encoding="utf-8"):
        raise RuntimeError("Original Pestie SVG asset is missing")
    if "355.8 101.79" not in logo.read_text(encoding="utf-8"):
        raise RuntimeError("Unexpected Pestie SVG viewBox: verify approved logo")
    verify_font(display, ("tiempos", "black"))
    verify_font(regular, ("neue", "haas", "regular"))
    verify_font(bold, ("neue", "haas", "bold"))
    css = f"""
    @page {{ size: Letter; margin: 0 }}
    @font-face {{ font-family: Tiempos; src: url('{display.as_uri()}'); font-weight: 900 }}
    @font-face {{ font-family: Unica; src: url('{regular.as_uri()}'); font-weight: 400 }}
    @font-face {{ font-family: Unica; src: url('{bold.as_uri()}'); font-weight: 700 }}
    * {{ box-sizing: border-box }}
    body {{ margin: 0 }}
    .sheet {{ position: relative; width: 612pt; height: 792pt; background: white }}
    .logo {{ position:absolute; left:67pt; top:105pt; width:134pt; height:auto }}
    .category {{ position:absolute; left:67pt; top:315pt; color:#008060;
        font:700 11pt Unica; letter-spacing:.06em; text-transform:uppercase }}
    .title {{ position:absolute; left:65pt; top:376pt; width:475pt; color:#004C40;
        font:900 43pt/1.18 Tiempos; overflow-wrap:normal }}
    .kind {{ position:absolute; left:67pt; top:489pt; color:#333; font:400 15pt/1.5 Unica }}
    .rule {{ position:absolute; left:67pt; right:67pt; top:655pt;
        border-top:.8pt solid #D9E4E0 }}
    .date {{ position:absolute; left:67pt; top:680pt; color:#333; font:400 11pt Unica }}
    """
    def safe(s):
        return html.escape(s, quote=True)
    document = f"""<!doctype html><html><head><meta charset="utf-8">
    <style>{css}</style></head><body><main class="sheet">
    <img class="logo" src="{logo.as_uri()}" alt="Pestie">
    <div class="category">{safe(args.category)}</div>
    <div class="title">{safe(args.title)}</div>
    <div class="kind">{safe(args.research_type)}</div>
    <div class="rule"></div><div class="date">{safe(args.date)}</div>
    </main></body></html>"""
    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=document, base_url=str(output.parent)).write_pdf(str(output))
    result = subprocess.run(["pdffonts", str(output)], capture_output=True,
                            text=True, check=True)
    rows = result.stdout.splitlines()[2:]
    if len(rows) < 3 or not all("yes" in row for row in rows):
        raise RuntimeError("Font embedding check failed")
    if not any("Tiempos" in row for row in rows):
        raise RuntimeError("Tiempos display font not embedded")
    if sum("Unica" in row for row in rows) < 2:
        raise RuntimeError("Neue Haas Unica regular and bold not embedded")
    print(f"Verified embedded-font cover: {output}")
    print(result.stdout)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    for field in ("logo", "tiempos", "regular", "bold", "output",
                  "category", "title", "research-type", "date"):
        p.add_argument("--" + field, required=True)
    render(p.parse_args())
