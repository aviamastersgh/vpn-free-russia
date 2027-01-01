"""Lines at the top of every subscription file that VPN apps show to the user.

Happ and INCY show the title, the announcement and both links; Hiddify shows the
title and the links and reads only the first ten lines, so this block goes first.
Happ limits: title 25 characters, announcement 200.
"""
SITE = "https://aviamastersgh.github.io/vpn-free-russia/"
ANNOUNCE = {
    "ru": "Нужен стабильный VPN для видео и звонков? Жми на значок поддержки",
    "en": "Need a stable VPN for video and calls? Tap the support icon",
}
TITLES = {
    "ru_configs.txt": ("ru", "Free VPN: белые списки"),
    "all_configs.txt": ("ru", "Free VPN: все серверы"),
    "verified_configs.txt": ("ru", "Free VPN: проверенные"),
    "top100_configs.txt": ("ru", "Free VPN: топ-100"),
    "iran_configs.txt": ("en", "Free VPN: Iran"),
    "china_configs.txt": ("en", "Free VPN: China"),
    "turkey_configs.txt": ("en", "Free VPN: Turkey"),
    "arab_configs.txt": ("en", "Free VPN: Arab"),
}


def sub_head(name):
    lang, title = TITLES[name]
    return (f"#profile-title: {title}\n"
            f"#announce: {ANNOUNCE[lang]}\n"
            f"#support-url: {SITE}go/sub/\n"
            f"#profile-web-page-url: {SITE}\n"
            "#profile-update-interval: 3\n")
