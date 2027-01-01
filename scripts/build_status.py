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

import fetch_vpn

ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "status.json"
HISTORY = ROOT / "stats" / "history.json"
BADGES = ROOT / "assets" / "badges"
REPO = os.environ.get("GITHUB_REPOSITORY", "aviamastersgh/vpn-free-russia")

LISTS = {
    "all": "all_configs.txt",
    "tcp_reachable": "verified_configs.txt",
    "ru": "ru_configs.txt",
    "top100": "top100_configs.txt",
    "iran": "iran_configs.txt",
    "china": "china_configs.txt",
    "turkey": "turkey_configs.txt",
    "arab": "arab_configs.txt",
}

# Minimum sane sizes. Below this the run is treated as broken so the last
# good commit stays published (the workflow stops before committing).
# tcp_reachable is the old public name of the tested list, other sites read it.
MIN_COUNTS = {"all": 1000, "tcp_reachable": 50, "ru": 1, "top100": 20, "iran": 20, "china": 20, "turkey": 20, "arab": 20}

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


THEMES = {
    "light": dict(bg="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#59636e",
                  sbg="#fff8e1", sborder="#f0c36d", stext="#7a4b00"),
    "dark": dict(bg="#161b22", border="#30363d", text="#e6edf3", muted="#9198a1",
                 sbg="#2b2210", sborder="#7a5a1a", stext="#f5c451"),
}
FONT = "Segoe UI,Helvetica,Arial,sans-serif"


def fmt(n):
    return f"{n:,}".replace(",", "\u202f") if isinstance(n, int) else "—"


LOCALES = {
    # tz, time label, labels (pool, tcp, ru, updated), stars text, stars tail, rtl, digits
    "ru": ("Europe/Moscow", "МСК", ("все конфиги", "прошли проверку", "основной список (RU)", "последнее обновление"),
           "{n} звёзд на GitHub", "Поставьте звезду, чтобы не потерять проект", False, None),
    "en": ("UTC", "UTC", ("all configs", "passed a real test", "top list", "last update"),
           "{n} stars on GitHub", "Star it so you don't lose the project", False, None),
    "zh": ("Asia/Shanghai", "北京", ("节点总数", "通过真实测试", "中国列表", "最后更新"),
           "GitHub 上 {n} 颗星", "点 Star，以免找不到项目", False, None),
    "fa": ("Asia/Tehran", "تهران", ("کانفیگ در مجموعه", "تست واقعی موفق", "لیست ایران", "آخرین به‌روزرسانی"),
           "{n} ستاره در GitHub", "با ستاره، پروژه را گم نکنید", True, "۰۱۲۳۴۵۶۷۸۹"),
    "tr": ("Europe/Istanbul", "TSİ", ("havuzdaki yapılandırma", "gerçek testi geçti", "Türkiye listesi", "son güncelleme"),
           "GitHub'da {n} yıldız", "Yıldız ver, projeyi kaybetme", False, None),
    "ar": ("Asia/Riyadh", "مكة", ("إعداد في المجموعة", "اجتازت اختباراً فعلياً", "القائمة العربية", "آخر تحديث"),
           "{n} نجمة على GitHub", "أضف نجمة كي لا تفقد المشروع", True, None),
}


def localize_digits(text, digits):
    return text.translate(str.maketrans("0123456789", digits)) if digits else text


def stats_card(path, items, theme, rtl=False):
    """Quiet 4-column stats card: readable, but never louder than the CTA."""
    t = THEMES[theme]
    col, h = 180, 62
    w = col * len(items)
    if rtl:
        items = list(reversed(items))
    d = ' direction="rtl"' if rtl else ""
    cells = []
    for i, (value, label) in enumerate(items):
        x = i * col + col / 2
        sep = (f'<line x1="{i*col}" y1="14" x2="{i*col}" y2="{h-14}" stroke="{t['border']}"/>' if i else "")
        cells.append(f"""{sep}
<text x="{x}" y="30" text-anchor="middle"{d} fill="{t['text']}" font-family="{FONT}" font-size="17" font-weight="700">{escape(value)}</text>
<text x="{x}" y="48" text-anchor="middle"{d} fill="{t['muted']}" font-family="{FONT}" font-size="11.5">{escape(label)}</text>""")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(' · '.join(v+' '+l for v,l in items))}">
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{t['bg']}" stroke="{t['border']}"/>
{''.join(cells)}
</svg>
"""
    path.write_text(svg, encoding="utf-8")


def stars_pill(path, label, tail, theme, rtl=False):
    t = THEMES[theme]
    w, h = 540, 40
    star = f'<path transform="translate({w-24 if rtl else 24} 20) scale(.62)" d="M0 -15l4.6 9.4 10.4 1.5-7.5 7.3 1.8 10.3L0 8.6l-9.3 4.9 1.8-10.3-7.5-7.3 10.4-1.5z" fill="#f5a524"/>'
    if rtl:
        a = f'<text x="{w-42}" y="25" direction="rtl" text-anchor="start" fill="{t["stext"]}" font-family="{FONT}" font-size="14.5" font-weight="700">{escape(label)}</text>'
        b = f'<text x="18" y="25" direction="rtl" text-anchor="end" fill="{t["muted"]}" font-family="{FONT}" font-size="12.5">{escape(tail)}</text>'
    else:
        a = f'<text x="42" y="25" fill="{t["stext"]}" font-family="{FONT}" font-size="14.5" font-weight="700">{escape(label)}</text>'
        b = f'<text x="{w-18}" y="25" text-anchor="end" fill="{t["muted"]}" font-family="{FONT}" font-size="12.5">{escape(tail)}</text>'
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="20" fill="{t['sbg']}" stroke="{t['sborder']}" stroke-width="1.5"/>
{star}
{a}
{b}
</svg>
"""
    path.write_text(svg, encoding="utf-8")


def localized_cards(counts, stars, now):
    from zoneinfo import ZoneInfo
    for code, (tz, tzlabel, labels, s_label, s_tail, rtl, digits) in LOCALES.items():
        local = now.astimezone(ZoneInfo(tz))
        upd = localize_digits(local.strftime("%d.%m %H:%M") + " " + tzlabel, digits)
        # same order as everywhere: the list of this language → all → tested → updated
        own = {"en": "top100", "zh": "china", "fa": "iran", "tr": "turkey", "ar": "arab"}.get(code, "ru")
        order = ((own, 2), ("all", 0), ("tcp_reachable", 1))
        items = [(localize_digits(fmt(counts[k]), digits), labels[i]) for k, i in order] + [(upd, labels[3])]
        n = localize_digits(fmt(stars), digits) if stars is not None else "★"
        for theme in THEMES:
            stats_card(BADGES / f"stats-{code}-{theme}.svg", items, theme, rtl)
            stars_pill(BADGES / f"stars-{code}-{theme}.svg", s_label.format(n=n), s_tail, theme, rtl)


def update_history(counts, repo, now):
    """One point per UTC day (last run of the day wins), last 90 days. Starts empty – no back-filled data."""
    HISTORY.parent.mkdir(parents=True, exist_ok=True)
    try:
        hist = json.loads(HISTORY.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        hist = []
    day = now.strftime("%Y-%m-%d")
    point = {"date": day, **counts, "stars": repo.get("stars")}
    hist = [h for h in hist if h.get("date") != day] + [point]
    hist = sorted(hist, key=lambda h: h["date"])[-90:]
    HISTORY.write_text(json.dumps(hist, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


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
            "tcp_reachable": "An HTTPS page with a valid certificate was loaded through the server twice. Checked from GitHub "
                             "servers: speed, privacy and access from a given country or operator are not guaranteed.",
            "sample_limit": 500,
            "schedule": "every 2 hours via GitHub Actions (start time not guaranteed)",
        },
        "files": LISTS,
        "repo": github_repo_stats(previous),
    }
    STATUS.write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    update_history(counts, status["repo"], now)

    BADGES.mkdir(parents=True, exist_ok=True)
    stars = status["repo"].get("stars")
    forks = status["repo"].get("forks")
    badge("★ Stars", stars if stars is not None else "—", "#eab308", BADGES / "stars.svg")
    badge("Forks", forks if forks is not None else "—", "#3b82f6", BADGES / "forks.svg")

    localized_cards(counts, stars, now)
    fetch_vpn.update_readme(counts["all"], counts["tcp_reachable"], counts["ru"], now.strftime("%Y-%m-%d %H:%M UTC"))

    print(json.dumps({"counts": counts, "repo": status["repo"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
