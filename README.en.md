<p align="center">
<a href="README.md">🇷🇺 Русский</a>
&nbsp; · &nbsp;
<strong>🇬🇧 English</strong>
&nbsp; · &nbsp;
<a href="README.zh.md">🇨🇳 中文</a>
&nbsp; · &nbsp;
<a href="README.fa.md">🇮🇷 فارسی</a>
&nbsp; · &nbsp;
<a href="README.tr.md">🇹🇷 Türkçe</a>
&nbsp; · &nbsp;
<a href="README.ar.md">🇸🇦 العربية</a>
</p>

<div align="center">

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/logo/logo-dark.svg"><img src="assets/logo/logo.svg" alt="vpn-free-russia" height="56"></picture></p>

# 🌍 Free VPN Configs — VLESS Reality, Hysteria2, Trojan for censored networks

**Free public V2Ray / Xray subscriptions: VLESS Reality, Hysteria2, Trojan, VMess, Shadowsocks and TUIC — collected from open sources, deduplicated and TCP-checked every ~2 hours.**

<p>
<a href="https://aviamastersgh.github.io/vpn-free-russia/en/import/?auto=1&list=ru"><img src="assets/buttons/free-en.svg" alt="Get free VPN configs — No sign-up, no payment" height="76"></a>
<a href="https://github.com/aviamastersgh/vpn-free-russia"><img src="assets/buttons/star-en.svg" alt=" Support the project — Free for you, important for us" height="76"></a>
</p>

<p><a href="https://github.com/aviamastersgh/vpn-free-russia"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badges/stars-en-dark.svg"><img src="assets/badges/stars-en-light.svg" alt="GitHub stars" height="40"></picture></a></p>
<p><a href="status.json"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badges/stats-en-dark.svg"><img src="assets/badges/stats-en-light.svg" alt="Live stats: status.json" height="62"></picture></a></p>

<sub>Works with **v2rayNG, Hiddify, Karing, NekoBox, v2rayN, Streisand, v2Box** and other Xray / sing-box clients. For users in China, Iran, Turkey, the Middle East, Russia and other restricted networks.</sub>

</div>

---

## ⚡ Quick start

**1. Copy the subscription URL**

```text
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt
```

Second step – if the main list has too few working servers:

```text
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/all_configs.txt
```

**2. Add it to your client:** `+` → *Import from clipboard* / *Add subscription*.

**3. Update the subscription, run a real-delay test and pick the fastest server.** If one server fails, try the next — public servers change all the time.

## 📂 Subscription files

| File | What it is | Link |
|---|---|---|
| `ru_configs.txt` | Main list. Servers on Russian IP ranges picked for allowlist-restricted networks | [raw](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt) |
| `all_configs.txt` | Second step: full deduplicated pool (~11,000), Russian servers first | [raw](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/all_configs.txt) |
| `verified_configs.txt` | TCP-checked servers only (up to 500) | [raw](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/verified_configs.txt) |

Scan inside the VPN app (“+”, then the QR scanner). A regular camera only shows text.

<details>
<summary>QR code – <code>ru_configs.txt</code></summary>
<br>
<img src="site/assets/qr/ru.svg" width="200" alt="QR code – ru_configs.txt">
</details>

<details>
<summary>QR code – <code>all_configs.txt</code></summary>
<br>
<img src="site/assets/qr/all.svg" width="200" alt="QR code – all_configs.txt">
</details>

<details>
<summary>QR code – <code>verified_configs.txt</code></summary>
<br>
<img src="site/assets/qr/verified.svg" width="200" alt="QR code – verified_configs.txt">
</details>

## 🪞 Mirrors (if raw.githubusercontent.com is blocked)

```text
https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/ru_configs.txt
https://raw.githack.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt
https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/verified_configs.txt
https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/all_configs.txt
```

Mirrors may also be blocked in some networks; keep several URLs in your client.

## 🧩 Clients

| Client | Platforms | Download |
|---|---|---|
| **v2rayNG** | Android | [GitHub](https://github.com/2dust/v2rayNG/releases) |
| **Hiddify** | Android / iOS / Windows / macOS / Linux | [GitHub](https://github.com/hiddify/hiddify-next/releases) |
| **Karing** | Android / iOS / Windows / macOS | [GitHub](https://github.com/KaringX/karing/releases) · [App Store](https://apps.apple.com/us/app/karing/id6472431552) |
| **NekoBox** | Android | [GitHub](https://github.com/MatsuriDayo/NekoBoxForAndroid/releases) |
| **v2rayN** | Windows / macOS / Linux | [GitHub](https://github.com/2dust/v2rayN/releases) |
| **Streisand** | iOS | [App Store](https://apps.apple.com/us/app/streisand/id6450534064) |
| **v2Box** | iOS | [App Store](https://apps.apple.com/us/app/v2box-v2ray-client/id6446814690) |

## 🌐 Tips for restricted networks

- **VLESS Reality** and **Hysteria2** usually survive DPI better than plain VMess / Shadowsocks.
- Enable **automatic subscription updates** (every few hours) — dead servers drop out on their own.
- Use **real delay** (URL test) rather than TCP ping to choose a server.
- If the subscription URL itself does not open, use a mirror above or download the `.txt` file and import it manually.
- Public servers are **not** suitable for banking, work accounts or anything sensitive.

## 🔬 How configs are checked

Every ~2 hours GitHub Actions collects configs from public sources, removes duplicates and broken lines, and checks whether each server's `host:port` accepts a **TCP connection**. Up to 500 such configs go to `verified_configs.txt`.

A TCP check **does not prove** the VPN protocol works, and it runs from GitHub's servers — not from your country. Speed, privacy and availability in your network are not guaranteed. Live numbers: [`status.json`](status.json).

## ❓ FAQ

<details><summary><strong>Is it really free?</strong></summary>

Yes. The lists are public, there is no sign-up or payment.
</details>

<details><summary><strong>Why do servers stop working?</strong></summary>

Public servers are shared by many people, get overloaded or blocked. The list is refreshed automatically — update the subscription in your client.
</details>

<details><summary><strong>Is it safe and anonymous?</strong></summary>

No public VPN can promise that. Do not send sensitive data through unknown servers.
</details>

<details><summary><strong>Where can I get a free V2Ray / VLESS subscription link?</strong></summary>

Copy `ru_configs.txt` from the quick start above – it is a standard subscription URL that v2rayNG, Hiddify, Karing, NekoBox and v2rayN import directly. It refreshes about every 2 hours.
</details>

<details><summary><strong>How do I add the subscription to Hiddify?</strong></summary>

Copy the URL, open Hiddify, tap `+` → *Add from clipboard*, then update the profile and pick a server with the lowest real delay.
</details>

<details><summary><strong>Which protocol works best against DPI?</strong></summary>

Usually VLESS Reality and Hysteria2: Reality disguises traffic as a regular HTTPS website, Hysteria2 runs over QUIC. Plain VMess and Shadowsocks are detected more often.
</details>

<p align="center">
<a href="https://github.com/aviamastersgh/vpn-free-russia/issues/new"><img src="assets/buttons/issue-en.svg" alt="Report a problem" height="60"></a>
</p>

## ⭐ If it helped — star the repo

Stars push the project up in GitHub search, so more people in restricted networks can find it.

<p align="center">
<a href="https://github.com/aviamastersgh/vpn-free-russia"><img src="assets/buttons/star-en.svg" alt=" Support the project" height="76"></a>
</p>
<p align="center"><sub>The ★ Star button is at the top right of the repository page.</sub></p>

## 🗂️ Sources

1. [barry-far/V2ray-Configs](https://github.com/barry-far/V2ray-Configs)
2. [mahdibland/V2RayAggregator](https://github.com/mahdibland/V2RayAggregator)
3. [igareck/vpn-configs-for-russia](https://github.com/igareck/vpn-configs-for-russia)
4. [Pawdroid/Free-servers](https://github.com/Pawdroid/Free-servers)
5. [peasoft/NoMoreWalls](https://github.com/peasoft/NoMoreWalls)
6. [freefq/free](https://github.com/freefq/free)
7. [ermaozi/get_subscribe](https://github.com/ermaozi/get_subscribe)
8. [aiboboxx/v2rayfree](https://github.com/aiboboxx/v2rayfree)

We do not own these third-party servers and cannot guarantee their availability.

## ⚠️ Disclaimer

Provided “as is”, for access to information. Check the laws of your country before using VPN. Never publish private keys or personal data here.


---

<p align="center">
<a href="https://aviamastersgh.github.io/vpn-free-russia/">🌐 Website</a> · <a href="README.md">🇷🇺 Russian version (main)</a> · <a href="https://github.com/aviamastersgh/mtproto-free-russia">MTProto proxy</a>
</p>
