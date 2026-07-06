<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:764ba2,100:667eea&height=200&section=header&text=🔓%20Free%20VPN%20Russia&fontSize=42&fontColor=ffffff&fontAlignY=20&desc=Free%20VPN%20configs%20%7C%20Updated%20every%206%20hours&descAlignY=58&descSize=16&descColor=aaaacc"/>
  <source media="(prefers-color-scheme: light)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:667eea,100:764ba2&height=200&section=header&text=🔓%20Free%20VPN%20Russia&fontSize=42&fontColor=ffffff&fontAlignY=38&desc=Free%20VPN%20configs%20%7C%20Updated%20every%206%20hours&descAlignY=58&descSize=16&descColor=f0e6ff"/>
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:667eea,100:764ba2&height=200&section=header&text=🔓%20Free%20VPN%20Russia&fontSize=42&fontColor=ffffff&fontAlignY=38&desc=Free%20VPN%20configs%20%7C%20Updated%20every%206%20hours&descAlignY=58&descSize=16&descColor=f0e6ff" alt="Free VPN Russia — free VPN configs for Russia 2025-2026, supports Happ, Incy, v2rayNG"/>
</picture>

<br/>

<!-- LANG_SWITCH_START -->
<a href="README.ru.md"><img src="https://img.shields.io/badge/🇷🇺_Русский-4C8BF5?style=for-the-badge" alt="Русский"/></a>
<a href="README.en.md"><img src="https://img.shields.io/badge/🇬🇧_English-selected-2ea44f?style=for-the-badge" alt="English"/></a>
<a href="README.ar.md"><img src="https://img.shields.io/badge/🇸🇦_العربية-4C8BF5?style=for-the-badge" alt="العربية"/></a>
<a href="README.zh.md"><img src="https://img.shields.io/badge/🇨🇳_中文-4C8BF5?style=for-the-badge" alt="中文"/></a>
<!-- LANG_SWITCH_END -->

<br/><br/>

<!-- STATS_START -->
<a href="https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/all_configs.txt"><img src="https://img.shields.io/badge/All_configs-732-4C8BF5?style=for-the-badge&logo=server&logoColor=white" alt="All configs"/></a>
<a href="https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/verified_configs.txt"><img src="https://img.shields.io/badge/Verified-500-2ea44f?style=for-the-badge&logo=checkmarx&logoColor=white" alt="Verified configs"/></a>
<a href="https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt"><img src="https://img.shields.io/badge/RU_bypass-69-2ea44f?style=for-the-badge&logo=checkmarx&logoColor=white" alt="RU configs"/></a>
<img src="https://img.shields.io/badge/Updated-2026_07_06_15%3A00_UTC-f97316?style=for-the-badge&logo=clockify&logoColor=white" alt="Updated"/>
<!-- STATS_END -->

<a href="https://t.me/NosokVPNBot?start=partner_p1_UAkMu8Tkt2ADfJufdfA"><img src="https://img.shields.io/badge/Telegram-@NosokVpnBot-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram VPN bot"/></a>
<a href="https://github.com/aviamastersgh/vpn-free-russia"><img src="https://img.shields.io/github/stars/aviamastersgh/vpn-free-russia?style=for-the-badge&color=yellow" alt="Stars"/></a>

<br/><br/>

**VLESS · VMess · Shadowsocks · Trojan · Hysteria2 · TUIC**

*Free VPN configs for Russia · Bypass Roskomnadzor (RKN) blocks · Works with Happ, Incy, v2ray*

</div>

---

## 📑 Contents

- [About the project](#-about-the-project)
- [Three files — what's the difference](#-three-files--whats-the-difference)
- [Quick connect](#-quick-connect)
- [Which file do I need](#-which-file-do-i-need)
- [Client instructions](#-how-to-add-configs-to-a-client--step-by-step)
- [Supported clients](#-supported-clients)
- [Stable VPN — personal key](#-stable-vpn--personal-key)
- [Protocols](#-supported-protocols)
- [FAQ](#-faq)
- [Mirrors](#-mirrors-if-github-is-blocked)
- [Sources](#-config-sources)
- [Disclaimer](#️-disclaimer)

---

## 💙 Support the project
**This project runs purely on enthusiasm and donations. Server testing, verification time, mirrors, faster updates — all of that costs money and effort.**
If these configs helped you today, a small donation would be very welcome ❤️

The easiest ways:
- USDT (TRC-20) → ```TLkat7EH1LZ6aZB3nQ3yScJD1a9CSkYV1d```
- Solana (SOL) → ```H8dJ9wJmCzYqBjvPW5fXkA8dTFngmpvLfNvQcn2mJGdS```
- Bitcoin → ```bc1q376tjzk663f3kkrkvtgnqy2p9xat5klk5dytag```
> Even a small amount from many people means stable updates and new mirrors.
Thank you! 🙏

Also, please star ⭐ the repo and share it with anyone who needs a free VPN for Russia.

<a href="https://github.com/aviamastersgh/vpn-free-russia"><img src="https://img.shields.io/github/stars/aviamastersgh/vpn-free-russia?style=social" alt="Stars"/></a>

---

## 📖 About the project

This repository is a **public free VPN config aggregator** for servers that work inside Russia to bypass Roskomnadzor (RKN) blocks.

Every **6 hours** a script automatically:
- 📥 Downloads configs from ~15 open sources
- 🔍 Removes duplicates
- ✅ Checks TCP reachability of every server
- 📤 Publishes three files with the latest results

No registration. No accounts. Just copy a link and paste it into your client.

If you need stability without relying on the shared pool, see [«Stable VPN — personal key»](#-stable-vpn--personal-key).

---

## 📂 Three files — what's the difference?

This is the most common question from newcomers. Here's the simple explanation:

### `all_configs.txt` — everything found

Contains **all** configs found across all sources after deduplication. Some of them may not work right now — servers get overloaded, taken down, or blocked.

➡️ **Use this when:** you have time to test servers yourself, or the standard file isn't helping.

```
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/all_configs.txt
```

### `verified_configs.txt` — working only ✅ (recommended)

Only configs that had a successful **real TCP connection** at the time of the check are kept.

➡️ **Use this when:** in most cases — this is the best starting point.

```
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/verified_configs.txt
```

### `ru_configs.txt` — allowlist bypass ⚠️

For those on **mobile data with strict restrictions** (Megafon, MTS, Beeline, T2, Yota, etc. in allowlist mode). Contains configs using Russian IP ranges (CIDR blocks) that stay reachable even under the strictest carrier restrictions. Published without a TCP check — sourced from a trusted provider.

➡️ **Use this when:** `verified_configs.txt` doesn't help, your connection is in allowlist mode, and only Yandex/VK/Gosuslugi load.

```
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt
```

### Comparison table

| File | Amount | Checked | Who it's for |
|------|-----------|----------|----------|
| `all_configs.txt` | Maximum | ❌ No | I want choice, I'll test myself |
| `verified_configs.txt` | Fewer | ✅ TCP check | **Most users** |
| `ru_configs.txt` | ~50–150 | ⚠️ Unchecked | Mobile with allowlist restrictions |

---

## ⚡ Quick connect

Copy the link you need and add it to any VPN client as a subscription:

**Recommended (working servers):**
```
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/verified_configs.txt
```

**All configs:**
```
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/all_configs.txt
```

**Allowlist bypass (mobile data):**
```
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt
```

**If GitHub is blocked** — use the GitHack mirror:
```
https://raw.githack.com/aviamastersgh/vpn-free-russia/main/verified_configs.txt
```

---

## 🤔 Which file do I need?

**Step 1.** Check whether `google.com` loads without a VPN.

- **Yes** → normal internet (blocklist mode). Use `verified_configs.txt`.
- **No, but Yandex/VK/Gosuslugi work** → allowlist mode. Use `ru_configs.txt`.
- **Nothing loads** → no internet at all — configs won't help.

**Step 2.** Add the link as a subscription in your client (instructions below).

**Step 3.** Run the "Real Delay" test — pick the server with a green number.

---

## 📱 How to add configs to a client — step by step

### Android — v2rayNG

1. Download [v2rayNG](https://github.com/2dust/v2rayNG/releases) from GitHub
2. Open the app → ☰ (menu) → **"Subscription group"**
3. **+** → paste the subscription link → save
4. On the main screen tap **"Update subscriptions"**
5. Select the group → **"Real delay"** (not TCP ping!)
6. Pick the server with the lowest number (green) → ▶️

### Android — Karing

1. Download [Karing](https://github.com/KaringX/karing/releases) from GitHub
2. Add profile → "Add subscription" → paste the link
3. Update interval: 1 hour
4. Settings → "Auto-select" → enable
5. Tap the shield 🛡️ — the client picks the best server itself

### Android — NekoBox

1. Download [NekoBox](https://github.com/MatsuriDayo/NekoBoxForAndroid/releases)
2. Profiles → "Add" → "URL" → paste the link
3. Tap the profile → "Update" → select a server → connect

### iOS — Streisand (free)

1. Install [Streisand](https://apps.apple.com/us/app/streisand/id6450534064) from the App Store
2. **+** → "Import from clipboard" or enter the subscription URL
3. After loading, pick a server → "Connect"

### iOS — Karing (free, recommended)

1. Install [Karing](https://apps.apple.com/us/app/karing/id6472431552) from the App Store
2. Add profile → "Add subscription" → paste the link
3. Enable auto-select

### iOS — v2Box (free)

1. Install [v2Box](https://apps.apple.com/us/app/v2box-v2ray-client/id6446814690) from the App Store
2. Subscriptions → **+** → paste the URL → save → update

### Windows — v2rayN

1. Download [v2rayN](https://github.com/2dust/v2rayN/releases) → unzip → run as administrator
2. Settings → Regional presets → "Russia" → restart
3. Subscription group → group settings → **+** → paste the link
4. Subscription group → "Update without proxy"
5. Select configs → right-click → "Real delay test"
6. Sort by ping → pick the best one → Enter

### Windows — Karing

1. Download [Karing](https://github.com/KaringX/karing/releases) → run as administrator
2. Add profile → "Add subscription" → paste the link → 1-hour interval
3. Settings → Auto-select → 10-min interval, 150ms tolerance
4. Tap the shield 🛡️

---

## 📱 Supported clients

| Client | Platform | Free | Link |
|--------|-----------|-----------|--------|
| **Karing** | Android / iOS / Windows / macOS | ✅ | [GitHub](https://github.com/KaringX/karing/releases) · [iOS](https://apps.apple.com/us/app/karing/id6472431552) |
| **v2rayNG** | Android | ✅ | [GitHub](https://github.com/2dust/v2rayNG/releases) |
| **v2rayN** | Windows / macOS / Linux | ✅ | [GitHub](https://github.com/2dust/v2rayN/releases) |
| **Streisand** | iOS | ✅ | [App Store](https://apps.apple.com/us/app/streisand/id6450534064) |
| **v2Box** | iOS | ✅ | [App Store](https://apps.apple.com/us/app/v2box-v2ray-client/id6446814690) |
| **NekoBox** | Android | ✅ | [GitHub](https://github.com/MatsuriDayo/NekoBoxForAndroid/releases) |
| **Hiddify** | Android / Windows / macOS | ✅ | [GitHub](https://github.com/hiddify/hiddify-next/releases) |
| **Happ** | Android / iOS | ✅ | [Play](https://play.google.com/store/apps/details?id=com.happproxy) · [iOS](https://apps.apple.com/us/app/happ-proxy-utility/id6504287215) |

---

## 🔒 Stable VPN — personal key

Public configs are free, but come with no guarantees: servers get overloaded, change, or slow down sometimes. That's normal for an aggregator of public sources.

If you need stability on a dedicated server, a personal key is available through a Telegram bot:

<div align="center">

### 🤖 [@NosokVPNBot](https://t.me/NosokVPNBot?start=partner_p1_UAkMu8Tkt2ADfJufdfA)

<a href="https://t.me/NosokVPNBot?start=partner_p1_UAkMu8Tkt2ADfJufdfA"><img src="https://img.shields.io/badge/Get_a_stable_VPN-@NosokVpnBot-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Stable VPN Telegram bot"/></a>

*Personal key · Dedicated server · Stable connection*

</div>

---

## 🔒 Supported protocols

| Protocol | Resistance to RKN | Notes |
|----------|-------------------|-------------|
| **VLESS + Reality** | 🥇 Maximum | Disguises traffic as a real HTTPS site |
| **VLESS + XTLS** | 🥇 Maximum | Advanced encryption, invisible to DPI |
| **Trojan** | 🥈 High | Mimics an HTTPS connection |
| **VMess** | 🥉 Medium | Classic, broadly compatible |
| **Shadowsocks** | 🥉 Medium | Fast and lightweight |
| **Hysteria2** | ✅ Good | UDP-based, high speed |
| **TUIC** | ✅ Good | Modern QUIC-based protocol |

---

## ❓ FAQ

<details>
<summary><strong>I added the configs but none of them work. What now?</strong></summary>

1. Make sure you're using `verified_configs.txt`, not `all_configs.txt`
2. Run the "Real delay" test (not TCP ping — it doesn't show actual VPN availability)
3. Try a different client — one client sometimes "doesn't see" configs that another one does
4. On mobile data, try `ru_configs.txt`
5. Refresh the subscription manually — configs update every 6 hours

</details>

<details>
<summary><strong>What's the difference between "TCP ping" and "real delay"?</strong></summary>

**TCP ping** just checks whether a port is open. The server can respond even if the VPN itself doesn't work (port open, but the service is overloaded or down).

**Real delay** — the client actually establishes a VPN connection and checks internet access through it. A green number means the VPN genuinely works.

Always use **real delay** to pick a working server.

</details>

<details>
<summary><strong>Why did the configs work yesterday but not today?</strong></summary>

Free public servers come with no stability guarantees. They can get blocked by RKN, overloaded by too many users, or taken offline by their owner.

That's why subscriptions refresh every 6 hours. Turn on **auto-update** in your client (1–2 hour interval) — that's the most reliable way to always have working configs.

</details>

<details>
<summary><strong>Is it safe to use public VPN configs?</strong></summary>

Public configs are free servers from unknown operators. The main risks: the server owner can theoretically see unencrypted traffic passing through it, and there's no guarantee logging isn't happening.

**Recommendation:** don't send passwords or banking details over public configs. For higher privacy, use a personal key on a dedicated server.

</details>

<details>
<summary><strong>What if GitHub is blocked?</strong></summary>

Use the mirrors — they work even when GitHub is blocked:

| Mirror | How to use |
|---------|-------------------|
| **GitHack** (recommended) | Replace `raw.githubusercontent.com` with `raw.githack.com` in any link above |
| **jsDelivr** | `https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/verified_configs.txt` |

</details>

<details>
<summary><strong>Can I use the configs on a router or multiple devices?</strong></summary>

Yes. **v2rayN** (Windows) and **Karing** (all platforms) support TUN mode, which routes all device traffic through the VPN. For routers, use clients that support Mihomo (Clash Meta) — for example, OpenClash for OpenWrt.

</details>

<details>
<summary><strong>Which protocol should I pick: VLESS, Shadowsocks, or Hysteria2?</strong></summary>

For maximum resistance to RKN blocking — **VLESS + Reality**: it disguises traffic as a connection to a real HTTPS site, making DPI detection much harder. **Hysteria2** is great for speed over UDP-based connections. **Shadowsocks** and **VMess** are older protocols but remain functional and widely supported by clients.

</details>

---

## 🌍 Mirrors (if GitHub is blocked)

| Mirror | `verified_configs.txt` | `all_configs.txt` | `ru_configs.txt` |
|---------|----------------------|-------------------|------------------|
| **GitHack** | [Link](https://raw.githack.com/aviamastersgh/vpn-free-russia/main/verified_configs.txt) | [Link](https://raw.githack.com/aviamastersgh/vpn-free-russia/main/all_configs.txt) | [Link](https://raw.githack.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt) |
| **jsDelivr** | [Link](https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/verified_configs.txt) | [Link](https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/all_configs.txt) | [Link](https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/ru_configs.txt) |

> **GitHack** is a live proxy, always current. **jsDelivr** is a CDN and may cache content for up to 24 hours.

---

## 📋 Config sources

| # | Repository | Protocols |
|---|-------------|-----------|
| 1 | [igareck/vpn-configs-for-russia](https://github.com/igareck/vpn-configs-for-russia) | VLESS, Reality, RU CIDR |
| 2 | [barry-far/V2ray-Configs](https://github.com/barry-far/V2ray-Configs) | VLESS, VMess, SS, Trojan |
| 3 | [mahdibland/V2RayAggregator](https://github.com/mahdibland/V2RayAggregator) | Mix |
| 4 | [Pawdroid/Free-servers](https://github.com/Pawdroid/Free-servers) | Mix |
| 5 | [peasoft/NoMoreWalls](https://github.com/peasoft/NoMoreWalls) | Mix |
| 6 | [freefq/free](https://github.com/freefq/free) | VMess |
| 7 | [ermaozi/get_subscribe](https://github.com/ermaozi/get_subscribe) | Mix |
| 8 | [aiboboxx/v2rayfree](https://github.com/aiboboxx/v2rayfree) | VMess |

> We don't generate or sell servers — we only aggregate and verify public sources.

---

## ‼️ Disclaimer

*The author is not the owner, developer, or provider of the listed VPN configurations. This repository is an independent information aggregator of publicly available data.*

*This material is intended for residents of countries where this information is legal, including for research and educational purposes.*

*The author does not encourage or promote using VPNs to break the law. Responsibility for use rests with the user.*

*Use VPNs only for lawful purposes: protecting personal data, secure remote access, and online privacy.*

*All information is provided "as is" with no guarantee of accuracy or timeliness.*

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:764ba2,100:667eea&height=100&section=footer" alt="footer"/>
