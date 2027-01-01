import base64
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from fetch_vpn import extract_configs  # noqa: E402
from sub_head import ANNOUNCE, TITLES, happ_routing, sub_head  # noqa: E402


class SubHead(unittest.TestCase):
    def test_limits_of_the_apps(self):
        for lang, title in TITLES.values():
            self.assertLessEqual(len(title), 25)
        for text in ANNOUNCE.values():
            self.assertLessEqual(len(text), 200)

    def test_head_is_comments_only(self):
        for name in TITLES:
            head = sub_head(name)
            self.assertTrue(all(l.startswith("#") for l in head.splitlines()))
            self.assertEqual(extract_configs(head), [])

    def test_files_start_with_it(self):
        for name in TITLES:
            if not (ROOT / name).exists():
                continue  # made by the first update
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertTrue(text.startswith(sub_head(name)), name)
            self.assertEqual(text.count("#announce:"), 1, name)


    def test_happ_profile_opens(self):
        link = happ_routing()
        self.assertTrue(link.startswith("happ://routing/onadd/"))
        profile = json.loads(base64.b64decode(link.rsplit("/onadd/", 1)[1]))
        self.assertEqual(profile["UseChunkFiles"], "true")
        self.assertIn("geosite:category-ru", profile["DirectSites"])
        self.assertEqual(extract_configs(link), [])


if __name__ == "__main__":
    unittest.main()
