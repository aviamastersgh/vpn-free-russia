#!/usr/bin/env python3
"""QR codes of the subscription links, their mirrors and the family page. The addresses never change, so the pictures are kept in the repository and the site build needs no extra package.

    pip install segno && python3 scripts/build_qr.py
"""
from pathlib import Path

import segno

RAW = "https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/"
SITE = "https://aviamastersgh.github.io/vpn-free-russia/"
CODES = {"ru": RAW + "ru_configs.txt", "verified": RAW + "verified_configs.txt", "all": RAW + "all_configs.txt", **{k: f"{RAW}{k}_configs.txt" for k in ("top100", "happ", "iran", "china", "turkey", "arab")}, "family": SITE + "roditelyam/"}
# the README shows a code next to every mirror as well
CDN = "https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/"
HACK = "https://raw.githack.com/aviamastersgh/vpn-free-russia/main/"
for _k in ("ru", "all", "verified"):
    CODES[f"{_k}-jsdelivr"] = f"{CDN}{_k}_configs.txt"
    CODES[f"{_k}-githack"] = f"{HACK}{_k}_configs.txt"
OUT = Path(__file__).resolve().parents[1] / "site" / "assets" / "qr"

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, url in CODES.items():
        # white field and dark modules in both themes: scanners do not read inverted codes reliably
        segno.make(url, error="m", micro=False).save(OUT / f"{name}.svg", scale=8, border=4, dark="#0F1B33", light="#fff", xmldecl=False, omitsize=True, nl=False)
        print(name, url)
