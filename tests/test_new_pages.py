"""QR codes and question-and-answer data. Run after the build: python3 -m unittest tests/test_new_pages.py"""
import json
import re
import sys
import unittest
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
SITE = ROOT / "_site"


class NewPages(unittest.TestCase):
    def test_qr_files_are_current(self):
        try:
            import segno
        except ImportError:
            self.skipTest("segno is not installed")
        import io
        from build_qr import CODES, OUT
        for name, url in CODES.items():
            buf = io.BytesIO()
            segno.make(url, error="m", micro=False).save(buf, kind="svg", scale=8, border=4, dark="#0F1B33", light="#fff", xmldecl=False, omitsize=True, nl=False)
            self.assertEqual(buf.getvalue(), (OUT / f"{name}.svg").read_bytes(), name)

    def test_readme_pictures_exist(self):
        for f in ROOT.glob("README*.md"):
            for src in re.findall(r'(?:src|srcset)="([^":?]+)', f.read_text(encoding="utf-8")):
                self.assertTrue((ROOT / src).is_file(), f"{f.name}: {src}")

    def test_answers_in_data_are_visible_on_the_page(self):
        found = 0
        for f in SITE.glob("guides/ru/*/index.html"):
            page = f.read_text(encoding="utf-8")
            ld = json.loads(re.search(r'ld\+json">(.+?)</script>', page, re.S).group(1))
            text = re.sub(r"\s+", " ", unescape(re.sub(r"<svg.*?</svg>|<[^>]+>", "", page.split("<article", 1)[1])))
            for block in ld["@graph"]:
                for q in block.get("mainEntity", []) if block["@type"] == "FAQPage" else []:
                    found += 1
                    self.assertIn(q["name"], text, f)
                    self.assertIn(re.sub(r"\s+", " ", q["acceptedAnswer"]["text"]), text, f)
        self.assertGreaterEqual(found, 20)


if __name__ == "__main__":
    unittest.main()
