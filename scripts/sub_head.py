"""Lines at the top of every subscription file that VPN apps show to the user.

Happ and INCY show the title, the announcement and both links; Hiddify shows the
title and the links and reads only the first ten lines, so this block goes first.
Happ limits: title 25 characters, announcement 200.
"""
import base64
import json

SITE = "https://aviamastersgh.github.io/vpn-free-russia/"
# Straight to Telegram, not through /go/sub/: then Happ draws the Telegram icon.
BOT = "https://t.me/NosokVPNBot?start=partner_p1_UAkMu8Tkt2ADfJufdfA"
ANNOUNCE = {
    "ru": "Не подключается? Обнови подписку и выбери другой сервер. Нужен стабильный VPN для видео и звонков? Жми на самолётик справа ↗",
    "en": "Not connecting? Refresh the subscription and pick another server. Need a stable VPN for video and calls? Tap the paper plane on the right ↗",
}
TITLES = {
    "ru_configs.txt": ("ru", "Free VPN: белые списки"),
    "all_configs.txt": ("ru", "Free VPN: все серверы"),
    "verified_configs.txt": ("ru", "Free VPN: проверенные"),
    "top100_configs.txt": ("ru", "Free VPN: топ-100"),
    "happ_configs.txt": ("ru", "Free VPN: Happ и обход"),
    "iran_configs.txt": ("en", "Free VPN: Iran"),
    "china_configs.txt": ("en", "Free VPN: China"),
    "turkey_configs.txt": ("en", "Free VPN: Turkey"),
    "arab_configs.txt": ("en", "Free VPN: Arab"),
}


def sub_head(name):
    lang, title = TITLES[name]
    return (f"#profile-title: {title}\n"
            f"#announce: {ANNOUNCE[lang]}\n"
            f"#support-url: {BOT}\n"
            f"#profile-web-page-url: {SITE}\n"
            "#profile-update-interval: 3\n")


# Happ turns this profile on by itself: Russian sites go directly, the rest through the VPN.
# The geo files are the default ones of Happ.
GEO = "https://github.com/Loyalsoldier/v2ray-rules-dat/releases/latest/download/"
HAPP_ROUTING = {
    "Name": "vpn-free-russia",
    "GlobalProxy": "true",
    "UseChunkFiles": "true",  # only the needed parts of the geo files: on iOS the core has 50 MB of memory
    "RemoteDns": "8.8.8.8",
    "DomesticDns": "77.88.8.8",
    "RemoteDNSType": "DoH",
    "RemoteDNSDomain": "https://8.8.8.8/dns-query",
    "RemoteDNSIP": "8.8.8.8",
    "DomesticDNSType": "DoH",
    "DomesticDNSDomain": "https://77.88.8.8/dns-query",
    "DomesticDNSIP": "77.88.8.8",
    "Geoipurl": GEO + "geoip.dat",
    "Geositeurl": GEO + "geosite.dat",
    "LastUpdated": "1798845595",  # change only together with the profile: a new date makes the app download the files again
    "DnsHosts": {},
    "RouteOrder": "block-proxy-direct",
    "DirectSites": ["geosite:private", "geosite:category-ru"],
    "DirectIp": ["geoip:private", "geoip:ru"],
    "ProxySites": [],
    "ProxyIp": [],
    "BlockSites": [],
    "BlockIp": [],
    "DomainStrategy": "IPIfNonMatch",
    "FakeDNS": "false",
}


def happ_routing():
    return "happ://routing/onadd/" + base64.b64encode(json.dumps(HAPP_ROUTING).encode()).decode()
