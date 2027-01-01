import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from fetch_vpn import extract_configs  # noqa: E402
from sub_head import ANNOUNCE, TITLES, sub_head  # noqa: E402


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
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertTrue(text.startswith(sub_head(name)), name)
            self.assertEqual(text.count("#announce:"), 1, name)


if __name__ == "__main__":
    unittest.main()
