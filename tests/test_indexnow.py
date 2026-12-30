"""IndexNow: which pages are sent and when."""
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import indexnow as ix  # noqa: E402

A, B = ix.SITES
XML = f"""<urlset><url><loc>{A}</loc><lastmod>2026-12-30</lastmod></url><url><loc>{A}old/</loc><lastmod>2026-10-01</lastmod></url>
<url><loc>{A}nodate/</loc></url><url>
<loc>{B}a.html</loc>
<lastmod>2026-12-30T00:00:00+00:00</lastmod>
</url></urlset>"""


class IndexNow(unittest.TestCase):
    def run_main(self, event="push", key_ok=True):
        def get(url):
            if url.endswith(".xml"):
                return XML
            if key_ok:
                return url.rsplit("/", 1)[1][:-4]
            raise OSError("404")
        with mock.patch.dict(os.environ, {"GITHUB_EVENT_NAME": event}), mock.patch.object(sys, "argv", ["x"]), \
                mock.patch.object(ix, "get", get), mock.patch.object(ix, "send", return_value="HTTP 200") as send:
            ix.main()
        return send.call_args_list

    def test_pages(self):
        self.assertEqual(len(ix.pages(XML, A)), 3)
        self.assertEqual(ix.pages(XML, A, "2026-12-29"), [A])
        self.assertEqual(ix.pages(XML, B, "2026-12-29"), [B + "a.html"])

    def test_push_sends_both_sites_to_both_engines(self):
        self.assertEqual({(c.args[0], c.args[2]) for c in self.run_main()}, {(e, s) for e in ix.ENGINES for s in ix.SITES})

    def test_missing_key_file_sends_nothing(self):
        self.assertEqual(self.run_main(key_ok=False), [])


if __name__ == "__main__":
    unittest.main()
