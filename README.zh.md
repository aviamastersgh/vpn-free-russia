<p align="center">
<a href="README.md">🇷🇺 Русский</a>
&nbsp; · &nbsp;
<a href="README.en.md">🇬🇧 English</a>
&nbsp; · &nbsp;
<strong>🇨🇳 中文</strong>
&nbsp; · &nbsp;
<a href="README.fa.md">🇮🇷 فارسی</a>
&nbsp; · &nbsp;
<a href="README.tr.md">🇹🇷 Türkçe</a>
&nbsp; · &nbsp;
<a href="README.ar.md">🇸🇦 العربية</a>
</p>

<div align="center">

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/logo/logo-dark.svg"><img src="assets/logo/logo.svg" alt="vpn-free-russia" height="56"></picture></p>

# 🇨🇳 免费 VPN 节点订阅 — VLESS Reality / Hysteria2 / Trojan · 翻墙机场替代

**免费公共 V2Ray / Xray 订阅：VLESS Reality、Hysteria2、Trojan、VMess、Shadowsocks、TUIC。从公开来源收集、去重，约每 2 小时进行一次 TCP 检测。**

<p>
<a href="https://aviamastersgh.github.io/vpn-free-russia/zh/import/?auto=1&list=ru"><img src="assets/buttons/free-zh.svg" alt="获取免费节点 — 无需注册，无需付费" height="76"></a>
<a href="https://github.com/aviamastersgh/vpn-free-russia"><img src="assets/buttons/star-zh.svg" alt=" 支持本项目 — 对你免费，对我们很重要" height="76"></a>
</p>

<p><a href="https://github.com/aviamastersgh/vpn-free-russia"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badges/stars-zh-dark.svg"><img src="assets/badges/stars-zh-light.svg" alt="GitHub stars" height="40"></picture></a></p>
<p><a href="status.json"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badges/stats-zh-dark.svg"><img src="assets/badges/stats-zh-light.svg" alt="Live stats: status.json" height="62"></picture></a></p>

<sub>支持 **v2rayN、v2rayNG、Hiddify、Karing、NekoBox、Streisand、v2Box** 等 Xray / sing-box 客户端。</sub>

</div>

---

## ⚡ 快速开始

**1. 复制订阅链接**

```text
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt
```

第二步——如果主列表可用节点太少：

```text
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/all_configs.txt
```

**2. 导入客户端：** `+` → *从剪贴板导入* / *添加订阅*。

**3. 更新订阅，进行真连接延迟测试，选择最快的节点。** 一个节点不通就换下一个——公共节点变化很快。

## 📂 订阅文件

| 文件 | 说明 | 链接 |
|---|---|---|
| `ru_configs.txt` | 主列表。为白名单受限网络挑选的俄罗斯 IP 段节点 | [raw](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt) |
| `all_configs.txt` | 第二步：完整去重节点池（约 11000 个），俄罗斯节点在前 | [raw](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/all_configs.txt) |
| `verified_configs.txt` | 仅通过 TCP 检测的节点（最多 500 个） | [raw](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/verified_configs.txt) |

请在 VPN 应用内扫描（点击“+”，再选择扫描二维码）。普通相机只会显示文本。

<details>
<summary>二维码 – <code>ru_configs.txt</code></summary>
<br>
<img src="site/assets/qr/ru.svg" width="200" alt="二维码 – ru_configs.txt">
</details>

<details>
<summary>二维码 – <code>all_configs.txt</code></summary>
<br>
<img src="site/assets/qr/all.svg" width="200" alt="二维码 – all_configs.txt">
</details>

<details>
<summary>二维码 – <code>verified_configs.txt</code></summary>
<br>
<img src="site/assets/qr/verified.svg" width="200" alt="二维码 – verified_configs.txt">
</details>

## 🪞 镜像（raw.githubusercontent.com 被墙时使用）

```text
https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/ru_configs.txt
https://raw.githack.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt
https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/verified_configs.txt
https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/all_configs.txt
```

镜像在部分网络中也可能被封锁，建议在客户端里同时保存多个订阅地址。

## 🧩 客户端

| 客户端 | 平台 | 下载 |
|---|---|---|
| **v2rayNG** | Android | [GitHub](https://github.com/2dust/v2rayNG/releases) |
| **Hiddify** | Android / iOS / Windows / macOS / Linux | [GitHub](https://github.com/hiddify/hiddify-next/releases) |
| **Karing** | Android / iOS / Windows / macOS | [GitHub](https://github.com/KaringX/karing/releases) · [App Store](https://apps.apple.com/us/app/karing/id6472431552) |
| **NekoBox** | Android | [GitHub](https://github.com/MatsuriDayo/NekoBoxForAndroid/releases) |
| **v2rayN** | Windows / macOS / Linux | [GitHub](https://github.com/2dust/v2rayN/releases) |
| **Streisand** | iOS | [App Store](https://apps.apple.com/us/app/streisand/id6450534064) |
| **v2Box** | iOS | [App Store](https://apps.apple.com/us/app/v2box-v2ray-client/id6446814690) |

## 🌐 在中国使用的建议

- 面对 GFW 的识别，**VLESS Reality**、**Hysteria2**、**Trojan** 通常比普通 VMess / Shadowsocks 更稳定。
- 打开 **订阅自动更新**（每几小时一次），失效节点会自动移除。
- 用 **真连接延迟**（URL Test）选节点，不要只看 TCP ping。
- 晚高峰拥堵时多换几个节点；敏感时期公共节点失效会更快。
- `raw.githubusercontent.com` 在国内通常无法访问，请使用上面的 **jsDelivr / githack 镜像**，或下载 `.txt` 手动导入。
- 公共节点**不适合**网银、工作账号等敏感用途。

## 🔬 检测方式

GitHub Actions 约每 2 小时从公开来源收集节点，去除重复和损坏的行，并检测每个节点的 `host:port` 是否能建立 **TCP 连接**，最多 500 个写入 `verified_configs.txt`。

TCP 检测**不能证明**代理协议可用，而且检测在 GitHub 的服务器上进行，并非在中国境内。速度、隐私以及在你网络中的可用性均无保证。实时数据见 [`status.json`](status.json)。

## ❓ 常见问题

<details><summary><strong>真的免费吗？</strong></summary>

是的。订阅公开，无需注册或付费。
</details>

<details><summary><strong>为什么节点会失效？</strong></summary>

公共节点被很多人共用，容易拥堵或被封。列表会自动刷新，请在客户端中更新订阅。
</details>

<details><summary><strong>安全吗？匿名吗？</strong></summary>

任何公共节点都无法保证。不要通过陌生节点传输敏感数据。
</details>

<details><summary><strong>免费节点多久更新一次？</strong></summary>

约每 2 小时自动更新一次。在客户端中打开订阅自动更新即可获取最新节点。
</details>

<details><summary><strong>v2rayN 怎么导入订阅？</strong></summary>

复制订阅链接，在 v2rayN 中打开 *订阅分组* → *订阅分组设置*，添加链接后执行 *更新订阅*，再用真连接延迟测试选择节点。
</details>

<details><summary><strong>免费节点和机场有什么区别？</strong></summary>

机场是付费服务，节点稳定、速度有保障；本项目是公共免费节点，适合临时使用和备用，节点会经常变化。
</details>

<p align="center">
<a href="https://github.com/aviamastersgh/vpn-free-russia/issues/new"><img src="assets/buttons/issue-zh.svg" alt="反馈问题" height="60"></a>
</p>

## ⭐ 有帮助的话，请点个 Star

Star 能让项目在 GitHub 搜索中排名更靠前，帮助更多人找到它。

<p align="center">
<a href="https://github.com/aviamastersgh/vpn-free-russia"><img src="assets/buttons/star-zh.svg" alt=" 支持本项目" height="76"></a>
</p>
<p align="center"><sub>★ Star 按钮在仓库页面右上角。</sub></p>

## 🗂️ 节点来源

1. [barry-far/V2ray-Configs](https://github.com/barry-far/V2ray-Configs)
2. [mahdibland/V2RayAggregator](https://github.com/mahdibland/V2RayAggregator)
3. [igareck/vpn-configs-for-russia](https://github.com/igareck/vpn-configs-for-russia)
4. [Pawdroid/Free-servers](https://github.com/Pawdroid/Free-servers)
5. [peasoft/NoMoreWalls](https://github.com/peasoft/NoMoreWalls)
6. [freefq/free](https://github.com/freefq/free)
7. [ermaozi/get_subscribe](https://github.com/ermaozi/get_subscribe)
8. [aiboboxx/v2rayfree](https://github.com/aiboboxx/v2rayfree)

这些第三方服务器不属于本项目，无法保证其可用性。

## ⚠️ 免责声明

按“原样”提供。使用前请了解当地法律。请勿在此发布私钥或个人信息。


---

<p align="center">
<a href="https://aviamastersgh.github.io/vpn-free-russia/">🌐 网站</a> · <a href="README.md">🇷🇺 俄语主版本</a> · <a href="https://github.com/aviamastersgh/mtproto-free-russia">MTProto proxy</a>
</p>
