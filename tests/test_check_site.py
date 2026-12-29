"""The build check must fail on every kind of breakage it promises to catch. Needs a built _site/."""
import json
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_site as C  # noqa: E402

GUIDE = "guides/ru/happ/index.html"


class Broken(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(ROOT / "_site", self.tmp / "s")
        self.was, C.OUT = C.OUT, self.tmp / "s"

    def tearDown(self):
        C.OUT = self.was
        shutil.rmtree(self.tmp)

    def swap(self, file, a, b, n=1):
        f = C.OUT / file
        s = f.read_text(encoding="utf-8")
        self.assertIn(a, s)
        f.write_text(s.replace(a, b, n), encoding="utf-8")

    def test_good_build_passes(self):
        self.assertFalse(C.main())

    def test_breakages(self):
        cases = {
            "link": (GUIDE, 'href="../../../guides/"', 'href="../../../guidez/"'),
            "encoded parent": (GUIDE, 'href="../../../guides/"', 'href="%2e%2e/%2e%2e/%2e%2e/%2e%2e/x"'),
            "canonical twice": (GUIDE, '<link rel="canonical"', '<link rel="canonical" href="https://x.example/"><link rel="canonical"'),
            "canonical to a hidden page": ("guides/seo/index.html", f'rel="canonical" href="{C.SITE}"', f'rel="canonical" href="{C.SITE}star/"'),
            "canonical chain": ("guides/seo/index.html", f'rel="canonical" href="{C.SITE}"', f'rel="canonical" href="{C.SITE}guides/free-vpn-russia/"'),
            "one-way hreflang": ("en/index.html", 'hreflang="ru"', 'hreflang="de"'),
            "wrong language": ("en/index.html", '<html lang="en"', '<html lang="ru"'),
            "noindex in the sitemap": (GUIDE, "max-image-preview:large", "noindex"),
            "missing from the sitemap": ("sitemap.xml", f"<loc>{C.SITE}guides/ru/happ/</loc>", f"<loc>{C.SITE}en/</loc>"),
            "sitemap is not xml": ("sitemap.xml", "</urlset>", ""),
            "structured data": (GUIDE, '"@context": "https://schema.org"', '"@context": https'),
            "copy target": ("index.html", 'data-copy-from="#sub-url"', 'data-copy-from="#nope"'),
            "event name": ("index.html", 'data-ev="servers_open"', 'data-ev="connect-sticky"'),
            "unofficial download": ("index.html", 'data-get="https://incy.cc/"', 'data-get="https://incy.example/"'),
            "button without a link": ("index.html", 'data-main href="happ:', 'data-main href="" x="'),
            "og image": ("index.html", "assets/og.png", "assets/none.png"),
            "font": ("index.html", "url(assets/fonts/", "url(assets/fontz/"),
            "second h1": ("index.html", "</main>", "<h1>x</h1></main>"),
            "counts": ("status.json", '"all": ', '"all": 1'),
            "status": ("status.json", "last_successful_check_at", "nope"),
        }
        for name, (file, a, b) in cases.items():
            with self.subTest(name):
                self.tearDown()
                self.setUp()
                self.swap(file, a, b)
                self.assertTrue(C.main(), name)

    def test_future_and_empty(self):
        s = json.loads((C.OUT / "status.json").read_text())
        at = datetime.fromisoformat(s["last_successful_check_at"].replace("Z", "+00:00"))
        bad = []
        C.check_status(bad, at + timedelta(hours=1))
        self.assertEqual(bad, [])
        C.check_status(bad, at - timedelta(hours=1))
        self.assertIn("future", bad[0])
        (C.OUT / "data" / "ru.json").write_text("[]")
        bad = []
        C.check_status(bad, datetime.now(timezone.utc) + timedelta(days=1))
        self.assertTrue(any("empty" in x for x in bad))


if __name__ == "__main__":
    unittest.main()
