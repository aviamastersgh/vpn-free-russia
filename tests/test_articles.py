"""The blog block on the site: newest titles from the feed, and a build that survives a broken feed."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_site as b  # noqa: E402

FEED = '''<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">
<entry><title type="html">VPN &amp;lt;b&amp;gt; один</title><link href="https://aviamastersgh.github.io/vpn-articles/a.html" rel="alternate"/></entry>
<entry><title>Чужая</title><link href="https://example.com/x" rel="alternate"/></entry></feed>'''


class Articles(unittest.TestCase):
    def feed(self, text):
        f = tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False, encoding="utf-8")
        f.write(text); f.close()
        os.environ["ARTICLES_FEED"] = Path(f.name).as_uri()
        self.addCleanup(os.environ.pop, "ARTICLES_FEED", None)

    def test_only_own_articles(self):
        self.feed(FEED)
        self.assertEqual([u for _, u in b.load_articles()], [b.ARTICLES + "a.html"])
        self.assertNotIn("<b>", b.article_links(b.load_articles()).split("</span><span>")[1])

    def test_broken_feed_does_not_stop_build(self):
        self.feed("<feed")
        self.assertEqual(b.load_articles(), [])


if __name__ == "__main__":
    unittest.main()
