# Analytics and search setup

All switches live in `site/config.json`. Empty value = off.

| Key | What it turns on | Where to get it |
|---|---|---|
| `google_site_verification` | meta tag for Google Search Console (URL-prefix property `https://aviamastersgh.github.io/vpn-free-russia/`) | Search Console → Add property → URL prefix → HTML tag |
| `bing_msvalidate` | meta tag for Bing Webmaster Tools | Bing Webmaster → Add site → HTML meta tag (or import from Search Console) |
| `yandex_verification` | meta tag for Yandex Webmaster | Yandex Webmaster → Add site → Meta tag |
| `goatcounter` | cookie-free visit counter and click events (copy, trial, star) | goatcounter.com → sign up → site code (e.g. `vpnfree`) |
| `indexnow_key` | IndexNow submission after each deploy (once a day on schedule) | any 32-char hex string, e.g. `openssl rand -hex 16` |

Verification files (for example `google1234abcd.html`) can be put into `site/verify/` – they are published at the site root.

Weekly: fill `weekly-report.csv` from GitHub Insights → Traffic (keeps only 14 days) and the counter, and `ai-mentions.md`.
