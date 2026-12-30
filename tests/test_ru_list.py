"""The main (RU) list: white-list servers first, ordinary ones after them, never empty because a source is down."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fetch_vpn as f  # noqa: E402

W = "vless://a@10.0.0.1:443?security=tls#white"
P1, P2 = "vless://b@10.0.0.2:443?security=tls#one", "vless://c@10.0.0.3:443?security=tls#two"


class RuList(unittest.TestCase):
    def setUp(self):
        self.old, self.dir = os.getcwd(), tempfile.TemporaryDirectory()
        os.chdir(self.dir.name)

    def tearDown(self):
        os.chdir(self.old)
        self.dir.cleanup()

    def run_with(self, pages, alive=lambda c: True):
        with mock.patch.object(f, "fetch_url", lambda u: pages.get(u.rsplit("/", 1)[1], "")), mock.patch.object(f, "check_config", alive):
            f.save_ru_configs()
        return f.previous_ru()

    def test_white_first_and_no_duplicates(self):
        got = self.run_with({"WHITE-CIDR-RU-all.txt": W, "BLACK_VLESS_RUS_mobile.txt": P1, "BLACK_VLESS_RUS.txt": f"{P1[:-3]}other-name\n{P2}\n{W}"})
        self.assertEqual(got, [W, P1, P2])

    def test_dead_plain_servers_are_dropped_but_white_stay(self):
        got = self.run_with({"WHITE-CIDR-RU-all.txt": W, "BLACK_VLESS_RUS.txt": f"{P1}\n{P2}"}, lambda c: c == P2)
        self.assertEqual(got, [W, P2])

    def test_no_network_keeps_plain(self):
        self.assertEqual(self.run_with({"BLACK_VLESS_RUS.txt": P1}, lambda c: False), [P1])

    def test_sources_down_keep_previous_list(self):
        self.run_with({"WHITE-CIDR-RU-all.txt": W})
        self.assertEqual(self.run_with({}), [W])


if __name__ == "__main__":
    unittest.main()
