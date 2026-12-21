#!/usr/bin/env python3
"""Build status.json and local SVG badges from the published config lists.

One source of truth for README, site and badges. Run after fetch_vpn.py.
Stars/forks are read from the GitHub API (GITHUB_TOKEN if present); on any
error the previous values from status.json are kept, never invented.
"""

import json
import os
import re
import sys
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "status.json"
BADGES = ROOT / "assets" / "badges"
REPO = os.environ.get("GITHUB_REPOSITORY", "aviamastersgh/vpn-free-russia")

LISTS = {
    "all": "all_configs.txt",
    "tcp_reachable": "verified_configs.txt",
    "ru": "ru_configs.txt",
}

# Minimum sane sizes. Below this the run is treated as broken so the last
# good commit stays published (the workflow stops before committing).
MIN_COUNTS = {"all": 1000, "tcp_reachable": 50, "ru": 1}

PROTO_RE = re.compile(r"^([a-z0-9]+)://", re.I)


def read_configs(name):
    path = ROOT / name
    if not path.exists():
        return []
    seen, out = set(), []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "://" not in line:
            continue
        if line in seen:
            continue
        seen.add(line)
        out.append(line)
    return out


def protocols(lines):
    c = Counter()
    for line in lines:
        m = PROTO_RE.match(line)
        if m:
            p = m.group(1).lower()
            c["hysteria2" if p == "hy2" else p] += 1
    return dict(c.most_common())


def github_repo_stats(previous):
    url = f"https://api.github.com/repos/{REPO}"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               "User-Agent": "vpn-free-russia-status"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.load(r)
        return {"stars": int(data["stargazers_count"]), "forks": int(data["forks_count"])}
    except Exception as exc:  # network/API failure: keep last known values
        print(f"[WARN] GitHub API unavailable: {exc}", file=sys.stderr)
        return previous.get("repo", {"stars": None, "forks": None})


# ---------- badges (shields-like "for-the-badge", no external service) ----------

def _text_width(text, size):
    # Rough width for uppercase sans text; generous so nothing is clipped.
    wide = sum(1 for ch in text if ch.isupper() or ch.isdigit() or ord(ch) > 0x400)
    return int(len(text) * size * 0.62 + wide * size * 0.06) + 24


def badge(label, value, color, path, title=None):
    label, value = label.upper(), str(value).upper()
    lw, vw, h = _text_width(label, 11), _text_width(value, 11), 28
    w = lw + vw
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" role="img" aria-label="{escape(label)}: {escape(value)}">
<title>{escape(title or f"{label}: {value}")}</title>
<rect width="{lw}" height="{h}" fill="#555"/><rect x="{lw}" width="{vw}" height="{h}" fill="{color}"/>
<g fill="#fff" font-family="Verdana,DejaVu Sans,Geneva,sans-serif" font-size="11" letter-spacing="1" text-anchor="middle">
<text x="{lw / 2:.1f}" y="18.5">{escape(label)}</text>
<text x="{lw + vw / 2:.1f}" y="18.5" font-weight="bold">{escape(value)}</text>
</g></svg>
'''
    path.write_text(svg, encoding="utf-8")


def main():
    previous = {}
    if STATUS.exists():
        try:
            previous = json.loads(STATUS.read_text(encoding="utf-8"))
        except ValueError:
            previous = {}

    lists = {k: read_configs(v) for k, v in LISTS.items()}
    counts = {k: len(v) for k, v in lists.items()}

    broken = [k for k, n in counts.items() if n < MIN_COUNTS[k]]
    if broken and "--allow-small" not in sys.argv:
        print(f"[ERROR] suspiciously small lists: {broken} {counts}", file=sys.stderr)
        sys.exit(2)

    now = datetime.now(timezone.utc).replace(microsecond=0)
    checked_at = os.environ.get("CHECKED_AT") or now.isoformat().replace("+00:00", "Z")

    status = {
        "schema_version": 1,
        "generated_at": now.isoformat().replace("+00:00", "Z"),
        "last_successful_check_at": checked_at,
        "dataset_version": os.environ.get("GITHUB_SHA", "local")[:12],
        "counts": counts,
        "protocols": {"all": protocols(lists["all"]), "tcp_reachable": protocols(lists["tcp_reachable"])},
        "method": {
            "tcp_reachable": "TCP connect to host:port succeeded at check time; this does not prove the "
                             "VPN protocol works, nor speed, privacy or availability in every network.",
            "sample_limit": 500,
            "schedule": "every 2 hours via GitHub Actions (start time not guaranteed)",
        },
        "files": LISTS,
        "repo": github_repo_stats(previous),
    }
    STATUS.write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    BADGES.mkdir(parents=True, exist_ok=True)
    stamp = now.strftime("%Y-%m-%d %H:%M UTC")
    badge("Все конфиги", counts["all"], "#4C8BF5", BADGES / "all-ru.svg")
    badge("Проверенные", counts["tcp_reachable"], "#2ea44f", BADGES / "verified-ru.svg",
          "Прошли TCP-проверку на момент обновления")
    badge("RU обход", counts["ru"], "#2ea44f", BADGES / "ru-ru.svg")
    badge("Обновлено", stamp, "#f97316", BADGES / "updated-ru.svg")
    badge("All configs", counts["all"], "#4C8BF5", BADGES / "all-en.svg")
    badge("TCP-checked", counts["tcp_reachable"], "#2ea44f", BADGES / "verified-en.svg")
    badge("Updated", stamp, "#f97316", BADGES / "updated-en.svg")
    stars = status["repo"].get("stars")
    forks = status["repo"].get("forks")
    badge("★ Stars", stars if stars is not None else "—", "#eab308", BADGES / "stars.svg")
    badge("Forks", forks if forks is not None else "—", "#3b82f6", BADGES / "forks.svg")

    print(json.dumps({"counts": counts, "repo": status["repo"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
