"""Partner links: every code is counted, opens only its own address and is described for the statistics service."""
import json, re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_site"


class GoLinks(unittest.TestCase):
    def setUp(self):
        if not (OUT / "links.json").exists():
            self.skipTest("build the site first")
        self.links = json.loads((ROOT / "site" / "links.json").read_text(encoding="utf-8"))["links"]

    def test_every_page_counts_and_opens(self):
        for code, x in self.links.items():
            h = (OUT / "go" / code / "index.html").read_text(encoding="utf-8")
            self.assertIn(f"p=ev2-go-{code}&", h)
            self.assertIn(x.get("to", "https://t.me/NosokVPNBot?start=partner_"), h)
            self.assertIn('content="noindex"', h)
            self.assertIn("http-equiv=\"refresh\"", h)

    def test_public_list_has_no_addresses(self):
        shown = json.loads((OUT / "links.json").read_text(encoding="utf-8"))["links"]
        self.assertEqual(set(shown), set(self.links))
        self.assertTrue(all(set(x) == {"place", "program"} for x in shown.values()))

    def test_links_in_guides_exist_and_are_labelled(self):
        for f in (ROOT / "docs").rglob("*.md"):
            t = f.read_text(encoding="utf-8")
            codes = re.findall(r"vpn-free-russia/go/([a-z0-9-]+)/\)", t)
            self.assertLessEqual(set(codes), set(self.links), f.name)
            if codes:   # the page that carries the link must say that it is a partner link
                self.assertIn("Ссылка на VPN партнёрская", t, f.name)


if __name__ == "__main__":
    unittest.main()
