#!/usr/bin/env python3
"""Build the static GitHub Pages site into _site/.

Pages: one landing per language (/ , /en/, /zh/, /fa/, /tr/, /ar/), guides
generated from docs/*.md (/guides/<slug>/), statistics, methodology, 404,
sitemap.xml and robots.txt. Numbers come from status.json of the same commit,
so README, badges and site always describe one dataset.
"""
import html
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import markdown

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from site_content import CLIENTS, DEEPLINKS, IMPORT_APPS, IMPORT_TEXT, LANGS, PARTNER, STAR_TEXT, STORE  # noqa: E402

SRC, OUT = ROOT / "site", ROOT / "_site"
SITE = "https://aviamastersgh.github.io/vpn-free-russia/"
GH = "https://github.com/aviamastersgh/vpn-free-russia"
RAW = "https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/"
FILES = {"verified": "verified_configs.txt", "ru": "ru_configs.txt", "all": "all_configs.txt"}
MIRRORS = ["https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/{file}",
           "https://raw.githack.com/aviamastersgh/vpn-free-russia/main/{file}"]
E = html.escape
try:
    CFG = json.loads((ROOT / "site" / "config.json").read_text(encoding="utf-8"))
except (OSError, ValueError):
    CFG = {}

ICON = {
    "copy": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>',
    "copy-lg": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>',
    "file": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/></svg>',
    "ext": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>',
    "check": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/></svg>',
    "plus": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
    "download": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11m0 0-4-4m4 4 4-4M5 20h14"/></svg>',
    "chev": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>',
    "menu": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "search": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "star": '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2.8 2.8 5.7 6.3.9-4.6 4.4 1.1 6.3L12 17.1l-5.6 3 1.1-6.3L2.9 9.4l6.3-.9z"/></svg>',
    "star-lg": '<svg width="40" height="40" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2.8 2.8 5.7 6.3.9-4.6 4.4 1.1 6.3L12 17.1l-5.6 3 1.1-6.3L2.9 9.4l6.3-.9z"/></svg>',
    "tg": '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.4 4.3 2.9 11.4c-1.3.5-1.2 1.2-.2 1.5l4.7 1.5 1.8 5.6c.2.6.4.8.9.8.4 0 .6-.2.9-.5l2.3-2.2 4.8 3.5c.9.5 1.5.2 1.7-.8l3.1-14.6c.3-1.3-.5-1.9-1.5-1.4zM9.2 14.1l8.6-5.4c.4-.3.8-.1.5.2l-7.1 6.4-.3 3.1z"/></svg>',
    "shield": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m9 12 2 2 4-4" stroke-linecap="round"/></svg>',
    "github": '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.5-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.4-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5 0-1.1.4-2 1-2.7-.1-.3-.4-1.3.1-2.7 0 0 .8-.3 2.8 1a9.6 9.6 0 0 1 5 0c1.9-1.3 2.8-1 2.8-1 .5 1.4.2 2.4.1 2.7.6.7 1 1.6 1 2.7 0 3.9-2.4 4.7-4.6 5 .4.3.7.9.7 1.9V21c0 .3.2.6.7.5A10 10 0 0 0 12 2z"/></svg>',
}
LOGO = '<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><rect width="28" height="28" rx="8" fill="#2862FF"/><path d="M8 9l6 11 6-11" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

MONTHS = {
    "ru": "января февраля марта апреля мая июня июля августа сентября октября ноября декабря".split(),
    "en": "January February March April May June July August September October November December".split(),
}
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def read_configs(name):
    path = ROOT / name
    if not path.exists():
        return []
    seen, out = set(), []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if line and not line.startswith("#") and "://" in line and line not in seen:
            seen.add(line)
            out.append(line)
    return out


def fmt_num(n, lang):
    s = f"{n:,}".replace(",", "\u202f" if lang in ("ru", "fa", "tr") else ",")
    return s.translate(FA_DIGITS) if lang == "fa" else s


def fmt_dt(iso, lang):
    d = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(ZoneInfo(LANGS[lang]["tz"]))
    if lang in MONTHS:
        date = f"{d.day} {MONTHS[lang][d.month - 1]}" if lang == "ru" else f"{d.day} {MONTHS[lang][d.month - 1]}"
    else:
        date = d.strftime("%d.%m.%Y")
    t = d.strftime("%H:%M")
    if lang == "fa":
        date, t = date.translate(FA_DIGITS), t.translate(FA_DIGITS)
    return date, t


def lang_prefix(lang):
    return "" if lang == "ru" else f"{lang}/"


# ---------------------------------------------------------------- layout

def verify_meta():
    out = ""
    for key, name in (("google_site_verification", "google-site-verification"), ("yandex_verification", "yandex-verification"), ("bing_msvalidate", "msvalidate.01")):
        if CFG.get(key):
            out += f'<meta name="{name}" content="{E(CFG[key])}">\n'
    return out


def counter():
    code = CFG.get("goatcounter")
    if not code:
        return ""
    # cookie-free counter; events: copy, trial, star (no URLs or keys are sent)
    return (f'<script data-goatcounter="https://{E(code)}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>')


def page(lang, path, title, desc, body, depth, *, alternates=None, jsonld=None, nav_home=True, data=None, noindex=False):
    t = LANGS[lang]
    up = "../" * depth
    home = up + lang_prefix(lang)
    canonical = SITE + path
    alt = ""
    for code, p in (alternates or {}).items():
        alt += f'<link rel="alternate" hreflang="{code}" href="{SITE + p}">\n'
    if alternates and "ru" in alternates:
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE + alternates["ru"]}">\n'
    nav = "".join(f'<a href="{home}#{k}">{E(v)}</a>' for k, v in t["nav"])
    langs = "".join(
        f'<a href="{up + lang_prefix(c)}" lang="{c}"{" aria-current=\"true\"" if c == lang else ""}>{E(LANGS[c]["name"])}</a>' for c in LANGS)
    if lang == "ru":
        top_cta = f'<a class="btn btn-black btn-sm" href="{PARTNER}" rel="noopener" data-ev="trial-header">{ICON["tg"]}<span class="btn-label">{E(t["trial_btn"])}</span></a>'
    else:
        top_cta = f'<a class="btn btn-primary btn-sm" href="{home}#sub">{ICON["copy"]}<span class="btn-label">{E(t["copy"])}</span></a>'
    site_js = {
        "copied": t["copied"], "copiedShort": t["copied_short"], "copiedKey": t["copied_short"], "copyShort": t["copy_short"],
        "copyIcon": ICON["copy"], "found": t["found"], "prev": t["prev"], "next": t["next"], "protoAll": t["proto_all"],
        "empty": t["empty"], "loading": t["loading"], "loadError": t["load_error"], "base": up, "version": DATA_VERSION,
        "lists": {k: RAW + v for k, v in FILES.items()}, "files": FILES, **(data or {}),
    }
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{canonical}">
{alt}<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}assets/og.png">
<meta property="og:locale" content="{lang}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F5F7FB">
{verify_meta() if path == lang_prefix(lang) else ''}<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{up}assets/fonts/onest-{'cyrillic' if lang == 'ru' else 'latin'}-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/site.css?v={VERSION}">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{ld}
</head>
<body>
<a class="sr" href="#main">{E(t['crumbs_home'])}</a>
<header class="top"><div class="wrap">
<a class="logo" href="{home}">{LOGO}<span>vpn-free-russia</span></a>
<nav class="nav" aria-label="{E(t['crumbs_home'])}">{nav}</nav>
<div class="top-actions">{top_cta}
<button class="menu-btn" id="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="sheet">{ICON['menu']}</button></div>
</div></header>
<div class="sheet" id="sheet"><div class="sheet-bg"></div>
<div class="sheet-panel" role="dialog" aria-label="Menu">
{''.join(f'<a href="{home}#{k}">{E(v)}</a>' for k, v in t['nav'])}
<hr>
<div class="sheet-label">{E(t['menu_lang'])}</div>
<div class="langs">{langs}</div>
<hr>
<button class="row" id="theme-toggle" type="button" role="switch" aria-checked="false">{E(t['menu_theme'])}<span class="switch" aria-hidden="true"></span></button>
<div class="sheet-bottom">
<a href="{GH}" rel="noopener">{E(t['menu_github'])} {ICON['github']}</a>
<a class="btn btn-ghost btn-block" href="{STAR_URL}" rel="noopener">{ICON['star']} {E(t['star_btn'])}</a>
</div></div></div>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<p>{E(t['footer'])}</p>
<nav><a href="{up}{lang_prefix('ru' if lang == 'ru' else 'en')}statistics/">{E(t['stats_link'])}</a><a href="{up}{lang_prefix('ru' if lang == 'ru' else 'en')}methodology/">{E(t['method_link'])}</a><a href="{up}guides/">{E(t['guides_h'])}</a><a href="{GH}" rel="noopener">GitHub</a></nav>
</div></footer>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>window.SITE={json.dumps(site_js, ensure_ascii=False)};</script>
<script src="{up}assets/app.js?v={VERSION}" defer></script>
{counter()}
</body>
</html>
"""


# ---------------------------------------------------------------- landing

def landing(lang, status, guides):
    t = LANGS[lang]
    c = status["counts"]
    date, time = fmt_dt(status["last_successful_check_at"], lang)
    fresh = t["fresh"].format(date=date, time=time, tz=t["tzname"], n=fmt_num(c["tcp_reachable"], lang))
    tabs = "".join(
        f'<button type="button" role="tab" data-key="{k}" data-hint="{E(h)}" aria-selected="{str(i == 0).lower()}">{E(n)}</button>'
        for i, (k, n, h) in enumerate(t["tabs"]))
    mirrors = "".join(
        f'<li data-mirror="{m}"><code>{E(m.format(file=FILES[t["tabs"][0][0]]))}</code>'
        f'<button class="copy" type="button" data-copy="{E(m.format(file=FILES[t["tabs"][0][0]]))}">{ICON["copy"]}<span class="label">{E(t["copy_short"])}</span></button></li>'
        for m in MIRRORS)
    trial = ""
    if lang == "ru":
        trial = f"""<div class="card trial">
<div class="trial-icon">{ICON['shield']}</div>
<div><h3>{E(t['trial_h'])}</h3><p>{E(t['trial_p'])}</p></div>
<a class="btn btn-black" href="{PARTNER}" rel="noopener" data-ev="trial-hero">{ICON['tg']} {E(t['trial_btn'])}</a>
</div>"""
    steps = "".join(
        f'<div class="card step"><div class="step-n">{i}</div><h3>{E(h)}</h3><p>{E(p)}</p></div>'
        for i, (h, p) in enumerate(t["steps"], 1))
    dev_tabs = "".join(
        f'<button type="button" role="tab" data-key="{k}" aria-selected="{str(i == 0).lower()}">{E(n)}</button>'
        for i, (k, n) in enumerate(t["devices"]))
    dev_lists = "".join(
        f'<div class="client-list" data-dev="{k}"{"" if i == 0 else " hidden"}>'
        + "".join(f'<a class="client" href="{u}" rel="noopener">{E(n)}<span>{ICON["ext"]}</span></a>' for n, u in CLIENTS[k])
        + "</div>" for i, (k, _) in enumerate(t["devices"]))
    list_tabs = "".join(
        f'<button type="button" role="tab" data-key="{k}" aria-selected="{str(i == 0).lower()}">{E(n)}</button>'
        for i, (k, n, _) in enumerate(t["tabs"]))
    guide_block = ""
    g = [x for x in guides if x["lang"] == ("ru" if lang == "ru" else "en")][:9]
    if g:
        items = "".join(f'<a class="card guide" href="guides/{x["slug"]}/">{E(x["title"])}{ICON["chev"]}</a>' for x in g)
        if lang != "ru":
            items = items.replace('href="guides/', 'href="../guides/')
        guide_block = f"""<section id="guides"><div class="wrap">
<div class="sec-head"><h2>{E(t['guides_h'])}</h2><a class="btn btn-ghost btn-sm" href="{'' if lang == 'ru' else '../'}guides/">{E(t['guides_more'])}</a></div>
<div class="guide-list">{items}</div></div></section>"""
    stars = status.get("repo", {}).get("stars")
    fx = []
    for i, (h, sub) in enumerate(t["facts"]):
        if "{stars}" in h and stars is None:
            continue
        h = h.format(pool=fmt_num(c["all"], lang), stars=fmt_num(stars, lang) if stars is not None else "")
        fx.append(f'<li>{ICON["check"]}<span>{E(h)}<small>{E(sub)}</small></span></li>')
    facts = "".join(fx)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{linkify(a, t['copy_short'])}</p></details>" for q, a in t["faq"])
    body = f"""<div class="hero" id="sub"><div class="wrap">
<div class="hero-text">
<h1>{E(t['h1'])}</h1>
<p class="lead">{E(t['lead'])}</p>
<ul class="facts">{facts}</ul>
</div>
<div>
<div class="card sub">
<div class="seg" id="sub-seg" role="tablist">{tabs}</div>
<p class="seg-hint" id="sub-hint">{E(t['tabs'][0][2])}</p>
<div class="url" id="sub-url">{RAW + FILES[t['tabs'][0][0]]}</div>
<div class="sub-row">
<button class="btn btn-primary btn-lg" type="button" data-copy-from="#sub-url" data-toast="{E(t['copied'])}" data-done="{E(t['copied'])}" data-ev="copy-subscription">{ICON['copy-lg']}<span class="label">{E(t['copy'])}</span></button>
<a class="btn btn-ghost btn-lg" href="import/?auto=1&list=ru" data-ev="open-import">{ICON['plus']} {E(IMPORT_TEXT[lang]['h'].split(' ')[0] if False else t['import_btn'])}</a>
</div>
<details class="mirrors"><summary>{E(t['open_raw'])} · jsDelivr · githack</summary><ul><li data-file><a id="sub-open" href="{RAW + FILES[t['tabs'][0][0]]}" rel="noopener">{E(t['open_raw'])}</a></li>{mirrors}</ul></details>
<p class="fresh"><span class="dot"></span><span>{E(fresh)}</span></p>
</div>
{trial}
</div>
</div></div>

<section id="connect"><div class="wrap">
<div class="sec-head"><h2>{E(t['steps_h'])}</h2></div>
<div class="grid-3">{steps}</div>
<div class="card clients">
<div class="seg seg-4" id="dev-seg" role="tablist">{dev_tabs}</div>
{dev_lists}
<p class="note">{E(t['clients_note'])}</p>
</div>
</div></section>

<section id="servers"><div class="wrap">
<div class="sec-head"><div><h2>{E(t['servers_h'])}</h2><p>{E(t['servers_p'])}</p></div></div>
<div class="card servers" id="servers-box">
<div class="servers-start"><button class="btn btn-primary" id="servers-load" type="button">{E(t['servers_btn'])}</button></div>
<div class="servers-body" hidden>
<div class="servers-tools">
<div class="seg" id="servers-seg" role="tablist" style="min-width:min(100%,360px)">{list_tabs}</div>
<label class="search"><span class="sr">{E(t['search'])}</span>{ICON['search']}<input type="search" placeholder="{E(t['search'])}" autocomplete="off"></label>
</div>
<div class="servers-tools" style="padding-top:0;border-bottom:1px solid var(--line)"><div class="chips"></div></div>
<div class="table-wrap" hidden><table><thead><tr><th>{E(t['th'][0])}</th><th>{E(t['th'][1])}</th><th>{E(t['th'][2])}</th><th></th></tr></thead><tbody></tbody></table></div>
<div class="servers-empty">{E(t['loading'])}</div>
<div class="servers-foot"><span class="count"></span><div class="pager"></div></div>
</div>
</div>
</div></section>

{guide_block}

<section id="faq"><div class="wrap">
<div class="sec-head"><h2>{E(t['faq_h'])}</h2></div>
<div class="faq">{faq}</div>
</div></section>

<section><div class="wrap">
<div class="card star">
<div class="star-l">{ICON['star-lg']}<div><h3>{E(t['star_h'])}</h3><p>{E(t['star_p'])}</p></div></div>
<a class="btn btn-ghost" href="{STAR_URL}" rel="noopener" data-ev="star">{ICON['star']} {E(t['star_btn'])}</a>
</div>
</div></section>
"""
    jsonld = {"@context": "https://schema.org", "@type": "WebSite", "name": "vpn-free-russia", "url": SITE + lang_prefix(lang),
              "inLanguage": lang, "description": t["description"]}
    return body, jsonld


# ---------------------------------------------------------------- one-tap import

def import_page(lang):
    t, it = LANGS[lang], IMPORT_TEXT[lang]
    path = f"{lang_prefix(lang)}import/"
    depth = path.count("/")
    tabs = "".join(
        f'<button type="button" role="tab" data-key="{k}" data-hint="{E(h)}" aria-selected="{str(i == 0).lower()}">{E(n)}</button>'
        for i, (k, n, h) in enumerate(t["tabs"]))
    dev_tabs = "".join(f'<button type="button" role="tab" data-key="{k}" aria-selected="{str(i == 0).lower()}">{E(n)}</button>'
                       for i, (k, n) in enumerate(t["devices"]))
    lists = ""
    for i, (dev, _) in enumerate(t["devices"]):
        rows = "".join(
            f'<div class="imp-row"><a class="btn btn-primary imp-btn" data-app="{app}" data-ev="import-{app.lower()}" href="#">{ICON["copy-lg"].replace("copy", "add") if False else ICON["plus"]} {E(it["add"].format(app=app))}</a>'
            f'<a class="btn btn-ghost imp-get" href="{STORE[(app, dev)]}" rel="noopener" aria-label="{E(it["get"])} {app}" title="{E(it["get"])} {app}">{ICON["download"]}</a></div>'
            for app in IMPORT_APPS[dev])
        lists += f'<div class="imp-list" data-dev="{dev}"{"" if i == 0 else " hidden"}>{rows}</div>'
    body = f"""<div class="wrap" style="padding:32px 0 64px;max-width:720px">
<h1 style="font-size:clamp(28px,4vw,40px)">{E(it['h'])}</h1>
<p class="lead" style="margin:12px 0 24px">{E(it['p'])}</p>
<p class="auto-status" id="auto-status" hidden data-trying="{E(it['trying'])}" data-notfound="{E(it['notfound'])}"></p>
<div class="card sub">
<div class="seg" id="sub-seg" role="tablist">{tabs}</div>
<p class="seg-hint" id="sub-hint">{E(t['tabs'][0][2])}</p>
<div class="seg seg-4" id="dev-seg" role="tablist">{dev_tabs}</div>
{lists}
<p class="note">{E(it['miss'])}</p>
</div>
<div class="card sub" style="margin-top:16px">
<p>{E(it['other'])}</p>
<div class="url" id="sub-url">{RAW + FILES[t['tabs'][0][0]]}</div>
<div class="sub-row"><button class="btn btn-ghost" type="button" data-copy-from="#sub-url" data-toast="{E(t['copied'])}" data-ev="copy-import-page">{ICON['copy']}<span class="label">{E(t['copy'])}</span></button>
<a class="btn btn-ghost" id="sub-open" href="{RAW + FILES[t['tabs'][0][0]]}" rel="noopener">{ICON['file']} {E(t['open_raw'])}</a></div>
</div>
</div>"""
    return path, page(lang, path, f"{it['title']} – vpn-free-russia", it["desc"], body, depth,
                      alternates={c: f"{lang_prefix(c)}import/" for c in LANGS}, data={"deeplinks": DEEPLINKS, "subName": "vpn-free-russia",
                            "autoChain": {"android": ["Happ", "INCY", "Hiddify", "v2rayNG"], "ios": ["Happ"]}})


# ---------------------------------------------------------------- star

STAR_URL = "https://github.com/login?return_to=%2Faviamastersgh%2Fvpn-free-russia"


def star_page(lang):
    st = STAR_TEXT[lang]
    path = f"{lang_prefix(lang)}star/"
    steps = "".join(f'<div class="card step"><div class="step-n">{i}</div><h3>{E(h)}</h3><p>{E(p)}</p></div>'
                    for i, (h, p) in enumerate(st["steps"], 1))
    stars = STATUS.get("repo", {}).get("stars")
    count = f'<span class="gh-count">{fmt_num(stars, lang)}</span>' if stars is not None else ""
    body = f"""<div class="wrap" style="padding:32px 0 64px;max-width:880px">
<h1 style="font-size:clamp(28px,4vw,40px)">{E(st['h'])}</h1>
<p class="lead" style="margin:12px 0 24px">{E(st['p'])}</p>
<div class="card gh-demo" aria-hidden="true"><span class="gh-repo">aviamastersgh / <b>vpn-free-russia</b></span>
<span class="gh-btns"><span class="gh-btn">Fork</span><span class="gh-btn gh-star">{ICON['star']} Star{count}</span></span></div>
<div class="grid-3" style="margin:16px 0">{steps}</div>
<a class="btn btn-primary btn-lg" href="{STAR_URL}" rel="noopener" data-ev="star-open">{ICON['github']} {E(st['btn'])}</a>
<p class="note" style="margin-top:16px">{E(st['why'])}</p>
</div>"""
    return path, page(lang, path, f"{st['title']} – vpn-free-russia", st["desc"], body, path.count("/"),
                      alternates={c: f"{lang_prefix(c)}star/" for c in LANGS})


# ---------------------------------------------------------------- guides

def load_guides():
    out = []
    for f in sorted([*ROOT.glob("docs/*.md"), *ROOT.glob("docs/seo/*.md")]):
        if f.name == "README.md":
            continue
        text = f.read_text(encoding="utf-8")
        text = re.sub(r"<!-- NAV:START -->.*?<!-- NAV:END -->", "", text, flags=re.S)
        text = re.sub(r"<!-- CTA:START -->.*?<!-- CTA:END -->", "", text, flags=re.S)
        text = re.sub(r"\n---\s*\n*$", "\n", text.strip()) + "\n"
        m = re.search(r"^# (.+)$", text, re.M)
        title = m.group(1).strip() if m else f.stem
        lang = "ru" if len(re.findall("[а-яА-Я]", text)) > 5 else "en"
        slug = f.stem if f.parent.name == "docs" else f"{f.stem}"
        first_p = next((p.strip() for p in text.split("\n\n") if p.strip() and not p.lstrip().startswith(("#", "<", "|", "-", "`", ">"))), title)
        desc = re.sub(r"[*_`\[\]]|\(http[^)]*\)", "", first_p)[:155]
        out.append(dict(src=f, slug=slug, title=title, lang=lang, md=text, desc=desc))
    return out


def icon_copy(url, label):
    return f'<button class="copy icon" type="button" data-copy="{url}" aria-label="{E(label)}" title="{E(label)}">{ICON["copy"]}</button>'


def linkify(text, label):
    """Escape plain text, then turn bare URLs into code + icon copy button."""
    out = E(text)
    return re.sub(r"(https?://[^\s<]+[^\s<.,;:)])", lambda m: f"<code>{m.group(1)}</code>{icon_copy(m.group(1), label)}", out)


def md_to_html(md_text, slugs, copy_label="Copy"):
    def link(m):
        target = m.group(2)
        stem = Path(target.split("#")[0]).stem
        if target.endswith(".md") or ".md#" in target:
            if stem in slugs:
                return f"[{m.group(1)}](../{stem}/)"
            if stem.startswith("README"):
                return f"[{m.group(1)}]({GH}#readme)"
            return f"[{m.group(1)}]({GH}/blob/main/docs/{target})"
        return m.group(0)
    md_text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, md_text)
    md_text = re.sub(r"<img[^>]*>", "", md_text)
    out = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists"])
    def urlblock(m):
        u = m.group(1)
        return (f'<div class="url">{u}</div><p><button class="copy" type="button" data-copy="{u}">{ICON["copy"]}'
                f'<span class="label">{copy_label}</span></button></p>')
    out = re.sub(r"<p><code>(https?://[^<\s]+)</code></p>", urlblock, out)
    # every other URL in code (inline or in a block) gets an icon copy button
    out = re.sub(r"<pre><code(?: class=\"[^\"]*\")?>(https?://[^<\s]+)\s*</code></pre>", urlblock, out)
    return re.sub(r"(?<!<div class=\"url\">)<code>(https?://[^<\s]+)</code>", lambda m: m.group(0) + icon_copy(m.group(1), copy_label), out)


def guide_page(g, slugs):
    t = LANGS[g["lang"]]
    content = md_to_html(g["md"], slugs, LANGS[g["lang"]]["copy_short"])
    home = "../../" + lang_prefix(g["lang"])
    aside = f"""<aside class="aside">
<div class="card"><h3>{E(t['h1'])}</h3><p>{E(t['tabs'][0][2])}</p>
<div class="url" id="sub-url">{RAW + FILES[t['tabs'][0][0]]}</div>
<button class="btn btn-primary btn-block" type="button" data-copy-from="#sub-url" data-toast="{E(t['copied'])}">{ICON['copy']}<span class="label">{E(t['copy'])}</span></button>
</div>
{f'<div class="card"><h3>{E(t["trial_h"])}</h3><p>{E(t["trial_p"])}</p><a class="btn btn-black btn-block" href="{PARTNER}" rel="noopener" data-ev="trial-guide">{ICON["tg"]} {E(t["trial_btn"])}</a></div>' if g['lang'] == 'ru' else ''}
<div class="card"><a class="btn btn-ghost btn-block" href="{STAR_URL}" rel="noopener">{ICON['star']} {E(t['star_btn'])}</a></div>
</aside>"""
    body = f"""<div class="wrap">
<nav class="crumbs" aria-label="breadcrumbs"><a href="{home}">{E(t['crumbs_home'])}</a><span>/</span><a href="../">{E(t['guides_h'])}</a><span>/</span><span>{E(g['title'])}</span></nav>
<div class="article"><article class="prose">{content}</article>{aside}</div>
</div>"""
    path = f"guides/{g['slug']}/"
    jsonld = {"@context": "https://schema.org", "@graph": [
        {"@type": "TechArticle", "headline": g["title"], "inLanguage": g["lang"], "url": SITE + path,
         "isPartOf": {"@type": "WebSite", "name": "vpn-free-russia", "url": SITE}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["crumbs_home"], "item": SITE + lang_prefix(g["lang"])},
            {"@type": "ListItem", "position": 2, "name": t["guides_h"], "item": SITE + "guides/"},
            {"@type": "ListItem", "position": 3, "name": g["title"], "item": SITE + path}]}]}
    title = f"{g['title']} – vpn-free-russia"
    return path, page(g["lang"], path, title, g["desc"], body, 2, jsonld=jsonld)


def guides_index(guides):
    t = LANGS["ru"]
    blocks = ""
    for lang in ("ru", "en"):
        items = "".join(f'<a class="card guide" href="{x["slug"]}/">{E(x["title"])}{ICON["chev"]}</a>' for x in guides if x["lang"] == lang)
        if items:
            blocks += f'<h2 style="margin:32px 0 16px">{"Инструкции на русском" if lang == "ru" else "Guides in English"}</h2><div class="guide-list">{items}</div>'
    body = f"""<div class="wrap" style="padding:32px 0 64px">
<nav class="crumbs" aria-label="breadcrumbs" style="padding-top:0"><a href="../">{E(t['crumbs_home'])}</a><span>/</span><span>{E(t['guides_h'])}</span></nav>
<h1 style="margin-top:16px">{E(t['guides_h'])}</h1>{blocks}</div>"""
    return page("ru", "guides/", "Инструкции по подключению VPN – v2rayNG, Hiddify, Karing, iPhone, Windows",
                "Пошаговые инструкции: как добавить VPN-подписку в v2rayNG, Hiddify, Karing, NekoBox, Streisand и v2rayN на Android, iPhone, Windows и macOS.",
                body, 1)


# ---------------------------------------------------------------- stats & methodology

def stats_page(lang, status):
    t = LANGS[lang]
    c = status["counts"]
    date, time = fmt_dt(status["last_successful_check_at"], lang)
    names = {k: n for k, n, _ in t["tabs"]}
    rows = "".join(f'<tr><td>{E(names[k])}</td><td class="num">{fmt_num(c[key], lang)}</td></tr>'
                   for k, key in (("verified", "tcp_reachable"), ("ru", "ru"), ("all", "all")))
    protos = status["protocols"]["tcp_reachable"]
    mx = max(protos.values() or [1])
    prow = "".join(f'<tr><td><span class="tag">{E(p)}</span></td><td class="num">{fmt_num(n, lang)}</td>'
                   f'<td class="bar-cell"><div class="bar" style="width:{n / mx * 100:.0f}%"></div></td></tr>' for p, n in protos.items())
    up = "../" * (1 if lang == "ru" else 2)
    try:
        hist = json.loads((ROOT / "stats" / "history.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        hist = []
    def avg(days, key):
        pts = hist[-days:]
        return fmt_num(round(sum(p[key] for p in pts) / len(pts)), lang) if len(pts) >= days else None
    nd = "Нет данных" if lang == "ru" else "No data"
    hrows = "".join(f'<tr><td>{E(lbl)}</td>' + "".join(f'<td class="num">{avg(d, k) or nd}</td>' for k in ("tcp_reachable", "ru", "all")) + "</tr>"
                    for d, lbl in ((7, "7"), (30, "30"), (90, "90")))
    hrows_days = "".join(f'<tr><td>{E(p["date"])}</td><td class="num">{fmt_num(p["tcp_reachable"], lang)}</td><td class="num">{fmt_num(p["ru"], lang)}</td><td class="num">{fmt_num(p["all"], lang)}</td></tr>'
                         for p in reversed(hist[-14:]))
    hh = ("Среднее за период, дней" if lang == "ru" else "Average over period, days")
    hd = ("По дням" if lang == "ru" else "By day")
    hnote = ("История собирается с 21 декабря 2026 года, одна точка в сутки." if lang == "ru" else "History is collected since 21 December 2026, one point per day.")
    cols = "".join(f"<th>{E(names[k])}</th>" for k in ("verified", "ru", "all"))
    history = f"""<h2>{E(hh)}</h2><div class="table-wrap"><table class="stat-table"><thead><tr><th></th>{cols}</tr></thead><tbody>{hrows}</tbody></table></div>
<h2>{E(hd)}</h2><div class="table-wrap"><table class="stat-table"><thead><tr><th></th>{cols}</tr></thead><tbody>{hrows_days}</tbody></table></div><p class="note">{E(hnote)}</p>"""
    body = f"""<div class="wrap"><div class="article" style="grid-template-columns:1fr">
<article class="prose">
<h1>{E(t['stats_h'])}</h1>
<p class="fresh"><span class="dot"></span><span>{E(t['fresh'].format(date=date, time=time, tz=t['tzname'], n=fmt_num(c['tcp_reachable'], lang)))}</span></p>
<div class="table-wrap"><table class="stat-table"><thead><tr><th>{E(t['stats_cols'][0])}</th><th>{E(t['stats_cols'][1])}</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>{E(t['proto_h'])}</h2>
<div class="table-wrap"><table class="stat-table"><tbody>{prow}</tbody></table></div>
{history}
<p><a href="{up}status.json">status.json</a> · <a href="{up}{lang_prefix(lang)}methodology/">{E(t['method_link'])}</a></p>
</article></div></div>"""
    path = f"{lang_prefix(lang)}statistics/"
    return path, page(lang, path, f"{t['stats_title']} – vpn-free-russia", t["stats_desc"], body, path.count("/"),
                      alternates={"ru": "statistics/", "en": "en/statistics/"})


def method_page(lang):
    t = LANGS[lang]
    paras = "".join(f"<p>{E(p)}</p>" for p in t["method_body"])
    sources = ["barry-far/V2ray-Configs", "mahdibland/V2RayAggregator", "igareck/vpn-configs-for-russia", "Pawdroid/Free-servers",
               "peasoft/NoMoreWalls", "freefq/free", "ermaozi/get_subscribe", "aiboboxx/v2rayfree"]
    src = "".join(f'<li><a href="https://github.com/{s}" rel="noopener">{s}</a></li>' for s in sources)
    body = f"""<div class="wrap"><div class="article" style="grid-template-columns:1fr">
<article class="prose"><h1>{E(t['method_h'])}</h1>{paras}<h2>{E(t['sources_h'])}</h2><ul>{src}</ul></article></div></div>"""
    path = f"{lang_prefix(lang)}methodology/"
    return path, page(lang, path, f"{t['method_title']} – vpn-free-russia", t["method_desc"], body, path.count("/"),
                      alternates={"ru": "methodology/", "en": "en/methodology/"})


# ---------------------------------------------------------------- build

def write(path, content):
    target = OUT / path / "index.html" if path.endswith("/") or path == "" else OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def main():
    global VERSION
    status = json.loads((ROOT / "status.json").read_text(encoding="utf-8"))
    import hashlib
    h = hashlib.sha1()
    for f in sorted((SRC / "assets").glob("*.*")):
        h.update(f.read_bytes())
    global DATA_VERSION
    DATA_VERSION = status.get("last_successful_check_at", "local").replace(":", "")
    # cache-busting follows the code of site.css / app.js, not the dataset
    VERSION = h.hexdigest()[:10]
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(SRC / "assets", OUT / "assets")
    shutil.copy(ROOT / "status.json", OUT / "status.json")
    if (ROOT / "assets").exists():
        shutil.copytree(ROOT / "assets", OUT / "assets", dirs_exist_ok=True)
    (OUT / ".nojekyll").touch()
    for f in (SRC / "verify").glob("*"):
        if f.name != "README.txt":
            shutil.copy(f, OUT / f.name)
    if CFG.get("indexnow_key"):
        (OUT / f"{CFG['indexnow_key']}.txt").write_text(CFG["indexnow_key"], encoding="utf-8")
    shutil.copytree(ROOT / "stats", OUT / "stats", dirs_exist_ok=True) if (ROOT / "stats").exists() else None
    for name in ("llms.txt", "llms-full.txt"):
        if (ROOT / name).exists():
            shutil.copy(ROOT / name, OUT / name)

    data = OUT / "data"
    data.mkdir()
    lists = {k: read_configs(v) for k, v in FILES.items()}
    for k, v in lists.items():
        (data / f"{k}.json").write_text(json.dumps(v, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    # legacy file kept for old clients of the site
    (OUT / "configs.json").write_text(json.dumps({"updated": status["last_successful_check_at"], "verified": lists["verified"],
                                                  "all": lists["all"]}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    guides = load_guides()
    slugs = {g["slug"] for g in guides}
    pages = []
    alternates = {c: lang_prefix(c) for c in LANGS}
    for lang in LANGS:
        body, ld = landing(lang, status, guides)
        p = lang_prefix(lang)
        write(p, page(lang, p, LANGS[lang]["title"], LANGS[lang]["description"], body, p.count("/"), alternates=alternates, jsonld=ld))
        pages.append((p, status["generated_at"]))
    for g in guides:
        p, h = guide_page(g, slugs)
        write(p, h)
        pages.append((p, None))
    write("guides/", guides_index(guides))
    pages.append(("guides/", None))
    for lang in LANGS:
        p, h = star_page(lang)
        write(p, h)
        pages.append((p, None))
    for lang in LANGS:
        p, h = import_page(lang)
        write(p, h)
        pages.append((p, None))
    for lang in ("ru", "en"):
        p, h = stats_page(lang, status)
        write(p, h)
        pages.append((p, status["generated_at"]))
        p, h = method_page(lang)
        write(p, h)
        pages.append((p, None))
    t = LANGS["ru"]
    nf = f"""<div class="wrap" style="padding:80px 0;display:grid;gap:16px;justify-items:start">
<h1>{E(t['notfound_title'])}</h1><p>{E(t['notfound_p'])}</p><p lang="en">{E(LANGS['en']['notfound_p'])}</p>
<a class="btn btn-primary" href="/vpn-free-russia/">{E(t['notfound_btn'])}</a></div>"""
    (OUT / "404.html").write_text(page("ru", "404.html", t["notfound_title"], t["notfound_p"], nf, 0, noindex=True)
                                  .replace('href="assets/', 'href="/vpn-free-russia/assets/').replace('src="assets/', 'src="/vpn-free-russia/assets/'),
                                  encoding="utf-8")

    urls = []
    for p, lastmod in pages:
        lm = f"<lastmod>{lastmod[:10]}</lastmod>" if lastmod else ""
        urls.append(f"<url><loc>{SITE + p}</loc>{lm}</url>")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    shutil.copy(SRC / "robots.txt", OUT / "robots.txt")
    print(f"pages: {len(pages)}, guides: {len(guides)}")


VERSION = "local"
STATUS = {}
DATA_VERSION = "local"
if __name__ == "__main__":
    main()
