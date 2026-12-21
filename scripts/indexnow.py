#!/usr/bin/env python3
"""Submit published site URLs to IndexNow (Bing, Yandex and others).

Runs after a successful Pages deploy. Off until site/config.json has
"indexnow_key". Scheduled runs submit at most once a day; manual and push
runs submit right away. --dry-run prints what would be sent.
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://aviamastersgh.github.io/vpn-free-russia/"


def main():
    dry = "--dry-run" in sys.argv
    key = json.loads((ROOT / "site" / "config.json").read_text(encoding="utf-8")).get("indexnow_key", "")
    event = os.environ.get("GITHUB_EVENT_NAME", "manual")
    if event == "schedule" and datetime.now(timezone.utc).hour >= 2:
        print("[indexnow] scheduled run outside the daily window, skipped")
        return
    try:
        with urllib.request.urlopen(SITE + "sitemap.xml", timeout=20) as r:
            urls = re.findall(r"<loc>([^<]+)</loc>", r.read().decode("utf-8"))
    except Exception as exc:  # sitemap not reachable yet: nothing to send
        print(f"[indexnow] sitemap unavailable: {exc}")
        return
    urls = [u for u in urls if u.startswith(SITE)][:10000]
    if not key or dry:
        print(f"[indexnow] dry run ({'no key' if not key else 'flag'}): {len(urls)} URLs")
        for u in urls[:5]:
            print("  ", u)
        return
    body = json.dumps({"host": "aviamastersgh.github.io", "key": key, "keyLocation": f"{SITE}{key}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            print(f"[indexnow] HTTP {r.status}, sent {len(urls)} URLs")
    except urllib.error.HTTPError as exc:
        print(f"[indexnow] HTTP {exc.code}: {exc.read()[:200]!r}")  # logged, deploy is not failed


if __name__ == "__main__":
    main()
