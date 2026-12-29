#!/usr/bin/env python3
"""Stops a broken build before deploy: links, sitemap, canonical, hreflang, titles, the connect panel."""
import re
import sys
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

OUT = Path(__file__).resolve().parents[1] / "_site"
SITE = "https://aviamastersgh.github.io/vpn-free-russia/"


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.meta, self.alt, self.h1, self.title, self.canon, self._t, self.copy = [], set(), {}, {}, 0, "", "", False, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            assert a["id"] not in self.ids, f"duplicate id {a['id']}"
            self.ids.add(a["id"])
        if tag == "a":
            self.links.append(a.get("href", ""))
        if tag in ("script", "img") and a.get("src"):
            self.links.append(a["src"])
        if tag == "link":
            if a.get("rel") == "canonical":
                self.canon = a["href"]
            elif a.get("hreflang"):
                self.alt[a["hreflang"]] = a["href"]
            else:
                self.links.append(a["href"])
        if tag == "meta" and a.get("name"):
            self.meta[a["name"]] = a.get("content", "")
        self.h1 += tag == "h1"
        self._t = tag == "title"
        if "data-copy-from" in a:
            self.copy.append(a["data-copy-from"])

    def handle_data(self, d):
        if self._t:
            self.title += d
            self._t = False


def local(url):
    return OUT / unescape(urlsplit(url).path).removeprefix("/vpn-free-russia/").lstrip("/")


def main():
    pages, bad = {}, []
    for f in sorted(OUT.rglob("*.html")):
        rel = f.relative_to(OUT).as_posix()
        if re.fullmatch(r"google\w+\.html", rel):
            continue
        p = Page()
        try:
            p.feed(f.read_text(encoding="utf-8"))
        except AssertionError as e:
            bad.append(f"{rel}: {e}")
        pages[SITE + rel.removesuffix("index.html")] = p
    for url, p in pages.items():
        where = url.removeprefix(SITE) or "/"
        for h in p.links:
            u = urljoin(url, h)
            if not u.startswith(SITE):
                continue
            t = local(u)
            t = t / "index.html" if u.split("#")[0].split("?")[0].endswith("/") else t
            if not t.exists():
                bad.append(f"{where}: broken link {h}")
            frag, target = urlsplit(u).fragment, pages.get(u.split("#")[0].split("?")[0])
            if frag and target and frag not in target.ids:
                bad.append(f"{where}: no section #{frag}")
        for sel in p.copy:
            if sel[1:] not in p.ids:
                bad.append(f"{where}: copy button points to missing {sel}")
        if p.h1 != 1:
            bad.append(f"{where}: {p.h1} h1")
        if where != "404.html" and p.canon not in pages:
            bad.append(f"{where}: canonical {p.canon} does not exist")
        for lang, a in p.alt.items():
            if a not in pages:
                bad.append(f"{where}: hreflang {lang} -> missing page")
            elif lang != "x-default" and url not in pages[a].alt.values():
                bad.append(f"{where}: hreflang {lang} is not mutual")
    sm = re.findall(r"<loc>([^<]+)</loc>", (OUT / "sitemap.xml").read_text(encoding="utf-8"))
    seen = {}
    for u in sm:
        p = pages.get(u)
        if not p:
            bad.append(f"sitemap: {u} is not built")
        elif "noindex" in p.meta.get("robots", "") or p.canon != u:
            bad.append(f"sitemap: {u} is not an indexable canonical page")
        else:
            for k, v in (("title", p.title), ("description", p.meta.get("description", ""))):
                if not v or (k, v) in seen:
                    bad.append(f"sitemap: {u} has an empty or repeated {k} ({seen.get((k, v))})")
                seen[k, v] = u
    print(f"pages {len(pages)}, in sitemap {len(sm)}, problems {len(bad)}")
    print("\n".join(bad))
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
