"""Regenerate, render and check the harassment notice poster (affiche-vsst.html).

The URL below is the only place to change it: running this script rewrites the
inline QR code and every URL marked data-url in affiche-vsst.html, renders
affiche-vsst.pdf (A4) with headless Chromium, then checks that the PDF is one
page, that nothing overflows the sheet, and that the QR code decodes to URL.

Setup, once (development tools only, not used by the site):
    python -m pip install segno zxing-cpp playwright pymupdf
    python -m playwright install chromium
Run from anywhere:
    python print/affiche-vsst.py
"""

import re
import sys
from pathlib import Path

URL = "https://example.org/harcelement"  # Future address of fr/harcelement.html

HERE = Path(__file__).resolve().parent
HTML = HERE / "affiche-vsst.html"
PDF = HERE / "affiche-vsst.pdf"


def regenerate():
    import segno

    qr = segno.make(URL, error="q")
    svg = qr.svg_inline(border=0, omitsize=True, dark="#000", svgclass="qr-code")
    svg = svg.replace("<svg ", '<svg role="img" aria-label="QR code" ', 1)
    html = HTML.read_text(encoding="utf-8")
    html, n_qr = re.subn(r"(<!-- qr:start -->).*?(<!-- qr:end -->)",
                         lambda m: m[1] + svg + m[2], html, flags=re.S)
    html, n_url = re.subn(r'(<a data-url href=")[^"]*(">)[^<]*(</a>)',
                          lambda m: m[1] + URL + m[2] + URL + m[3], html)
    assert n_qr == 1 and n_url >= 1, (n_qr, n_url)
    HTML.write_text(html, encoding="utf-8", newline="\n")
    print(f"QR (version {qr.version}, level {qr.error}) and {n_url} URL(s) set to {URL}")


def render_and_check():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        # Viewport = the printable area (180 x 267 mm at 96 px/in), so the layout matches the printed one.
        page = browser.new_page(viewport={"width": 680, "height": 1009})
        page.goto(HTML.as_uri())
        page.evaluate("document.fonts.ready")
        page.emulate_media(media="print")
        overflow = page.evaluate("""() => {
            const s = document.querySelector('.sheet'), box = s.getBoundingClientRect();
            const out = [...s.querySelectorAll('*')].some(e => { const r = e.getBoundingClientRect();
                return r.width && (r.bottom > box.bottom + 0.5 || r.right > box.right + 0.5 || r.left < box.left - 0.5 || r.top < box.top - 0.5); });
            return { sheet: s.scrollHeight - s.clientHeight + (out ? 1 : 0), page: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                     fonts: ['300 1em Oswald', '300 1em Overpass'].every(f => document.fonts.check(f)) };
        }""")
        page.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True)
        browser.close()

    import pymupdf
    import zxingcpp
    from PIL import Image

    doc = pymupdf.open(PDF)
    w_mm, h_mm = (round(v / 72 * 25.4, 1) for v in doc[0].rect[2:])
    pix = doc[0].get_pixmap(dpi=200)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    # Every expected text is in the PDF, inside the 15 mm margins.
    margin = 15 / 25.4 * 72 - 1
    inner = pymupdf.Rect(margin, margin, doc[0].rect.width - margin, doc[0].rect.height - margin)
    words = doc[0].get_text("words")
    text = " ".join(w[4] for w in words)
    expected = ["HARCÈLEMENT", "L1152-4", "Médecin", "Inspection", "Défenseur", "09 69 39 00 00", "CSE", "222-33-2", URL]
    inside = all(inner.contains(pymupdf.Rect(w[:4])) for w in words)
    codes = [r.text for r in zxingcpp.read_barcodes(img) if r.format == zxingcpp.BarcodeFormat.QRCode]

    checks = {
        "one page": len(doc) == 1,
        f"A4 ({w_mm} x {h_mm} mm)": abs(w_mm - 210) <= 0.5 and abs(h_mm - 297) <= 0.5,
        "nothing overflows": overflow["sheet"] <= 0 and overflow["page"] <= 0 and inside,
        "all texts present": all(e.lower() in text.lower() for e in expected),
        "site fonts loaded": overflow["fonts"],
        f"QR decodes to URL ({codes})": codes == [URL],
    }
    for name, ok in checks.items():
        print(("OK   " if ok else "FAIL ") + name)
    print(PDF)
    return all(checks.values())


if __name__ == "__main__":
    regenerate()
    sys.exit(0 if render_and_check() else 1)
