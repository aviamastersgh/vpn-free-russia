<p align="center">
<a href="README.md">🇷🇺 Русский</a>
&nbsp; · &nbsp;
<a href="README.en.md">🇬🇧 English</a>
&nbsp; · &nbsp;
<a href="README.zh.md">🇨🇳 中文</a>
&nbsp; · &nbsp;
<a href="README.fa.md">🇮🇷 فارسی</a>
&nbsp; · &nbsp;
<strong>🇹🇷 Türkçe</strong>
&nbsp; · &nbsp;
<a href="README.ar.md">🇸🇦 العربية</a>
</p>

<div align="center">

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/logo/logo-dark.svg"><img src="assets/logo/logo.svg" alt="vpn-free-russia" height="56"></picture></p>

# 🇹🇷 Ücretsiz VPN Yapılandırmaları — VLESS Reality, Hysteria2, Trojan · Türkiye için

**Ücretsiz, herkese açık V2Ray / Xray abonelikleri: VLESS Reality, Hysteria2, Trojan, VMess, Shadowsocks ve TUIC — açık kaynaklardan toplanır, tekrarlar silinir ve yaklaşık her 2 saatte bir TCP ile kontrol edilir.**

<p>
<a href="https://aviamastersgh.github.io/vpn-free-russia/tr/import/?auto=1&list=ru"><img src="assets/buttons/free-tr.svg" alt="Ücretsiz VPN al — Kayıt ve ödeme yok" height="76"></a>
<a href="https://github.com/aviamastersgh/vpn-free-russia"><img src="assets/buttons/star-tr.svg" alt=" Projeye destek ol — Senin için ücretsiz, bizim için önemli" height="76"></a>
</p>

<p><a href="https://github.com/aviamastersgh/vpn-free-russia"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badges/stars-tr-dark.svg"><img src="assets/badges/stars-tr-light.svg" alt="GitHub stars" height="40"></picture></a></p>
<p><a href="status.json"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badges/stats-tr-dark.svg"><img src="assets/badges/stats-tr-light.svg" alt="Live stats: status.json" height="62"></picture></a></p>

<sub>**v2rayNG, Hiddify, Karing, NekoBox, v2rayN, Streisand, v2Box** ve diğer Xray / sing-box istemcileriyle çalışır.</sub>

</div>

---

## ⚡ Hızlı başlangıç

**1. Abonelik bağlantısını kopyala**

```text
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt
```

İkinci adım – ana listede çalışan sunucu azsa:

```text
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/all_configs.txt
```

**2. İstemciye ekle:** `+` → *Panodan içe aktar* / *Abonelik ekle*.

**3. Aboneliği güncelle, gerçek gecikme (real delay) testi yap ve en hızlı sunucuyu seç.** Bir sunucu çalışmazsa sıradakini dene.

## 📂 Abonelik dosyaları

| Dosya | Açıklama | Bağlantı |
|---|---|---|
| `ru_configs.txt` | Ana liste. Beyaz listeyle kısıtlanan ağlar için seçilmiş Rus IP aralıklarındaki sunucular | [raw](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt) |
| `all_configs.txt` | İkinci adım: tekrarsız tam havuz (~11.000), Rus sunucular önde | [raw](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/all_configs.txt) |
| `verified_configs.txt` | Yalnızca TCP kontrolünü geçen sunucular (en fazla 500) | [raw](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/verified_configs.txt) |

VPN uygulamasının içinden tarayın (“+”, ardından QR tarayıcı). Normal kamera yalnızca metin gösterir.

<details>
<summary>QR kod – <code>ru_configs.txt</code></summary>
<br>
<img src="site/assets/qr/ru.svg" width="200" alt="QR kod – ru_configs.txt">
</details>

<details>
<summary>QR kod – <code>all_configs.txt</code></summary>
<br>
<img src="site/assets/qr/all.svg" width="200" alt="QR kod – all_configs.txt">
</details>

<details>
<summary>QR kod – <code>verified_configs.txt</code></summary>
<br>
<img src="site/assets/qr/verified.svg" width="200" alt="QR kod – verified_configs.txt">
</details>

## 🪞 Aynalar (raw.githubusercontent.com engelliyse)

```text
https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/ru_configs.txt
https://raw.githack.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt
https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/verified_configs.txt
https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/all_configs.txt
```

Aynalar da bazı ağlarda engellenebilir; istemcide birkaç bağlantı tut.

## 🧩 İstemciler

| İstemci | Platformlar | İndir |
|---|---|---|
| **v2rayNG** | Android | [GitHub](https://github.com/2dust/v2rayNG/releases) |
| **Hiddify** | Android / iOS / Windows / macOS / Linux | [GitHub](https://github.com/hiddify/hiddify-next/releases) |
| **Karing** | Android / iOS / Windows / macOS | [GitHub](https://github.com/KaringX/karing/releases) · [App Store](https://apps.apple.com/us/app/karing/id6472431552) |
| **NekoBox** | Android | [GitHub](https://github.com/MatsuriDayo/NekoBoxForAndroid/releases) |
| **v2rayN** | Windows / macOS / Linux | [GitHub](https://github.com/2dust/v2rayN/releases) |
| **Streisand** | iOS | [App Store](https://apps.apple.com/us/app/streisand/id6450534064) |
| **v2Box** | iOS | [App Store](https://apps.apple.com/us/app/v2box-v2ray-client/id6446814690) |

## 🌐 Türkiye için ipuçları

- Erişim kısıtlamalarında (ör. sosyal medya yavaşlatmaları) yalnızca DNS değiştirmek genellikle yetmez; VPN protokolü gerekir.
- **VLESS Reality** ve **Hysteria2**, DPI karşısında düz VMess / Shadowsocks'tan genellikle daha dayanıklıdır.
- **Otomatik abonelik güncellemesini** aç — çalışmayan sunucular kendiliğinden düşer.
- Sunucu seçerken TCP ping yerine **gerçek gecikme** testini kullan.
- Herkese açık sunucular bankacılık, iş hesapları ve hassas işler için **uygun değildir**.

## 🔬 Nasıl kontrol ediliyor

GitHub Actions yaklaşık her 2 saatte bir açık kaynaklardan yapılandırmaları toplar, tekrarları ve bozuk satırları siler, her sunucunun `host:port` adresinin **TCP bağlantısı** kabul edip etmediğini kontrol eder. En fazla 500 tanesi `verified_configs.txt` dosyasına yazılır.

TCP kontrolü VPN protokolünün çalıştığını **kanıtlamaz** ve Türkiye'den değil, GitHub sunucularından yapılır. Hız, gizlilik ve senin ağında çalışma garanti edilmez. Canlı veriler: [`status.json`](status.json).

## ❓ SSS

<details><summary><strong>Gerçekten ücretsiz mi?</strong></summary>

Evet. Listeler herkese açık, kayıt veya ödeme yok.
</details>

<details><summary><strong>Sunucular neden çalışmayı bırakıyor?</strong></summary>

Herkese açık sunucuları çok kişi kullanır; aşırı yüklenir veya engellenir. Liste otomatik yenilenir — istemcide aboneliği güncelle.
</details>

<details><summary><strong>Güvenli ve anonim mi?</strong></summary>

Hiçbir herkese açık VPN bunu garanti edemez. Hassas verileri bilinmeyen sunuculardan geçirme.
</details>

<details><summary><strong>Türkiye'de ücretsiz VPN nasıl kullanılır?</strong></summary>

Hızlı başlangıçtaki abonelik bağlantısını kopyala, v2rayNG, Hiddify veya Karing gibi ücretsiz bir istemciye ekle ve en düşük gecikmeli sunucuyu seç. Kayıt ve ödeme gerekmez.
</details>

<details><summary><strong>iPhone için ücretsiz VPN var mı?</strong></summary>

Evet. Abonelik, App Store'daki ücretsiz **Streisand**, **v2Box** ve **Karing** istemcilerinde çalışır.
</details>

<details><summary><strong>Bağlandı ama siteler açılmıyor, ne yapmalıyım?</strong></summary>

Başka bir sunucu dene, istemcide Global modu aç ve aboneliği güncelle. Bazı sunucular bağlantıyı kabul eder ama trafiği geçirmez.
</details>

<p align="center">
<a href="https://github.com/aviamastersgh/vpn-free-russia/issues/new"><img src="assets/buttons/issue-tr.svg" alt="Sorun bildir" height="60"></a>
</p>

## ⭐ İşine yaradıysa yıldız ver

Yıldızlar projeyi GitHub aramasında üste taşır, böylece daha fazla kişi bulabilir.

<p align="center">
<a href="https://github.com/aviamastersgh/vpn-free-russia"><img src="assets/buttons/star-tr.svg" alt=" Projeye destek ol" height="76"></a>
</p>
<p align="center"><sub>★ Star düğmesi depo sayfasının sağ üstündedir.</sub></p>

## 🗂️ Kaynaklar

1. [barry-far/V2ray-Configs](https://github.com/barry-far/V2ray-Configs)
2. [mahdibland/V2RayAggregator](https://github.com/mahdibland/V2RayAggregator)
3. [igareck/vpn-configs-for-russia](https://github.com/igareck/vpn-configs-for-russia)
4. [Pawdroid/Free-servers](https://github.com/Pawdroid/Free-servers)
5. [peasoft/NoMoreWalls](https://github.com/peasoft/NoMoreWalls)
6. [freefq/free](https://github.com/freefq/free)
7. [ermaozi/get_subscribe](https://github.com/ermaozi/get_subscribe)
8. [aiboboxx/v2rayfree](https://github.com/aiboboxx/v2rayfree)

Bu üçüncü taraf sunucular bize ait değildir ve erişilebilirlikleri garanti edilmez.

## ⚠️ Sorumluluk reddi

“Olduğu gibi” sunulur. VPN kullanmadan önce ülkendeki yasaları kontrol et. Buraya özel anahtar veya kişisel veri paylaşma.


---

<p align="center">
<a href="https://aviamastersgh.github.io/vpn-free-russia/">🌐 Web sitesi</a> · <a href="README.md">🇷🇺 Rusça sürüm (ana)</a> · <a href="https://github.com/aviamastersgh/mtproto-free-russia">MTProto proxy</a>
</p>
