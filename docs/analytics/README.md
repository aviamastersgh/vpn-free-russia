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

## Events

GoatCounter receives event names only: no links, keys or clipboard contents. Every name starts with `ev-`.

| Event | Meaning | What it does not mean |
|---|---|---|
| `copy-try-*`, `copy-ok-*`, `copy-fail-*` | copy button pressed; the link really reached the clipboard; the browser refused | that the VPN works |
| `connect-<app>` | visitor pressed the main button for this app | that the app opened or connected |
| `app-missing` | nothing opened within about two seconds, the hint was shown | proof that the app is absent |
| `get-<app>` | went to the download page | an installation |
| `trial-*` | went to the partner bot | a bot start or a payment |
| `star*`, `github-*` | went to GitHub | a real star |
| `servers-open`, `connect-sticky`, `connect-manual` | opened the catalogue; pressed the bottom bar; copies for an app without one-tap import | |

Until 29 December 2026 the main copy button did not work and `copy-subscription` counted presses, not copies. Do not compare it with `copy-ok-hero`.
