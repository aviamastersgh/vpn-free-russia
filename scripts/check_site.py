#!/usr/bin/env python3
"""Stops a broken build before deploy: links, assets, sitemap, canonical, hreflang, structured data, the connect panel, event names, freshness.

    python3 scripts/check_site.py             everything in _site/, no network
    python3 scripts/check_site.py --external  also opens download links (slow, not part of the deploy)
"""
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_site"
SITE = "https://aviamastersgh.github.io/vpn-free-russia/"
LANGS = {"ru", "en", "zh", "fa", "tr", "ar"}
# the vocabulary shared with the statistics service, see docs/analytics/README.md
EVENTS = {"cta_scroll", "device_select", "client_select", "list_select", "copy_attempt", "copy_success", "copy_failure", "manual_copy_instruction", "deep_link_attempt", "auto_import_attempt",
          "possible_app_switch", "deep_link_timeout", "fallback_shown", "download_click", "github_outbound", "star_intent", "bot_outbound", "servers_open", "qr_open", "share"}
# an app is offered only from its developer or an official store
DOWNLOADS = ("https://github.com/Happ-proxy/", "https://github.com/2dust/", "https://github.com/KaringX/", "https://github.com/hiddify/", "https://github.com/INCY-DEV/", "https://play.google.com/store/apps/details?id=", "https://apps.apple.com/", "https://incy.cc/")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.dup, self.meta, self.alt, self.canon, self.copy = [], set(), [], {}, {}, [], []
        self.h1, self.title, self.lang, self.ld, self.events, self.gets, self.main = 0, "", "", [], [], [], []
        self.noalt, self.css, self._in, self._buf = 0, "", "", ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            if a["id"] in self.ids:
                self.dup.append(a["id"])
            self.ids.add(a["id"])
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag in ("script", "img") and a.get("src"):
            self.links.append(a["src"])
        if tag == "img" and "alt" not in a:
            self.noalt += 1
        if tag == "link":
            if a.get("rel") == "canonical":
                self.canon.append(a["href"])
            elif a.get("hreflang"):
                self.alt[a["hreflang"]] = a["href"]
            else:
                self.links.append(a["href"])
        if tag == "meta" and (a.get("name") or a.get("property")):
            self.meta[a.get("name") or a["property"]] = a.get("content", "")
        self.h1 += tag == "h1"
        if "data-copy-from" in a:
            self.copy.append(a["data-copy-from"])
        if a.get("data-ev"):
            self.events.append(a["data-ev"])
        for k in ("data-get",):
            if a.get(k):
                self.gets.append(a[k])
        if "data-get-link" in a:
            self.gets.append(a["href"])
        if "data-main" in a:
            self.main.append(a.get("href", ""))
        if tag in ("title", "style") or (tag == "script" and a.get("type") == "application/ld+json"):
            self._in, self._buf = tag, ""

    def handle_data(self, d):
        if self._in:
            self._buf += d

    def handle_endtag(self, tag):
        if tag == self._in:
            if tag == "title":
                self.title = self.title or self._buf
            elif tag == "style":
                self.css += self._buf
            else:
                self.ld.append(self._buf)
            self._in = ""


def bare(url):
    """The address a page is known by: no query, no fragment, unescaped path."""
    p = urlsplit(url)
    return f"{p.scheme}://{p.netloc.lower()}{unquote(p.path) or '/'}"


def missing(url):
    path = bare(url).removeprefix(SITE)
    if ".." in path.split("/"):
        return True
    t = OUT / path
    return not (t / "index.html" if path == "" or path.endswith("/") else t).is_file()


def check_status(bad, now=None):
    """The list must be real: counted, not empty, checked in the past."""
    now = now or datetime.now(timezone.utc)
    try:
        s = json.loads((OUT / "status.json").read_text(encoding="utf-8"))
        at = datetime.fromisoformat(s["last_successful_check_at"].replace("Z", "+00:00"))
        age = (now - at).total_seconds() / 3600
        counts = {k: s["counts"][k] for k in ("all", "tcp_reachable", "ru")}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        bad.append(f"status.json is unreadable: {type(e).__name__} {e}")
        return
    if age < -0.2:
        bad.append(f"status.json: the check is dated in the future ({at})")
    if age > 48:
        print(f"warning: the list was checked {age:.0f} hours ago, the page will say so")
    for key, name in (("all", "all"), ("tcp_reachable", "verified"), ("ru", "ru")):
        n = len(json.loads((OUT / "data" / f"{name}.json").read_text(encoding="utf-8")))
        if not n:
            bad.append(f"data/{name}.json is empty")
        if n != counts[key]:
            bad.append(f"status.json says {counts[key]} for {key}, the published list has {n}")


def check_external(pages, bad):
    for u in sorted({g for p in pages.values() for g in p.gets}):
        try:
            code = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).status
        except urllib.error.HTTPError as e:
            code = e.code
        except OSError as e:
            code = type(e).__name__
        print(f"{code} {u}")
        if code in (404, 410):
            bad.append(f"download link is dead: {u}")


def main(external=False):
    pages, bad = {}, []
    for f in sorted(OUT.rglob("*.html")):
        rel = f.relative_to(OUT).as_posix()
        if re.fullmatch(r"google\w+\.html", rel):
            continue
        p = Page()
        p.feed(f.read_text(encoding="utf-8"))
        pages[SITE + rel.removesuffix("index.html")] = p
    hidden = {u for u, p in pages.items() if "noindex" in p.meta.get("robots", "")}
    for url, p in pages.items():
        where = url.removeprefix(SITE) or "/"
        say = lambda text: bad.append(f"{where}: {text}")
        for i in p.dup:
            say(f"duplicate id {i}")
        for h in [*p.links, *re.findall(r"url\(([^)\"']+)\)", p.css), p.meta.get("og:image", "")]:
            u = urljoin(url, h)
            if urlsplit(u).scheme == "http" or h.lower().startswith("javascript:"):
                say(f"unsafe link {h}")
            if not u.startswith(SITE):
                continue
            if missing(u):
                say(f"broken link {h}")
            frag, target = urlsplit(u).fragment, pages.get(bare(u))
            if frag and target and unquote(frag) not in target.ids:
                say(f"no section #{frag}")
        for sel in p.copy:
            if sel[1:] not in p.ids:
                say(f"copy button points to missing {sel}")
        if p.h1 != 1:
            say(f"{p.h1} h1")
        if p.lang not in LANGS:
            say(f"unknown language {p.lang!r}")
        if p.noalt:
            say(f"{p.noalt} images without alt")
        for x in p.ld:
            try:
                assert json.loads(x)["@context"] == "https://schema.org"
            except (ValueError, KeyError, AssertionError):
                say("structured data is broken")
        for e in p.events:
            if not re.fullmatch(r"[a-z_]+(-[\w.]+)?", e, re.I) or e.split("-")[0] not in EVENTS:
                say(f"unknown event {e}")
        for g in p.gets:
            if not g.startswith(DOWNLOADS):
                say(f"download link is not official: {g}")
        if "connect" in p.ids and (not p.main or any(not re.match(r"[a-z0-9+.-]+://", m) for m in p.main) or "sub-url" not in p.ids):
            say("the connect button does not work without JavaScript")
        if where == "404.html":
            continue
        if len(p.canon) != 1:
            say(f"{len(p.canon)} canonical links")
            continue
        c = p.canon[0]
        if c not in pages:
            say(f"canonical {c} does not exist")
        elif c != url and (pages[c].canon != [c] or c in hidden):
            say(f"canonical {c} is not a final indexable page")
        if p.alt:
            if url not in p.alt.values() and c == url:
                say("hreflang has no link to the page itself")
            if p.alt.get(p.lang) != url and c == url:
                say("hreflang does not match the page language")
        for lang, a in p.alt.items():
            if a not in pages:
                say(f"hreflang {lang} -> missing page")
            elif lang != "x-default" and url not in pages[a].alt.values():
                say(f"hreflang {lang} is not mutual")
            elif lang != "x-default" and pages[a].lang != lang:
                say(f"hreflang {lang} -> a page in {pages[a].lang}")
    try:
        root = ET.parse(OUT / "sitemap.xml").getroot()
        sm = [e.text for e in root.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
    except ET.ParseError as e:
        sm = []
        bad.append(f"sitemap.xml: {e}")
    seen = {}
    for u in sm:
        p = pages.get(u)
        if sm.count(u) > 1:
            bad.append(f"sitemap: {u} is listed twice")
        if not p:
            bad.append(f"sitemap: {u} is not built")
        elif u in hidden or p.canon != [u]:
            bad.append(f"sitemap: {u} is not an indexable canonical page")
        else:
            for k, v in (("title", p.title), ("description", p.meta.get("description", ""))):
                if not v or (k, v) in seen:
                    bad.append(f"sitemap: {u} has an empty or repeated {k} ({seen.get((k, v))})")
                seen[k, v] = u
    for u, p in pages.items():
        if u not in hidden and p.canon == [u] and u not in sm:
            bad.append(f"sitemap: {u} is missing")
    check_status(bad)
    if external:
        check_external(pages, bad)
    print(f"pages {len(pages)}, in sitemap {len(sm)}, aliases {sum(p.canon != [u] and u not in hidden for u, p in pages.items())}, noindex {len(hidden)}, problems {len(bad)}")
    print("\n".join(bad))
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main("--external" in sys.argv))
