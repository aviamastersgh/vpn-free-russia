#!/usr/bin/env python3
"""Static SVG buttons for README/docs (GitHub strips CSS, so buttons are images).

Run after editing texts:  python3 scripts/build_buttons.py
Widths are measured with DejaVu/Noto fonts, which are wider than the fonts
browsers use, so text never gets clipped.
"""
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import ImageFont

OUT = Path(__file__).resolve().parents[1] / "assets" / "buttons"
FONT = "Segoe UI,Helvetica,Arial,Noto Sans,PingFang SC,Microsoft YaHei,Noto Sans CJK SC,Vazirmatn,Tahoma,sans-serif"

_FONTS = {
    "bold": ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
    "regular": ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
    "cjk": ["/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"],
}


def _font(kind, size):
    for path in _FONTS[kind]:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return None


def text_w(text, size, bold):
    cjk = any("\u3000" <= ch <= "\u9fff" or "\uff00" <= ch <= "\uffef" for ch in text)
    f = _font("cjk" if cjk else ("bold" if bold else "regular"), int(size))
    if f is None:
        return len(text) * size * 0.62
    return f.getlength(text) * (0.93 if not cjk else 1.0)


ICONS = {
    "bolt": '<path d="M3 -14 L-9 3 H-1 L-4 14 L9 -4 H1 Z" fill="#fff"/>',
    "rocket": '<g fill="#fff"><path d="M0 -16c6 4 9 11 8 19l-3 4h-10l-3-4c-1-8 2-15 8-19z"/><circle cy="-5" r="3" fill="#e8461f"/><path d="M-8 1l-5 5 1 5 6-4zM8 1l5 5-1 5-6-4z"/><path d="M-3 9h6l-3 7z" fill-opacity=".85"/></g>',
    "star": '<path d="M0 -15l4.6 9.4 10.4 1.5-7.5 7.3 1.8 10.3L0 8.6l-9.3 4.9 1.8-10.3-7.5-7.3 10.4-1.5z" fill="#fff"/>',
    "fork": '<g fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"><circle cx="-7" cy="-10" r="3.4"/><circle cx="7" cy="-10" r="3.4"/><circle cy="11" r="3.4"/><path d="M-7 -6.5v3c0 3.5 2.5 4.5 7 4.5s7-1 7-4.5v-3M0 1v6.5"/></g>',
    "bookmark": '<path d="M-8 -12h16v24l-8-6-8 6z" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/>',
    "bug": '<g fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"><rect x="-6" y="-6" width="12" height="16" rx="6"/><path d="M-6 0h-6M6 0h6M-6 6l-5 4M6 6l5 4M-5 -4l-5-4M5 -4l5-4M-3 -9l-2-4M3 -9l2-4"/></g>',
    "chat": '<path d="M-12 -10h24v15h-14l-7 6v-6h-3z" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/>',
    "heart": '<path d="M0 12C-14 3 -14 -7 -7 -10c3.5-1.5 6 0 7 2.5c1-2.5 3.5-4 7-2.5c7 3 7 13-7 22z" fill="#fff"/>',
    "book": '<g fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"><path d="M0 -8c-4-3-8-3-12-2v19c4-1 8-1 12 2c4-3 8-3 12-2v-19c-4-1-8-1-12 2zM0 -8v19"/></g>',
    "globe": '<g fill="none" stroke="#fff" stroke-width="2.3"><circle r="12"/><ellipse rx="5" ry="12"/><path d="M-12 0h24M-10 -6h20M-10 6h20"/></g>',
    "back": '<path d="M5 -10l-10 10 10 10" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
}

COLORS = {  # top, bottom, side edge (makes the button look raised)
    "blue": ("#2f7bff", "#1d5fe6", "#123f9e"),
    "red": ("#f4502f", "#dc2f2f", "#951c22"),
    "amber": ("#d98207", "#bd6a04", "#804503"),
    "slate": ("#566579", "#42505f", "#272f3a"),
    "violet": ("#8247ee", "#6d2fd6", "#46198f"),
    "green": ("#12924a", "#0c7a45", "#074f2d"),
}

SIZES = {  # height, title px, sub px, icon radius, icon scale, edge, arrow radius
    "lg": (76, 19, 13.5, 19, 1.0, 6, 14),
    "md": (60, 15.5, 11.5, 15, 0.8, 5, 11),
    "sm": (44, 14, 0, 12, 0.62, 4, 9),
}


def button(name, size, color, icon, title, sub="", rtl=False, min_w=0):
    h, ts, ss, r, sc, edge, ar = SIZES[size]
    arrow = icon != "back"
    pad = 10 + r * 2 + (12 if sub else 10)
    tw = max(text_w(title, ts, True), text_w(sub, ss, False) if sub else 0)
    if rtl:
        tw *= 1.12  # Arabic script renders wider than measured
    w = max(min_w, int(pad + tw + (ar * 2 + 15 + 14 + (6 if sub else 0) if arrow else 22)))
    c1, c2, c3 = COLORS[color]
    face = h - 4 - edge  # height of the front side
    cy = 2 + face / 2
    cx = w - (10 + r) - 4 if rtl else 10 + r + 4
    tx = w - pad if rtl else pad
    ax = ar + 15 if rtl else w - ar - 15
    anchor = 'direction="rtl" text-anchor="start"' if rtl else ""
    if sub:
        t_y, s_y = cy - 3 + ts * 0.15, cy + ss + 4
        texts = (f'<text x="{tx}" y="{t_y:.1f}" {anchor} fill="#fff" font-family="{FONT}" font-size="{ts}" font-weight="700">{escape(title)}</text>\n'
                 f'<text x="{tx}" y="{s_y:.1f}" {anchor} fill="#fff" font-family="{FONT}" font-size="{ss}">{escape(sub)}</text>')
    else:
        texts = f'<text x="{tx}" y="{cy + ts * 0.36:.1f}" {anchor} fill="#fff" font-family="{FONT}" font-size="{ts}" font-weight="700">{escape(title)}</text>'
    rr = 16 if size == "lg" else (13 if size == "md" else 11)
    k = ar / 14 * (-1 if rtl else 1)
    arrow_svg = (f'<circle cx="{ax}" cy="{cy}" r="{ar}" fill="#fff"/>\n'
                 f'<path transform="translate({ax} {cy}) scale({k:.3f} {abs(k):.3f})" d="M-2.5 -6L3.5 0L-2.5 6" fill="none" stroke="{c2}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>') if arrow else ""
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title + (' – ' + sub if sub else ''))}">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>
<rect x="2" y="{2 + edge}" width="{w - 4}" height="{face}" rx="{rr}" fill="{c3}"/>
<rect x="2" y="2" width="{w - 4}" height="{face}" rx="{rr}" fill="url(#g)"/>
<rect x="2.75" y="2.75" width="{w - 5.5}" height="{face - 1.5}" rx="{rr - .75}" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="1.5"/>
<g transform="translate({cx} {cy}) scale({sc})">{ICONS[icon]}</g>
{texts}
{arrow_svg}
</svg>
'''
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")


# name, size, color, icon, title, subtitle
RU = [
    ("free-ru", "lg", "blue", "bolt", "Подключить VPN", "Автообновление каждые 2 часа", False, 376),
    ("stable-ru", "lg", "red", "rocket", "VPN часто отключается?", "Попробуйте альтернативу", False, 376),
    ("star-ru", "lg", "amber", "star", "Сохранить VPN на будущее", "Поставьте звезду, чтобы не потерять проект"),
    ("stable-md-ru", "md", "red", "rocket", "VPN часто отключается?", "Попробуйте альтернативу"),
    ("save-star-ru", "md", "amber", "star", "Сохранить VPN на будущее", "Поставьте звезду, чтобы не потерять проект"),
    ("save-fork-ru", "md", "slate", "fork", "Сохранить через Fork", "Своя копия на случай блокировки"),
    ("save-bookmark-ru", "md", "slate", "bookmark", "Добавить в закладки", "Ссылка всегда под рукой"),
    ("issue-ru", "md", "violet", "bug", "Сообщить о проблеме", "Создать Issue на GitHub"),
    ("discuss-ru", "md", "green", "chat", "Открыть Discussions", "Вопросы, советы, идеи"),
    ("review-ru", "md", "green", "heart", "Оставить отзыв", "Что работает, а что нет"),
    ("docs-ru", "sm", "slate", "book", "Все инструкции"),
    ("back-ru", "sm", "slate", "back", "На главную"),
    ("site-ru", "sm", "blue", "globe", "Сайт проекта"),
    ("free-sm-ru", "sm", "blue", "bolt", "Подключить VPN"),
    ("star-sm-ru", "sm", "amber", "star", "Сохранить на будущее"),
]

FOREIGN = {
    "en": dict(free=("Get free VPN configs", "No sign-up, no payment"), star=("Save it for later", "Star it so you don't lose the project"),
               issue=("Report a problem", "Open an issue on GitHub"), docs="All guides", back="Back to main page", site="Project website",
               freesm="Free subscription", starsm="Save for later"),
    "zh": dict(free=("获取免费节点", "无需注册，无需付费"), star=("收藏以备后用", "点 Star，以免找不到项目"), issue=("反馈问题", "在 GitHub 提交 Issue")),
    "fa": dict(free=("دریافت کانفیگ رایگان", "بدون ثبت‌نام و پرداخت"), star=("ذخیره برای بعد", "با ستاره، پروژه را گم نکنید"), issue=("گزارش مشکل", "ثبت Issue در GitHub"), rtl=True),
    "tr": dict(free=("Ücretsiz VPN al", "Kayıt ve ödeme yok"), star=("Sonrası için kaydet", "Yıldız ver, projeyi kaybetme"), issue=("Sorun bildir", "GitHub'da Issue aç")),
    "ar": dict(free=("احصل على VPN مجاني", "بدون تسجيل أو دفع"), star=("احفظه لوقت لاحق", "أضف نجمة كي لا تفقد المشروع"), issue=("الإبلاغ عن مشكلة", "افتح Issue على GitHub"), rtl=True),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for spec in RU:
        button(*spec)
    for code, t in FOREIGN.items():
        rtl = t.get("rtl", False)
        button(f"free-{code}", "lg", "blue", "bolt", *t["free"], rtl=rtl)
        button(f"star-{code}", "lg", "amber", "star", *t["star"], rtl=rtl)
        button(f"issue-{code}", "md", "violet", "bug", *t["issue"], rtl=rtl)
        if "docs" in t:
            button(f"docs-{code}", "sm", "slate", "book", t["docs"])
            button(f"back-{code}", "sm", "slate", "back", t["back"])
            button(f"site-{code}", "sm", "blue", "globe", t["site"])
            button(f"free-sm-{code}", "sm", "blue", "bolt", t["freesm"])
            button(f"star-sm-{code}", "sm", "amber", "star", t["starsm"])
    print("buttons:", len(list(OUT.glob("*.svg"))))


if __name__ == "__main__":
    main()
