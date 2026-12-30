#!/usr/bin/env python3
"""Logo files and the picture shown when a link is shared. Run by hand after a change; the results are kept in the repository.

    pip install fonttools brotli playwright && python3 scripts/build_brand.py      (CHROME=/path/to/chrome uses an installed browser)
"""
import os
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SITE, OUT = ROOT / "site" / "assets", ROOT / "assets" / "logo"
BLUE = "#2457F5"
# a shield with the letter V
SHIELD = "M32 2.500 58 11.500V30c0 16-10.500 26.500-26 31.500C16.500 56.500 6 46 6 30V11.500z"
V = "M16.500 19.500h10L32 34l5.500-14.500h10L36.800 45.500h-9.600z"
MARK = f'<path d="{SHIELD}" fill="{BLUE}" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round"/><path d="{V}" fill="#fff"/>'
SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}"{extra}>{body}</svg>\n'


def word(text, size, x, y, color):
    """Text as outlines: pictures on GitHub cannot load a font."""
    font = TTFont(SITE / "fonts" / "onest-latin-800-normal.woff2")
    glyphs, cmap, k = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    out = SVGPathPen(glyphs, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip("."))
    for ch in text:
        g = glyphs[cmap[ord(ch)]]
        g.draw(TransformPen(out, (k, 0, 0, -k, x, y)))
        x += g.width * k - size * .02
    return f'<path d="{out.getCommands()}" fill="{color}"/>', x


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    mark = SVG.format(box="0 0 64 64", extra="", body=MARK)
    (SITE / "favicon.svg").write_text(mark)
    (OUT / "mark.svg").write_text(mark)
    for name, color in (("logo", "#0F1B33"), ("logo-dark", "#FFFFFF")):
        path, width = word("vpn-free-russia", 38, 74, 45, color)
        (OUT / f"{name}.svg").write_text(SVG.format(box=f"0 0 {width + 2:.0f} 64", extra=' role="img" aria-label="vpn-free-russia"', body=MARK + path))
    # white shield on a blue field: the corners may be cut to a circle
    square = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-16 -16 96 96" width="{{0}}" height="{{0}}" style="display:block;background:{BLUE}"><path d="{SHIELD}" fill="#fff"/><path d="{V}" fill="{BLUE}"/></svg>'
    fonts = "".join(f'@font-face{{font-family:O;font-weight:{w};src:url({(SITE / "fonts" / f"onest-{s}-{w}-normal.woff2").as_uri()});unicode-range:{r}}}'
                    for w in (400, 800) for s, r in (("cyrillic", "U+0400-04FF"), ("latin", "U+0000-00FF,U+2000-206F")))
    share = f"""<!doctype html><meta charset="utf-8"><style>{fonts}*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:{BLUE};color:#fff;font:400 34px/1.4 O;overflow:hidden;position:relative}}
.v{{position:absolute;right:80px;top:155px;height:320px}}.t{{position:absolute;left:80px;top:78px;width:700px;height:474px;display:flex;flex-direction:column;justify-content:space-between}}
b{{font:800 34px O}}h1{{font:800 84px/1.04 O;letter-spacing:-.03em;margin-bottom:24px}}</style>
<svg class="v" viewBox="4 1 56 62"><path d="{SHIELD}" fill="#fff"/><path d="{V}" fill="{BLUE}"/></svg>
<div class="t"><b>vpn-free-russia</b><div><h1>Бесплатный VPN для&nbsp;России</h1><p>Подписка VLESS для Happ, Karing, Hiddify и&nbsp;v2rayNG. Без регистрации.</p></div></div>"""
    page_file = ROOT / ".brand.html"
    with sync_playwright() as p:
        chrome = os.environ.get("CHROME")
        g = p.chromium.launch(**({"executable_path": chrome} if chrome else {}), args=["--no-sandbox"]).new_page(viewport={"width": 1200, "height": 630})
        try:
            page_file.write_text(share, encoding="utf-8")
            g.goto(page_file.as_uri())
            g.evaluate("document.fonts.ready")
            g.screenshot(path=SITE / "og.png")
        finally:
            page_file.unlink()
        for size, target in ((180, SITE / "apple-touch-icon.png"), (512, OUT / "avatar.png")):
            g.set_viewport_size({"width": size, "height": size})
            g.set_content(f'<meta charset="utf-8"><style>body{{margin:0}}</style>{square.format(size)}')
            g.screenshot(path=target)


if __name__ == "__main__":
    main()
