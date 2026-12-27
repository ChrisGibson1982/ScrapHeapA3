#!/usr/bin/env python3
"""Build printable A4 PDFs from guides/*.md using markdown and headless Chromium.

Usage:
    python3 tools/build_guides.py

Writes one PDF per guide to guides/pdf/ and a combined print pack
guides/pdf/ALL-GUIDES.pdf. Needs the `markdown` and `playwright` Python packages,
Pillow, and Chromium (Playwright's browser).
Image paths in the guides are relative to the repo root; large photos are
shrunk before they are embedded.
"""
import re
import shutil
import tempfile
from pathlib import Path

import markdown
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "guides"
OUT = SRC / "pdf"

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 9.7pt; line-height: 1.33; color: #111; margin: 0; }
.guide { page-break-after: always; }
.guide:last-child { page-break-after: auto; }
h1 { font-size: 19pt; margin: 0 0 3pt; padding: 7pt 10pt; background: #1e3a5f; color: #fff; border-radius: 4pt; }
.meta { font-size: 8.5pt; color: #444; margin: 0 0 7pt; }
h2 { font-size: 11.5pt; margin: 9pt 0 3pt; padding-bottom: 2pt; border-bottom: 1.5pt solid #1e3a5f; color: #1e3a5f; }
p { margin: 3pt 0; }
ul, ol { margin: 3pt 0 3pt 0; padding-left: 15pt; }
li { margin: 1.8pt 0; }
ul.checks { list-style: none; padding-left: 0; }
ul.checks li { padding-left: 17pt; position: relative; }
ul.checks li::before { content: ''; position: absolute; left: 0; top: 2.5pt; width: 9pt; height: 9pt; border: 1.3pt solid #111; border-radius: 1.5pt; }
blockquote { margin: 5pt 0; padding: 5pt 8pt; border-left: 4pt solid #c0392b; background: #fdecea; font-weight: 600; }
blockquote p { margin: 2pt 0; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0; font-size: 9pt; }
th, td { border: 0.8pt solid #888; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #e6ecf3; }
td.tick, th.tick { width: 16pt; text-align: center; }
figure { margin: 5pt 0; text-align: center; }
figure img { max-height: 62mm; max-width: 100%; border: 0.6pt solid #999; }
ol.legend { text-align: left; font-size: 8pt; margin: 3pt 0 0; padding-left: 14pt; columns: 2; column-gap: 12pt; }
ol.legend li { margin: 1pt 0; break-inside: avoid; }
figcaption { font-size: 8pt; color: #444; }
span.blank { display: inline-block; border-bottom: 0.8pt solid #111; height: 1em; vertical-align: baseline; margin: 0 2pt; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.5pt; background: #f1f1f1; padding: 0 2pt; }
.wrap { padding: 10mm 13mm 12mm 13mm; }
"""


def shrink(src: Path, tmp: Path) -> Path:
    dest = tmp / (src.stem + ".jpg")
    if not dest.exists():
        im = Image.open(src).convert("RGB")
        im.thumbnail((1000, 1000))
        im.save(dest, "JPEG", quality=78)
    return dest


def img_html(src, alt, tmp, path):
    import json
    p = (ROOT / src).resolve()
    if not p.exists():
        raise SystemExit(f"{path.name}: missing image {src}")
    legend = ""
    use = p
    spec = p.with_name(p.name.replace("_annotated.jpg", ".json"))
    if p.name.endswith("_annotated.jpg") and spec.exists():
        data = json.loads(spec.read_text())
        orig = ROOT / data["source"]
        if orig.exists():
            ow, oh = Image.open(orig).size
            im = Image.open(p)
            if im.width == ow and im.height >= oh:
                cropped = tmp / (p.stem + "_crop.jpg")
                im.crop((0, 0, ow, oh)).convert("RGB").save(cropped, "JPEG", quality=90)
                use = cropped
                items = "".join(f"<li>{i['label']}</li>" for i in data["items"])
                legend = f'<ol class="legend">{items}</ol>'
    small = shrink(use, tmp)
    style = ""
    if alt.endswith(" [small]"):
        alt, style = alt[:-8], ' style="max-height:42mm"'
    elif alt.endswith(" [medium]"):
        alt, style = alt[:-9], ' style="max-height:50mm"'
    return f'<figure><img src="file://{small}"{style}><figcaption>{alt}</figcaption>{legend}</figure>'


def render_md(path: Path, tmp: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M).group(1)
    text = text.replace("- [ ] ", "- ☐CHK ").replace("- ☐ ", "- ☐CHK ")
    # fill-in blanks: protect runs of underscores from markdown
    text = re.sub(r"_{3,}", lambda m: f"BLANKX{len(m.group(0))}X", text)
    html = markdown.markdown(text, extensions=["tables", "sane_lists"])
    # checklist lists: remove the placeholder and tag the list
    html = re.sub(r"<ul>\s*<li>☐CHK", "<ul class=\"checks\"><li>", html)
    html = html.replace("☐CHK ", "")
    html = re.sub(r"BLANKX(\d+)X", lambda m: f'<span class="blank" style="width:{int(m.group(1)) * 1.0:.1f}ch"></span>', html)

    html = re.sub(r'<p><img alt="([^"]*)" src="([^"]+)"\s*/?></p>', lambda m: img_html(m.group(2), m.group(1), tmp, path), html)
    # first paragraph after h1 is the meta line
    html = re.sub(r"(</h1>\s*)<p>(.*?)</p>", r'\1<p class="meta">\2</p>', html, count=1, flags=re.S)
    return title, html


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = sorted(SRC.glob("[0-9][0-9]-*.md"))
    if not files:
        raise SystemExit("no guides found")
    tmp = Path(tempfile.mkdtemp(prefix="guides_"))
    pages = []
    for f in files:
        title, body = render_md(f, tmp)
        pages.append((f, title, body))
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        def pdf(html_body, dest, footer):
            html = f"<!doctype html><meta charset='utf-8'><style>{CSS}</style><body>{html_body}</body>"
            f_html = tmp / "page.html"
            f_html.write_text(html, encoding="utf-8")
            page.goto(f"file://{f_html}")
            page.pdf(path=str(dest), format="A4", print_background=True, display_header_footer=True,
                     header_template="<span></span>",
                     footer_template=f"<div style='width:100%;font-size:7pt;color:#555;padding:0 13mm;display:flex;justify-content:space-between;font-family:Arial'><span>{footer}</span><span>page <span class='pageNumber'></span> of <span class='totalPages'></span></span></div>",
                     margin={"top": "0", "bottom": "9mm", "left": "0", "right": "0"})

        for f, title, body in pages:
            pdf(f'<div class="guide"><div class="wrap">{body}</div></div>', OUT / (f.stem + ".pdf"),
                f"ScrapHeapA3 &middot; 2006 Audi A3 Sportback 2.0 TFSI &middot; {title}")
        allbody = "".join(f'<div class="guide"><div class="wrap">{b}</div></div>' for _, _, b in pages)
        pdf(allbody, OUT / "ALL-GUIDES.pdf", "ScrapHeapA3 &middot; 2006 Audi A3 Sportback 2.0 TFSI &middot; print pack")
        browser.close()
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"Built {len(pages)} guides + ALL-GUIDES.pdf in {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
