#!/usr/bin/env python3
"""Build the static GitHub Pages site into _site/.

Pages: one landing per language (/ , /en/, /zh/, /fa/, /tr/, /ar/), guides
generated from docs/*.md (/guides/<slug>/), statistics, methodology, 404,
sitemap.xml and robots.txt. Numbers come from status.json of the same commit,
so README, badges and site always describe one dataset.
"""
import html
import json
import os
import re
import shutil
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import markdown
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from site_content import DEEPLINKS, IMPORT_TEXT, LANGS, PARTNER, STAR_TEXT  # noqa: E402
from site_legal import DATE as LEGAL_DATE, LEGAL  # noqa: E402
from site_ui import APPS, DEVICE_ICON, ICONS as ICON, SEO, UI, panel_for  # noqa: E402

for _k, (_title, _desc) in SEO.items():
    LANGS[_k].update(title=_title, description=_desc, lead=UI[_k]["lead"])

SRC, OUT = ROOT / "site", ROOT / "_site"
SITE = "https://aviamastersgh.github.io/vpn-free-russia/"
GH = "https://github.com/aviamastersgh/vpn-free-russia"
RAW = "https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/"
FILES = {k: f"{k}_configs.txt" for k in ("verified", "ru", "all", "top100", "iran", "china", "turkey", "arab")}
MIRRORS = ["https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/{file}",
           "https://raw.githack.com/aviamastersgh/vpn-free-russia/main/{file}"]
E = html.escape
try:
    CFG = json.loads((ROOT / "site" / "config.json").read_text(encoding="utf-8"))
except (OSError, ValueError):
    CFG = {}

LOGO = (SRC / "assets" / "favicon.svg").read_text(encoding="utf-8").strip().replace("<svg ", '<svg width="32" height="32" aria-hidden="true" ', 1)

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


def plural(n, forms):
    f = forms.split('|')
    if len(f) == 1:
        return forms
    return f[2] if n % 100 in range(11, 15) or n % 10 in (0, 5, 6, 7, 8, 9) else f[0] if n % 10 == 1 else f[1]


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
    """Cookie-free counter, loaded after the page is ready. Sends event names, never links or keys."""
    code = CFG.get("goatcounter")
    return f"https://{code}.goatcounter.com/count" if code else ""


def minify(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    return re.sub(r"\s*([{};,>])\s*", r"\1", css).replace(";}", "}").strip()


def page(lang, path, title, desc, body, depth, *, alternates=None, jsonld=None, data=None, noindex=False, canonical=None, sticky=False):
    t, u = LANGS[lang], UI[lang]
    up = "../" * depth
    home = up + lang_prefix(lang) or "./"
    canonical = SITE + (path if canonical is None else canonical)
    alt = "".join(f'<link rel="alternate" hreflang="{code}" href="{SITE + p}">\n' for code, p in (alternates or {}).items())
    if alternates and "ru" in alternates:
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE + alternates["ru"]}">\n'
    # every language keeps the section names it really has on its landing page
    nav = "".join(f'<a href="{home}#{k}">{E(v)}</a>' for k, v in u["nav"])
    langs = "".join(
        f'<a href="{up + ((alternates or {}).get(c) or lang_prefix(c)) or "./"}" lang="{c}"{" aria-current=\"true\"" if c == lang else ""}>{E(LANGS[c]["name"])}</a>' for c in LANGS)
    stars = STATUS.get("repo", {}).get("stars")
    gh = f'<a class="gh-pill" href="{GH}" rel="noopener" data-ev="github_outbound-header" aria-label="GitHub{f", {fmt_num(stars, lang)}" if stars else ""}">{ICON["github"]}{f"<span>{fmt_num(stars, lang)}</span>" if stars else ""}</a>'
    bot = f'<a class="btn btn-dark btn-sm" href="{PARTNER}" rel="noopener sponsored" data-ev="bot_outbound-header">{ICON["tg"]}{E(u["bot_top"])}</a>' if lang == "ru" else ""
    site_js = {
        "lang": lang, "copied": t["copied"], "copiedShort": t["copied_short"], "copyShort": t["copy_short"], "copyIcon": ICON["copy"], "checkIcon": ICON["check"], "found": t["found"], "prev": t["prev"], "next": t["next"], "protoAll": t["proto_all"],
        "empty": t["empty"], "loading": t["loading"], "loadError": t["load_error"], "base": up, "version": DATA_VERSION, "counter": counter(),
        "failed": u["failed"], "updated": u["updated"], "stale": u["stale"], "lists": {k: RAW + v for k, v in FILES.items()}, "files": FILES, **(data or {}),
    }
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>\n' if jsonld else ""
    fonts = ("onest-cyrillic-400-normal", "onest-cyrillic-800-normal") if lang == "ru" else ("vazirmatn-arabic-400-normal",) if t["dir"] == "rtl" else ("onest-latin-400-normal", "onest-latin-800-normal")
    preload = "".join(f'<link rel="preload" href="{up}assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>\n' for f in fonts)
    css = CSS.replace("url(fonts/", f"url({up}assets/fonts/")
    bar = f"""<div class="bar-cta" id="bar-cta" hidden><a class="btn btn-primary" href="#connect" data-connect data-ev="cta_scroll-bar">{ICON['link']}<span>{E(u['bar'])}</span></a>
<button class="btn btn-ghost btn-square" type="button" data-copy-from="#sub-url" data-ev-copy="sticky" aria-label="{E(u['copy'])}">{ICON['copy']}</button></div>""" if sticky else ""
    return f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{'<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="max-image-preview:large">'}
<link rel="canonical" href="{canonical}">
{alt}<meta property="og:type" content="website">
<meta property="og:site_name" content="vpn-free-russia">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}assets/og.png">
<meta property="og:locale" content="{lang}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2457F5">
{verify_meta() if path == lang_prefix(lang) else ''}<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
{preload}<style>{css}</style>
<script>try{{var t=localStorage.getItem("theme");document.documentElement.dataset.theme=t||(matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light")}}catch(e){{}}</script>
{ld}</head>
<body{" class=\"has-bar\"" if sticky else ""}>
<a class="skip" href="#main">{E(u['nav'][0][1])}</a>
<header class="top"><div class="wrap">
<a class="logo" href="{home}">{LOGO}<span>vpn-free-russia</span></a>
<nav class="nav" aria-label="{E(t['crumbs_home'])}">{nav}</nav>
<div class="top-actions">{gh}{bot}
<button class="menu-btn" id="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="sheet">{ICON['menu']}</button></div>
</div></header>
<div class="sheet" id="sheet"><div class="sheet-bg"></div>
<div class="sheet-panel" role="dialog" aria-modal="true" aria-label="Menu">
<button class="menu-btn sheet-close" type="button" id="menu-close" aria-label="Close">{ICON['close']}</button>
{nav}
<hr>
<div class="sheet-label">{ICON['globe']}{E(t['menu_lang'])}</div>
<div class="langs">{langs}</div>
<hr>
<button class="row" id="theme-toggle" type="button" role="switch" aria-checked="false"><span>{ICON['moon']}{E(t['menu_theme'])}</span><span class="switch" aria-hidden="true"></span></button>
<div class="sheet-bottom">
<a class="btn btn-ghost btn-block" href="{STAR_URL}" rel="noopener" data-ev="star_intent-menu">{ICON['star']}{E(t['star_btn'])}</a>
</div></div></div>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<p>{E(t['footer'])}</p>
<nav><a href="{up}{lang_prefix('ru' if lang == 'ru' else 'en')}statistics/">{E(t['stats_link'])}</a><a href="{up}{lang_prefix('ru' if lang == 'ru' else 'en')}methodology/">{E(t['method_link'])}</a><a href="{up}guides/">{E(t['guides_h'])}</a>{legal_links(lang, up)}<a href="https://aviamastersgh.github.io/">{"Все проекты" if lang == "ru" else "All projects"}</a><a href="{GH}" rel="noopener" data-ev="github_outbound-footer">GitHub</a></nav>
</div></footer>
{bar}
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>window.SITE={json.dumps(site_js, ensure_ascii=False).replace("</", "<" + chr(92) + "/")};</script>
<script src="{up}assets/app.js?v={VERSION}" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- connect panel

def deep(app, key):
    url = RAW + FILES[key]
    return DEEPLINKS[app].replace("{u}", url).replace("{e}", quote(url, safe="")).replace("{n}", "vpn-free-russia") if app in DEEPLINKS else ""


def tile(app, up=""):
    """Official icon from site/assets/apps/ when the owner has put one there, otherwise a plain letter."""
    logo = next((f for ext in ("svg", "webp", "png") if (f := SRC / "assets" / "apps" / f"{app.lower()}.{ext}").exists()), None)
    if logo:
        return f'<span class="tile logo-tile" aria-hidden="true"><img src="{up}assets/apps/{logo.name}" width="48" height="48" alt="" loading="lazy" decoding="async"></span>'
    return f'<span class="tile" style="--c:{APPS[app]}" aria-hidden="true">{app[0].upper()}</span>'


def guide_ico(x, up=""):
    """A guide about one app carries that app's icon."""
    app = next((a for a in APPS if a.lower() == x["slug"]), None)
    return tile(app, up) if app else f'<span class="ico">{ICON[x["icon"]]}</span>'


def panel(lang, place, up=""):
    """Device, app, one button. Works without JavaScript too: every link is already in the page."""
    t, u = LANGS[lang], UI[lang]
    apps = panel_for(lang)
    main_list = t["tabs"][0][0]  # every language starts with the list made for its country
    tabs = "".join(f'<button type="button" role="tab" data-key="{k}" aria-selected="{str(i == 0).lower()}">{ICON[DEVICE_ICON[k]]}<span>{E(n)}</span></button>' for i, (k, n) in enumerate(t["devices"]))
    groups = ""
    for i, (dev, _) in enumerate(t["devices"]):
        app, get, note = apps[dev][0]
        others = "".join(f'<a class="app" href="{E(deep(a, main_list) or g)}" data-pick="{a}" data-get="{E(g)}" data-note="{E(u["notes"][n])}">{tile(a, up)}<span>{a}</span></a>' for a, g, n in apps[dev])
        groups += f"""<div class="dev" data-dev="{dev}"{'' if i == 0 else ' hidden'}>
<div class="app-main">{tile(app, up)}<div><b data-name>{app}</b><small data-note>{E(u['notes'][note])}</small></div>
<a class="btn btn-ghost btn-sm" data-get-link href="{E(get)}" rel="noopener" data-ev="download_click-{app.lower()}">{ICON['download']}{E(u['get'])}</a></div>
<a class="btn btn-primary btn-xl" data-main href="{E(deep(app, main_list))}" data-app="{app}">{ICON['link']}<span>{E(u['connect'].format(app=app))}</span></a>
<p class="hint" data-hint>{E(u['connect_p'].format(app=app))}</p>
<div class="miss" data-miss hidden>{ICON['alert']}<div><b data-miss-h>{E(u['miss'].format(app=app))}</b><p>{E(u['miss_p'])}</p></div></div>
<div class="others"><span>{E(u['other'])}</span><div class="apps">{others}</div></div></div>"""
    lists = "".join(f'<button type="button" role="tab" data-key="{k}" data-hint="{E(h)}" aria-selected="{str(i == 0).lower()}">{E(n)}</button>' for i, (k, n, h) in enumerate(t["tabs"]))
    first = FILES[main_list]
    mirrors = "".join(f'<li data-mirror="{m}"><code>{E(m.format(file=first))}</code><button class="copy icon" type="button" data-copy="{E(m.format(file=first))}" data-ev-copy="mirror" aria-label="{E(t["copy_short"])}">{ICON["copy"]}</button></li>' for m in MIRRORS)
    # the README button lands here: without this block a phone visitor sees no way to the bot
    rescue = f"""<div class="rescue"><a class="btn btn-red btn-block" href="{PARTNER}" rel="noopener sponsored" data-ev="bot_outbound-import">{E(u['rescue_btn'])}</a><small>{E(u['rescue_ad'])}</small></div>
""" if lang == "ru" and place == "import" else ""
    return f"""<div class="panel" id="connect" data-place="{place}">
<div class="devs" id="dev-seg" role="tablist" aria-label="{E(u['device'])}">{tabs}</div>
{groups}
<button class="btn btn-ghost btn-block" type="button" data-copy-from="#sub-url" data-ev-copy="{place}">{ICON['copy']}<span class="label">{E(u['copy'])}</span></button>
{rescue}<details class="more qr" id="qr"><summary>{ICON['qr']}{E(u['qr'])}{ICON['chev']}</summary>
<div class="qr-in"><img id="qr-img" src="{up}assets/qr/{t['tabs'][0][0]}.svg" width="168" height="168" loading="lazy" alt="{E(u['qr_alt'])}"><p class="hint">{E(u['qr_p'])}</p></div></details>
<details class="more" id="more"><summary>{ICON['sliders']}{E(u['lists'])}{ICON['chev']}</summary>
<div class="seg" id="sub-seg" role="tablist" aria-label="{E(u['list_word'])}">{lists}</div>
<p class="hint" id="sub-hint">{E(t['tabs'][0][2])}</p>
<ul class="mirrors"><li><code id="sub-url">{RAW + first}</code><a class="copy icon" id="sub-open" href="{RAW + first}" rel="noopener" aria-label="{E(t['open_raw'])}">{ICON['ext']}</a></li>{mirrors}</ul></details>
<dialog class="install" id="install" aria-labelledby="install-h"><button class="menu-btn install-x" type="button" data-close aria-label="{E(u['close'])}">{ICON['close']}</button>
<span class="tile"></span><h2 id="install-h"></h2><p>{E(u['inst_p'])}</p>
<a class="btn btn-primary btn-xl" data-install-get href="{E(apps[t['devices'][0][0]][0][1])}" rel="noopener">{ICON['download']}<span></span></a><small data-install-note></small>
<button class="btn btn-ghost btn-block" type="button" data-install-retry>{E(u['inst_retry'])}</button></dialog>
</div>"""


def panel_data(lang):
    u = UI[lang]
    return {"deeplinks": DEEPLINKS, "subName": "vpn-free-russia", "ui": {k: u[k] for k in ("connect", "connect_p", "copy", "copy_p", "miss", "inst", "inst_get")}}


# ---------------------------------------------------------------- landing

def landing(lang, status, guides, articles=()):
    t, u = LANGS[lang], UI[lang]
    c = status["counts"]
    iso = status["last_successful_check_at"]
    date, time = fmt_dt(iso, lang)
    stars = status.get("repo", {}).get("stars")
    up = "" if lang == "ru" else "../"
    protos = {"vless": "VLESS", "ss": "Shadowsocks", "vmess": "VMess", "trojan": "Trojan", "hysteria2": "Hysteria2", "tuic": "TUIC", "wireguard": "WireGuard", "socks": "SOCKS"}
    pool = [(protos.get(k, k), n) for k, n in status["protocols"]["all"].items() if n]
    total = sum(n for _, n in pool) or 1
    strip = "".join(f'<i style="flex:{max(n / total, .02):.3f}"></i>' for _, n in pool)
    legend = "".join(f"<li><b>{E(k)}</b> {fmt_num(n, lang)}</li>" for k, n in pool)
    steps = "".join(f'<li><span class="ico">{ICON[i]}</span><h3>{E(h)}</h3><p>{E(p)}</p></li>' for i, h, p in u["steps"])
    fixes = "".join(f'<li><span class="ico">{ICON[i]}</span><div><h3>{E(h)}</h3><p>{E(p)}</p></div></li>' for i, h, p in u["fix"])
    more = up + ("guides/ru/ne-rabotaet/" if lang == "ru" else "guides/troubleshooting/")
    offer = lambda place: f"""<div class="offer"><span class="ico">{ICON['tg']}</span><div><p class="h3">{E(u['bot_h'])}</p><p>{E(u['bot_p'])}</p></div>
<a class="btn btn-dark" href="{PARTNER}" rel="noopener sponsored" data-ev="bot_outbound-{place}">{E(t['trial_btn'])}</a><small>{E(u['bot_ad'])}</small></div>""" if lang == "ru" else ""
    glang = "ru" if lang == "ru" else "en"
    cards = "".join(f'<a class="guide" href="{up}{x["path"]}">{guide_ico(x, up)}<span>{E(x["short"])}</span></a>' for x in guides if x["lang"] == glang and x["top"]) + (family_card(up) if lang == "ru" else "")
    guide_block = f"""<section id="guides"><div class="wrap"><div class="sec-head"><h2>{E(u['guides_h'])}</h2><a class="more-link" href="{up}guides/">{E(t['guides_more'])}{ICON['chev']}</a></div>
<div class="guide-list">{cards}</div></div></section>""" if cards else ""
    if lang == "ru":
        guide_block += f"""
<section id="articles"><div class="wrap"><div class="sec-head"><h2>Статьи</h2><a class="more-link" href="{ARTICLES}">Все статьи{ICON['chev']}</a></div>
<div class="guide-list">{article_links(articles)}</div></div></section>"""
    list_tabs = "".join(f'<button type="button" role="tab" data-key="{k}" aria-selected="{str(i == 0).lower()}">{E(n)}</button>' for i, (k, n, _) in enumerate(t["tabs"]))
    faq = "".join(f"<details><summary>{E(q)}{ICON['chev']}</summary><p>{linkify(a, t['copy_short'])}</p></details>" for q, a in t["faq"])
    body = f"""<div class="hero"><div class="wrap">
<div class="hero-text">
<h1>{E(t['h1'])}</h1>
<p class="lead">{E(t['lead'])}</p>
<p class="live" id="live" data-iso="{iso}"><span class="dot"></span><time datetime="{iso}">{E(u['updated'])} {date}, {time}</time></p>
<div class="pool"><p><b>{fmt_num(c['all'], lang)}</b> {E(plural(c['all'], u['pool']))}</p><div class="strip" aria-hidden="true">{strip}</div><ul>{legend}</ul><p class="probe">{E(u['probe'])}</p></div>
</div>
{panel(lang, 'hero', up)}
</div></div>
{f'<div class="wrap offer-top">{offer("hero")}</div>' if lang == "ru" else ''}
<section id="how"><div class="wrap"><h2>{E(u['steps_h'])}</h2><ol class="steps">{steps}</ol></div></section>

<section id="fix" class="tint"><div class="wrap"><div class="sec-head"><h2>{E(u['fix_h'])}</h2><a class="more-link" href="{more}">{E(u['fix_more'])}{ICON['chev']}</a></div>
<ul class="fixes">{fixes}</ul>{offer("fix")}</div></section>

{guide_block}

<section id="servers"><div class="wrap">
<div class="sec-head"><div><h2>{E(u['servers_h'])}</h2><p>{E(u['servers_p'])}</p></div></div>
<div class="servers" id="servers-box">
<div class="servers-start"><button class="btn btn-ghost" id="servers-load" type="button" data-ev="servers_open">{ICON['server']}{E(t['servers_btn'])}</button></div>
<div class="servers-body" hidden>
<div class="servers-tools"><div class="seg" id="servers-seg" role="tablist">{list_tabs}</div>
<label class="search"><span class="sr">{E(t['search'])}</span>{ICON['search']}<input type="search" placeholder="{E(t['search'])}" autocomplete="off"></label></div>
<div class="chips"></div>
<div class="table-wrap" hidden><table><thead><tr><th>{E(t['th'][0])}</th><th>{E(t['th'][1])}</th><th>{E(t['th'][2])}</th><th></th></tr></thead><tbody></tbody></table></div>
<div class="servers-empty">{E(t['loading'])}</div>
<div class="servers-foot"><span class="count"></span><div class="pager"></div></div>
</div></div></div></section>

<section id="faq"><div class="wrap narrow"><h2>{E(t['faq_h'])}</h2><div class="faq">{faq}</div></div></section>

<section class="last"><div class="wrap"><div class="star">{ICON['star']}<div><h2>{E(t['star_h'])}</h2><p>{E(t['star_p'])}</p></div>
<a class="btn btn-ghost" href="{STAR_URL}" rel="noopener" data-ev="star_intent-landing">{ICON['github']}{E(t['star_btn'])}</a></div></div></section>
{network() if lang == "ru" else ""}"""
    jsonld = {"@context": "https://schema.org", "@type": "WebSite", "name": "vpn-free-russia", "url": SITE + lang_prefix(lang), "inLanguage": lang, "description": t["description"]}
    return body, jsonld


def network():
    """Partners and the other projects, the same list as in every repository (site/projects.json)."""
    net = json.loads((SRC / "projects.json").read_text(encoding="utf-8"))
    row = lambda href, name, what, extra="": f'<li><a href="{E(href)}"{extra}><b>{E(name)}</b><span>{E(what)}</span></a></li>'
    partners = "".join(row(PARTNER if p["id"] == "nosok" else p["url"], p["name"], p["what"], ' rel="noopener sponsored" data-ev="bot_outbound-partners"') for p in net["partners"])
    projects = "".join(row(p["site"] or p["github"], p["name"], p["what"]) for p in net["projects"] if p["repo"] != "vpn-free-russia")
    return f"""<section id="partners"><div class="wrap"><h2>Партнёры</h2><p class="net-note">Их ссылки помогают нам держать проект бесплатным: с оплаты мы получаем процент.</p><ul class="net">{partners}</ul></div></section>
<section id="projects" class="tint"><div class="wrap"><h2>Другие наши проекты</h2><ul class="net">{projects}</ul></div></section>"""


# ---------------------------------------------------------------- one-tap import

def import_page(lang):
    """Target of the README buttons (?auto=1&list=ru): tries installed apps, then shows the same panel."""
    t, it = LANGS[lang], IMPORT_TEXT[lang]
    path = f"{lang_prefix(lang)}import/"
    body = f"""<div class="hero hero-slim"><div class="wrap">
<div class="hero-text"><h1>{E(it['h'])}</h1><p class="lead">{E(it['p'])}</p>
<p class="auto-status" id="auto-status" role="status" hidden data-trying="{E(it['trying'])}" data-notfound="{E(it['notfound'])}"></p></div>
{panel(lang, 'import', '../' * path.count('/'))}
</div></div>"""
    # a tool page, not an answer to a search query: the landing page has the same panel
    return path, page(lang, path, f"{it['title']} – vpn-free-russia", it["desc"], body, path.count("/"), noindex=True, alternates={c: f"{lang_prefix(c)}import/" for c in LANGS},
                      data={**panel_data(lang), "autoChain": {"android": ["Happ", "INCY", "Hiddify", "v2rayNG"], "ios": ["Happ"]}})


# ---------------------------------------------------------------- star

STAR_URL = "https://github.com/login?return_to=%2Faviamastersgh%2Fvpn-free-russia"


def star_page(lang):
    st = STAR_TEXT[lang]
    path = f"{lang_prefix(lang)}star/"
    steps = "".join(f'<li><span class="ico">{ICON[i]}</span><h3>{E(h)}</h3><p>{E(p)}</p></li>'
                    for i, (h, p) in zip(("github", "lock", "star"), st["steps"]))
    stars = STATUS.get("repo", {}).get("stars")
    count = f'<span class="gh-count">{fmt_num(stars, lang)}</span>' if stars is not None else ""
    body = f"""<div class="wrap narrow plain">
<h1>{E(st['h'])}</h1>
<p class="lead">{E(st['p'])}</p>
<div class="card gh-demo" aria-hidden="true"><span class="gh-repo">aviamastersgh / <b>vpn-free-russia</b></span>
<span class="gh-btns"><span class="gh-btn">Fork</span><span class="gh-btn gh-star">{ICON['star']} Star{count}</span></span></div>
<ol class="steps">{steps}</ol>
<a class="btn btn-primary btn-lg" href="{STAR_URL}" rel="noopener" data-ev="star_intent-guide">{ICON['github']}{E(st['btn'])}</a>
<p class="note" style="margin-top:16px">{E(st['why'])}</p>
</div>"""
    return path, page(lang, path, f"{st['title']} – vpn-free-russia", st["desc"], body, path.count("/"), noindex=True,
                      alternates={c: f"{lang_prefix(c)}star/" for c in LANGS})


# ---------------------------------------------------------------- guides

ALIAS = {"seo": "", "free-vpn-russia": "", "working-vpn-configs": "guides/vless-configs/"}   # same intent as another page: links keep working, search engines get one address
TOP_EN = ["quick-start", "android", "iphone", "windows", "macos", "v2rayng", "happ", "v2rayn", "hiddify", "karing", "troubleshooting", "faq"]
GUIDE_ICON = {"android": "phone", "iphone": "tablet", "windows": "monitor", "macos": "laptop", "troubleshooting": "alert", "faq": "book", "quick-start": "power", "stable-vpn": "lock", "sources": "code", "how-to-choose-config": "gauge",
              "mtproto-proxy": "send", "telegram-proxy": "send", "vless-configs": "code", "vpn-subscription": "link"}


def load_guides():
    """docs/*.md (English and older Russian pages) and docs/ru/*.md. A first-line comment
    <!-- page: title=... | desc=... | short=... | icon=... | pair=slug | see=slug,slug | date=YYYY-MM-DD --> sets what search engines and cards show."""
    out = []
    for f in [*sorted(ROOT.glob("docs/ru/*.md")), *sorted(ROOT.glob("docs/*.md")), *sorted(ROOT.glob("docs/seo/*.md"))]:
        if f.name == "README.md":
            continue
        text = f.read_text(encoding="utf-8")
        m = re.search(r"<!-- page: (.+?) -->", text, re.S)
        meta = dict(x.strip().split("=", 1) for x in m.group(1).split(" | ")) if m else {}
        text = re.sub(r"<!-- (NAV|CTA):START -->.*?<!-- \1:END -->|<!-- page: .+? -->", "", text, flags=re.S)
        text = re.sub(r"\n---\s*\n*$", "\n", text.strip()) + "\n"
        m = re.search(r"^# (.+)$", text, re.M)
        h1 = m.group(1).strip() if m else f.stem
        lang = "ru" if len(re.findall("[а-яА-Я]", text)) > 5 else "en"
        first_p = next((p.strip() for p in text.split("\n\n") if p.strip() and not p.lstrip().startswith(("#", "<", "|", "-", "`", ">"))), h1)
        desc = meta.get("desc") or re.sub(r"[*_`\[\]]|\(http[^)]*\)", "", first_p)[:155]
        slug = f.stem
        out.append(dict(src=f, slug=slug, path=f"guides/ru/{slug}/" if f.parent.name == "ru" else f"guides/{slug}/", h1=h1, title=meta.get("title") or f"{h1} – vpn-free-russia", short=meta.get("short") or h1, lang=lang, md=text, desc=desc,
                        icon=meta.get("icon") or GUIDE_ICON.get(slug, "book"), pair=meta.get("pair"), see=[x for x in meta.get("see", "").split(",") if x], date=meta.get("date"), bot=meta.get("bot"), top=int(meta.get("top", 0)) or (TOP_EN.index(slug) + 1 if slug in TOP_EN and lang == "en" else 0)))
    out.sort(key=lambda g: g["top"] or 99)
    return out


def icon_copy(url, label):
    return f'<button class="copy icon" type="button" data-copy="{url}" aria-label="{E(label)}" title="{E(label)}">{ICON["copy"]}</button>'


def linkify(text, label):
    """Escape plain text, then turn bare URLs into code + icon copy button."""
    out = E(text)
    return re.sub(r"(https?://[^\s<]+[^\s<.,;:)])", lambda m: f"<code>{m.group(1)}</code>{icon_copy(m.group(1), label)}", out)


def md_to_html(g, by_src, copy_label="Copy"):
    md_text, up = g["md"], "../" * g["path"].count("/")

    def link(m):
        target = m.group(2)
        stem = Path(target.split("#")[0]).stem
        if target.endswith(".md") or ".md#" in target:
            hit = by_src.get((g["src"].parent / target.split("#")[0]).resolve())
            if hit:
                return f"[{m.group(1)}]({up}{hit['path']})"
            if stem.startswith("README"):
                return f"[{m.group(1)}]({GH}#readme)"
            return f"[{m.group(1)}]({GH}/blob/main/docs/{target})"
        return m.group(0)
    md_text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, md_text)
    md_text = re.sub(r"<img[^>]*>", "", md_text)
    md_text = md_text.replace("](../../site/assets/", f"]({up}assets/")
    out = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists"])
    def urlblock(m):
        u = m.group(1)
        return (f'<div class="url">{u}</div><p><button class="copy" type="button" data-copy="{u}">{ICON["copy"]}'
                f'<span class="label">{copy_label}</span></button></p>')
    out = re.sub(r"<p><code>(https?://[^<\s]+)</code></p>", urlblock, out)
    out = re.sub(r'<p><img alt="([^"]*)" src="([^"]*/qr/[^"]*)" ?/?></p>', r'<p><img class="qr-pic" src="\2" width="220" height="220" alt="\1"></p>', out)
    # commands get a copy button too: one block is always one thing to run
    out = re.sub(r"<pre><code class=\"language-bash\">(.*?)\s*</code></pre>", lambda m: f'<pre><code>{m.group(1)}</code></pre><p><button class="copy" type="button" data-copy="{m.group(1)}" data-ev-copy="command">{ICON["copy"]}<span class="label">{copy_label}</span></button></p>', out, flags=re.S)
    # every other URL in code (inline or in a block) gets an icon copy button
    out = re.sub(r"<pre><code(?: class=\"[^\"]*\")?>(https?://[^<\s]+)\s*</code></pre>", urlblock, out)
    return re.sub(r"(?<!<div class=\"url\">)<code>(https?://[^<\s]+)</code>", lambda m: m.group(0) + icon_copy(m.group(1), copy_label), out)


def faq_ld(md_text, url):
    """«**Question?** Answer» paragraphs under «Вопросы и ответы» as structured data. The same words are visible on the page."""
    part = re.search(r"^## Вопросы и ответы\n(.+?)(?=^## |\Z)", md_text, re.S | re.M)
    pairs = re.findall(r"^\*\*(.+?\?)\*\* (.+)$", part.group(1), re.M) if part else []
    plain = lambda s: re.sub(r"[`*]", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)).strip()
    return [{"@type": "FAQPage", "url": url, "inLanguage": "ru", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in pairs]}] if pairs else []


def guide_page(g, guides):
    t, u = LANGS[g["lang"]], UI[g["lang"]]
    by_src = {x["src"].resolve(): x for x in guides}
    content = md_to_html(g, by_src, t["copy_short"])
    path = g["path"]
    up = "../" * path.count("/")
    home = up + lang_prefix(g["lang"])
    near = {x["slug"]: x for x in guides if x["lang"] == g["lang"] and x is not g}
    same = ([near[s] for s in g["see"]] + [x for x in near.values() if x["top"] and x["slug"] not in g["see"]])[:6]
    related = "".join(f'<a class="guide" href="{up}{x["path"]}">{guide_ico(x, up)}<span>{E(x["short"])}</span></a>' for x in same)
    bot = f"""<div class="side"><h3>{E(u["bot_h"])}</h3><p>{E(g["bot"] or u["bot_p"])}</p><a class="btn btn-dark btn-block" href="{PARTNER}" rel="noopener sponsored" data-ev="bot_outbound-guide.{g["slug"].replace("-", "_")}">{ICON["tg"]}{E(t["trial_btn"])}</a><small>{E(u["bot_ad"])}</small></div>""" if g["lang"] == "ru" else ""
    app = next((a for a in APPS if a.lower() == g["slug"]), "")
    body = f"""<div class="wrap">
<nav class="crumbs" aria-label="breadcrumbs"><a href="{home or './'}">{E(t['crumbs_home'])}</a><span>/</span><a href="{up}guides/">{E(t['guides_h'])}</a><span>/</span><span>{E(g['short'])}</span></nav>
<div class="article"><article class="prose">{content}</article><aside class="aside" data-app-hint="{app}">{panel(g['lang'], 'guide', up)}{bot}</aside></div>
<h2 class="rel-h">{E(u['guides_h'])}</h2><div class="guide-list rel">{related}</div></div>"""
    art = {"@type": "TechArticle", "headline": g["h1"], "description": g["desc"], "inLanguage": g["lang"], "url": SITE + path, "isPartOf": {"@type": "WebSite", "name": "vpn-free-russia", "url": SITE}}
    if g["date"]:
        art["dateModified"] = g["date"]
    jsonld = {"@context": "https://schema.org", "@graph": [art,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["crumbs_home"], "item": SITE + lang_prefix(g["lang"])},
            {"@type": "ListItem", "position": 2, "name": t["guides_h"], "item": SITE + "guides/"},
            {"@type": "ListItem", "position": 3, "name": g["h1"], "item": SITE + path}]}, *faq_ld(g["md"], SITE + path)]}
    twin = next((x for x in guides if x is not g and x["lang"] != g["lang"] and (x["slug"] == g["pair"] or x["pair"] == g["slug"])), None) if g["pair"] or g["lang"] == "en" else None
    alt = {g["lang"]: path, twin["lang"]: twin["path"]} if twin else None
    return path, page(g["lang"], path, g["title"], g["desc"], body, path.count("/"), jsonld=jsonld, alternates=alt, canonical=ALIAS.get(g["slug"]), data=panel_data(g["lang"]), sticky=True)


GROUPS = {"Телевизор, приставка, роутер": {"android-tv", "apple-tv", "steam-deck", "keenetic", "openwrt", "razdat-vpn"}, "Под задачу": {"youtube-tv", "limit-50-gb", "zapret-discord-youtube", "mobilnye-igry", "chatgpt-i-nejroseti", "torrenty", "telegram"}, "Помощь": {"ne-rabotaet", "bank-i-prilozheniya", "vless-qr", "besplatnyy-ili-platnyy", "vpn-ili-proksi"}}


ARTICLES = "https://aviamastersgh.github.io/vpn-articles/"


def load_articles(limit=6):
    """Newest articles from the blog feed. The site still builds, just without titles, when the feed is unavailable."""
    src = os.environ.get("ARTICLES_FEED", ARTICLES + "feed.xml")
    try:
        with urllib.request.urlopen(src, timeout=10) as r:
            root = ET.fromstring(r.read(2_000_000))
    except Exception as exc:  # network, HTTP or XML: never a reason to fail the deploy
        print(f"[articles] feed unavailable: {exc}")
        return []
    ns, out = {"a": "http://www.w3.org/2005/Atom"}, []
    for x in root.findall("a:entry", ns):
        title = " ".join((x.findtext("a:title", "", ns) or "").split())
        url = next((l.get("href", "") for l in x.findall("a:link", ns) if l.get("rel", "alternate") == "alternate"), "")
        if title and url.startswith(ARTICLES):
            out.append((title, url))
    return out[:limit]


def article_links(articles):
    return "".join(f'<a class="guide" href="{E(url)}"><span class="ico">{ICON["book"]}</span><span>{E(title)}</span></a>' for title, url in articles)


def family_card(up):
    return f'<a class="guide" href="{up}{FAMILY}"><span class="ico">{ICON["heart"]}</span><span>Настроить родителям</span></a>'


def guides_index(guides, articles=()):
    t = LANGS["ru"]
    blocks = ""
    for lang in ("ru", "en"):
        rows = {}
        for x in guides:
            if x["lang"] == lang and x["slug"] not in ALIAS:
                head = next((h for h, slugs in GROUPS.items() if x["slug"] in slugs), "Телефон и компьютер") if lang == "ru" else "In English"
                rows.setdefault(head, []).append(f'<a class="guide" href="../{x["path"]}">{guide_ico(x, "../")}<span>{E(x["short"])}</span></a>')
        if lang == "ru":
            rows.setdefault("Помощь", []).append(family_card("../"))
        order = ["Телефон и компьютер", *GROUPS]
        for head, items in sorted(rows.items(), key=lambda x: order.index(x[0]) if x[0] in order else 9):
            blocks += f'<h2{"" if lang == "ru" else " lang=en"}>{head}</h2><div class="guide-list">{"".join(items)}</div>'
    blocks += f'<h2>Статьи</h2><div class="guide-list">{article_links(articles)}<a class="guide" href="{ARTICLES}"><span class="ico">{ICON["book"]}</span><span>Все статьи</span></a></div>'
    body = f"""<div class="wrap plain"><h1>Инструкции по подключению VPN</h1><p class="lead">Как добавить бесплатную подписку на телефоне, компьютере, телевизоре и роутере и что делать, если VPN не подключается.</p>{blocks}</div>"""
    return page("ru", "guides/", "Инструкции: VPN на телефоне, компьютере, телевизоре, роутере",
                "Пошаговые инструкции для Happ, v2rayNG, Karing, Hiddify и v2rayN: VLESS-подписка на Android, iPhone, Windows, macOS, Linux, Android TV, Apple TV, Steam Deck и роутере. Что делать, если VPN не работает.", body, 1)


# ---------------------------------------------------------------- a page to send to parents

FAMILY = "roditelyam/"


def family_page():
    """One screen, big buttons, nothing to choose except the phone. Works without JavaScript: both phones are shown then."""
    u, up = UI["ru"], "../"
    phones = {"android": ("Android", "Hiddify", "Скачать Hiddify", "Нажмите «Установить» в Google Play, потом вернитесь на эту страницу.", "Откройте Hiddify и нажмите большую круглую кнопку. Сервер он выберет сам."),
              "ios": ("iPhone", "Karing", "Скачать Karing", "Нажмите «Загрузить» в App Store, потом вернитесь на эту страницу.", "Откройте Karing и включите VPN. Телефон спросит разрешение – согласитесь и введите код от телефона.")}
    seg = "".join(f'<button type="button" role="tab" data-key="{k}" aria-selected="{str(k == "android").lower()}">{E(v[0])}</button>' for k, v in phones.items())
    blocks = ""
    for k, (name, app, get, get_p, on_p) in phones.items():
        store = next(g for a, g, _ in panel_for("ru")[k] if a == app)
        blocks += f"""<div class="fam-phone" data-fam="{k}"><h2 class="fam-name">{name}</h2><ol class="fam-steps">
<li><a class="btn btn-primary btn-xl" href="{E(store)}" rel="noopener" data-get-link data-ev="download_click-{app.lower()}.family">{ICON['download']}<span>{get}</span></a><p>{get_p}</p></li>
<li><a class="btn btn-primary btn-xl" href="{E(deep(app, "ru"))}" data-fam-open="{app}">{ICON['link']}<span>Добавить серверы</span></a><p>Нажмите, когда приложение уже установлено. Оно откроется и предложит добавить список – согласитесь.</p>
<p class="fam-miss" role="status" hidden>{app} не открылся? Сначала установите его кнопкой выше, потом нажмите ещё раз.</p></li>
<li><b>Включите VPN</b><p>{on_p}</p></li></ol></div>"""
    title, desc = "Как настроить VPN родителям: три шага и QR-код", "Страница, которую можно переслать маме, папе или бабушке: две большие кнопки, три шага и QR-код. Бесплатный VPN на Android и iPhone без регистрации."
    body = f"""<div class="wrap fam">
<div class="fam-main"><h1>Включить VPN за три шага</h1>
<p class="lead">Бесплатно и без регистрации. Нажимайте кнопки по порядку, сверху вниз.</p>
<div class="seg fam-seg" id="fam-seg" role="tablist" aria-label="Ваш телефон" hidden>{seg}</div>
{blocks}
<p class="fam-help"><b>Перестало работать?</b> Обновите список серверов в приложении и включите VPN снова. Не помогло – напишите тому, кто прислал вам эту страницу.</p></div>
<aside class="fam-send"><h2>Отправить близким</h2>
<img class="qr-pic" src="{up}assets/qr/family.svg" width="220" height="220" alt="QR-код этой страницы: наведите обычную камеру телефона">
<p>Наведите обычную камеру телефона: откроется эта страница с большими кнопками.</p>
<button class="btn btn-ghost btn-block" type="button" id="fam-share" data-copy="{SITE + FAMILY}" data-ev-copy="family">{ICON['send']}<span class="label">Переслать ссылку</span></button>
<p class="hint">После настройки попросите один раз открыть нужный сайт. Бесплатные серверы общие и иногда отключаются, поэтому связь может пропадать.</p>
<div class="fam-bot"><b>Не хотите чинить каждый раз?</b><p class="hint">{E(u['bot_p'])}</p><a class="btn btn-dark btn-block" href="{PARTNER}" rel="noopener sponsored" data-ev="bot_outbound-family">{ICON['tg']}{E(LANGS['ru']['trial_btn'])}</a><small>{E(u['bot_ad'])}</small></div></aside></div>"""
    ld = {"@context": "https://schema.org", "@type": "HowTo", "name": "Как настроить VPN родителям", "description": desc, "inLanguage": "ru", "url": SITE + FAMILY,
          "step": [{"@type": "HowToStep", "name": n, "text": x} for n, x in (("Скачайте приложение", "На Android – Hiddify из Google Play, на iPhone – Karing из App Store."), ("Добавьте серверы", "Кнопка на странице откроет приложение и предложит добавить бесплатный список."), ("Включите VPN", "Нажмите кнопку подключения в приложении и разрешите VPN-подключение."))]}
    return FAMILY, page("ru", FAMILY, title, desc, body, 1, jsonld=ld)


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
    body = f"""<div class="wrap plain"><div>
<article class="prose">
<h1>{E(t['stats_h'])}</h1>
<p class="live"><span class="dot"></span><span>{E(t['fresh'].format(date=date, time=time, tz=t['tzname'], n=fmt_num(c['tcp_reachable'], lang)))}</span></p>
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
    sources = ["igareck/vpn-configs-for-russia", "0xRadikal/Free-v2ray-Configs", "Au1rxx/free-vpn-subscriptions", "morpheusadam/v2ray-config",
               "mahdibland/V2RayAggregator", "barry-far/V2ray-Config", "peasoft/NoMoreWalls", "ermaozi/get_subscribe", "Pawdroid/Free-servers"]
    src = "".join(f'<li><a href="https://github.com/{s}" rel="noopener">{s}</a></li>' for s in sources)
    body = f"""<div class="wrap plain"><div>
<article class="prose"><h1>{E(t['method_h'])}</h1>{paras}<h2>{E(t['sources_h'])}</h2><ul>{src}</ul></article></div></div>"""
    path = f"{lang_prefix(lang)}methodology/"
    return path, page(lang, path, f"{t['method_title']} – vpn-free-russia", t["method_desc"], body, path.count("/"),
                      alternates={"ru": "methodology/", "en": "en/methodology/"})


# ---------------------------------------------------------------- privacy and terms

def legal_links(lang, up):
    c = "ru" if lang == "ru" else "en"
    return "".join(f'<a href="{up}{lang_prefix(c)}{k}/">{E(v[c][0])}</a>' for k, v in LEGAL.items())


def legal_page(lang, key):
    """Not an answer to a search query, so it is open to everyone but kept out of the index."""
    h, desc, parts = LEGAL[key][lang]
    text = lambda s: re.sub(r"\[([^]]+)\]\((https://[^)]+)\)", r'<a href="\2" rel="noopener">\1</a>', E(s))
    body = "".join(f"<h2>{E(a)}</h2>" + "".join(f"<p>{text(x)}</p>" for x in ps) for a, ps in parts)
    path = f"{lang_prefix(lang)}{key}/"
    date = f'<p><time datetime="{LEGAL_DATE}">{LEGAL_DATE[8:]}.{LEGAL_DATE[5:7]}.{LEGAL_DATE[:4]}</time></p>'
    return path, page(lang, path, f"{h} – vpn-free-russia", desc, f'<div class="wrap plain"><div><article class="prose"><h1>{E(h)}</h1>{date}{body}</article></div></div>', path.count("/"),
                      noindex=True, alternates={"ru": f"{key}/", "en": f"en/{key}/"})


# ---------------------------------------------------------------- counted partner links

def go_pages():
    """/go/<code>/ counts the click and opens the partner. It works without JavaScript too, only uncounted."""
    links = json.loads((SRC / "links.json").read_text(encoding="utf-8"))["links"]
    for code, x in links.items():
        to = x.get("to", PARTNER)
        if not re.fullmatch(r"[a-z0-9-]{2,40}", code) or not to.startswith("https://"):
            raise SystemExit(f"links.json: bad link {code}")
        hit = f"{counter()}?p=ev2-go-{code}&t=go-{code}&e=true" if counter() else ""
        js = json.dumps([hit, to]).replace("<", "\\u003c")
        yield f"go/{code}/", f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Открываем {E(x["program"])}</title><meta name="robots" content="noindex"><meta name="referrer" content="no-referrer"><link rel="canonical" href="{SITE}go/{code}/"><noscript><meta http-equiv="refresh" content="0;url={E(to)}"></noscript>
<style>body{{font:18px/1.5 system-ui,sans-serif;max-width:30em;margin:18vh auto;padding:0 20px;color:#101828;background:#fff}}a{{color:#2457f5}}@media(prefers-color-scheme:dark){{body{{color:#f2f4f7;background:#0c111d}}a{{color:#84adff}}}}</style></head>
<body><h1>Открываем {E(x["program"])}</h1><p>Не открылось? <a href="{E(to)}" rel="noopener sponsored">Перейти</a></p><p>Это сервис нашего партнёра. Счётчик считает только переход, без данных о вас.</p>
<script>(function(a){{try{{var u=a[0]+"&rnd="+Math.random().toString(36).slice(2);if(a[0]&&!navigator.webdriver&&!(navigator.sendBeacon&&navigator.sendBeacon(u)))new Image().src=u}}catch(e){{}}setTimeout(function(){{location.replace(a[1])}},120)}})({js})</script></body></html>"""
    shutil.copy(SRC / "projects.json", OUT / "projects.json")   # the statistics service reads the list of projects here
    shown = {c: {"place": x["place"], "program": x["program"]} for c, x in links.items()}
    (OUT / "links.json").write_text(json.dumps({"links": shown}, ensure_ascii=False), encoding="utf-8")


# ---------------------------------------------------------------- build

def write(path, content):
    target = OUT / path / "index.html" if path.endswith("/") or path == "" else OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def main():
    global VERSION, CSS
    status = json.loads((ROOT / "status.json").read_text(encoding="utf-8"))
    STATUS.update(status)
    CSS = minify((SRC / "assets" / "site.css").read_text(encoding="utf-8"))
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
    shutil.copytree(SRC / "assets", OUT / "assets", ignore=shutil.ignore_patterns("README.md"))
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
    pages = []
    alternates = {c: lang_prefix(c) for c in LANGS}
    articles = load_articles()
    for lang in LANGS:
        body, ld = landing(lang, status, guides, articles)
        p = lang_prefix(lang)
        write(p, page(lang, p, LANGS[lang]["title"], LANGS[lang]["description"], body, p.count("/"), alternates=alternates, jsonld=ld, data=panel_data(lang), sticky=True))
        pages.append((p, status["generated_at"]))
    for g in guides:
        p, h = guide_page(g, guides)
        write(p, h)
        if g["slug"] not in ALIAS:
            pages.append((p, g["date"]))
    write("guides/", guides_index(guides, articles))
    pages.append(("guides/", None))
    write(*family_page())
    for p, h in go_pages():
        write(p, h)
    pages.append((FAMILY, "2026-12-30"))
    for lang in LANGS:
        p, h = star_page(lang)
        write(p, h)
    for lang in LANGS:
        p, h = import_page(lang)
        write(p, h)
    for lang in ("ru", "en"):
        p, h = stats_page(lang, status)
        write(p, h)
        pages.append((p, status["generated_at"]))
        p, h = method_page(lang)
        write(p, h)
        pages.append((p, None))
        for key in LEGAL:
            write(*legal_page(lang, key))
    t = LANGS["ru"]
    nf = f"""<div class="wrap plain">
<h1>{E(t['notfound_title'])}</h1><p>{E(t['notfound_p'])}</p><p lang="en">{E(LANGS['en']['notfound_p'])}</p>
<a class="btn btn-primary" href="/vpn-free-russia/">{E(t['notfound_btn'])}</a></div>"""
    (OUT / "404.html").write_text(page("ru", "404.html", t["notfound_title"], t["notfound_p"], nf, 0, noindex=True)
                                  .replace('href="assets/', 'href="/vpn-free-russia/assets/').replace('src="assets/', 'src="/vpn-free-russia/assets/').replace("url(assets/", "url(/vpn-free-russia/assets/").replace('href="./', 'href="/vpn-free-russia/').replace('href="guides/', 'href="/vpn-free-russia/guides/').replace('href="statistics/', 'href="/vpn-free-russia/statistics/').replace('href="methodology/', 'href="/vpn-free-russia/methodology/').replace('href="privacy/', 'href="/vpn-free-russia/privacy/').replace('href="terms/', 'href="/vpn-free-russia/terms/'),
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
CSS = ""
STATUS = {}
DATA_VERSION = "local"
if __name__ == "__main__":
    main()
