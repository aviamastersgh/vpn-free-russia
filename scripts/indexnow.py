#!/usr/bin/env python3
"""Tell Yandex and Bing about new and changed pages (IndexNow protocol).

Runs after a successful Pages deploy and covers the site and the articles.
Neither engine needs an account: the key file published next to the pages is
the proof of ownership. Off until site/config.json has "indexnow_key".

A push or a manual run sends every page. Scheduled runs send only what changed
since yesterday, at night, about once a day. --all sends everything,
--dry-run only prints the addresses.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOST = "aviamastersgh.github.io"
SITES = (f"https://{HOST}/vpn-free-russia/", f"https://{HOST}/vpn-articles/")
ENGINES = {"Yandex": "https://yandex.com/indexnow", "Bing": "https://www.bing.com/indexnow"}


def get(url):
    with urllib.request.urlopen(url, timeout=20) as r:
        return r.read().decode("utf-8")


def pages(xml, site, since=""):
    """Addresses from a sitemap, only this site's; with since, only pages dated that day or later."""
    out = []
    for block in re.findall(r"<url>(.*?)</url>", xml, re.S):
        loc = re.search(r"<loc>\s*([^<\s]+)\s*</loc>", block)
        mod = re.search(r"<lastmod>\s*([\d-]{10})", block)
        if loc and loc[1].startswith(site) and (not since or (mod and mod[1] >= since)):
            out.append(loc[1])
    return out[:10000]


def send(engine, key, site, urls):
    body = json.dumps({"host": HOST, "key": key, "keyLocation": f"{site}{key}.txt", "urlList": urls}).encode()
    req = urllib.request.Request(ENGINES[engine], data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return f"HTTP {r.status} {r.read()[:200].decode('utf-8', 'replace')}".strip()
    except urllib.error.HTTPError as exc:
        return f"HTTP {exc.code} {exc.read()[:200].decode('utf-8', 'replace')}".strip()
    except Exception as exc:  # logged, the deploy is not failed
        return f"error: {exc}"


def main():
    dry = "--dry-run" in sys.argv
    key = json.loads((ROOT / "site" / "config.json").read_text(encoding="utf-8")).get("indexnow_key", "")
    now = datetime.now(timezone.utc)
    since = ""
    if os.environ.get("GITHUB_EVENT_NAME") == "schedule" and "--all" not in sys.argv:
        if now.hour >= 4:
            print("[indexnow] scheduled run outside the night window, skipped")
            return
        since = (now - timedelta(days=1)).strftime("%Y-%m-%d")
    for site in SITES:
        try:
            urls = pages(get(site + "sitemap.xml"), site, since)
        except Exception as exc:  # sitemap not reachable: nothing to send
            print(f"[indexnow] {site}: sitemap unavailable: {exc}")
            continue
        if not urls or not key or dry:
            print(f"[indexnow] {site}: {len(urls)} pages, not sent ({'nothing changed' if not urls else 'no key' if not key else 'dry run'})")
            continue
        try:
            published = get(f"{site}{key}.txt").strip() == key
        except Exception:
            published = False
        if not published:
            print(f"[indexnow] {site}: key file {key}.txt is not published, not sent")
            continue
        for engine in ENGINES:
            print(f"[indexnow] {site} -> {engine}: {len(urls)} pages, {send(engine, key, site, urls)}")


if __name__ == "__main__":
    main()
