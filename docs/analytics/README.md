# Analytics and search setup

All switches live in `site/config.json`. Empty value = off.

| Key | What it turns on | Where to get it |
|---|---|---|
| `google_site_verification` | meta tag for Google Search Console (URL-prefix property `https://aviamastersgh.github.io/vpn-free-russia/`) | Search Console → Add property → URL prefix → HTML tag |
| `bing_msvalidate` | meta tag for Bing Webmaster Tools | Bing Webmaster → Add site → HTML meta tag (or import from Search Console) |
| `yandex_verification` | meta tag for Yandex Webmaster | Yandex Webmaster → Add site → Meta tag |
| `goatcounter` | cookie-free visit counter and click events (copy, trial, star) | goatcounter.com → sign up → site code (e.g. `vpnfree`) |
| `indexnow_key` | Sends new and changed pages of the site and the articles to Yandex and Bing after each deploy (at night on schedule) | any 32-char hex string, e.g. `openssl rand -hex 16` |

Verification files (for example `google1234abcd.html`) can be put into `site/verify/` – they are published at the site root.

Weekly: fill `weekly-report.csv` from GitHub Insights → Traffic (keeps only 14 days) and the counter, and `ai-mentions.md`.

## Events, schema 2

GoatCounter receives event names only: no links, keys, clipboard contents or visitor IDs. A name is `ev2-<action>-<detail>`; the detail is a button, an app, a device or a list. `scripts/check_site.py` rejects unknown names.

| Action | Meaning | What it does not mean |
|---|---|---|
| `cta_scroll` | the bottom bar brought the visitor back to the panel | an attempt to connect |
| `device_select`, `client_select`, `list_select` | the visitor changed the choice (choices made by the page are not counted) | |
| `copy_attempt`, `copy_success`, `copy_failure` | copy button pressed; the link reached the clipboard; the browser refused | that the VPN works |
| `manual_copy_instruction` | the link was shown and selected for copying by hand | that it was copied |
| `deep_link_attempt` | the main button was pressed for this app | that the app opened |
| `auto_import_attempt` | a README button (`?auto=1`) tried this app | that the app opened |
| `possible_app_switch` | the browser went to the background within about two seconds | proof that the app opened |
| `deep_link_timeout` | nothing of the kind happened | proof that the app is absent |
| `fallback_shown` | the hint and the install window were shown | |
| `download_click` | went to the download page | an installation |
| `bot_outbound` | went to the partner bot | a bot start or a payment |
| `go` | passed through a counted partner link `/go/<code>/`; the detail is the code from `site/links.json` | a payment |
| `github_outbound`, `star_intent` | went to GitHub; went there to star | a real star |
| `servers_open` | opened the catalogue | |
| `qr_open` | opened the QR code in the connect panel | that it was scanned |
| `share` | opened the system “share” window on the page for parents | that the link was sent |

Events of the page for parents (`/roditelyam/`) end with `.family` (`deep_link_attempt-hiddify.family`). Outcomes of a README button end with `.auto` (`deep_link_timeout-karing.auto`): compare them with `auto_import_attempt`, not with `deep_link_attempt`. One attempt gives at most one outcome. One person can press several times, so counts per 100 views are not shares of people and may exceed 100. Blocked or slow counters lose events; nothing on the page waits for them.

Schema 1 (`ev-…`, until this release) mixed things: `connect-*` covered scrolling, copying and opening, `app-missing` was a guess, and before 29 December 2026 `copy-subscription` counted presses of a broken button. Do not add these to schema 2.

## Tests

```
python3 scripts/build_site.py && python3 scripts/check_site.py
python3 -m unittest tests/test_check_site.py
python3 tests/site_e2e.py
python3 scripts/check_site.py --external
```

The last one opens every download link and is not part of the deploy. Real phones are checked by hand: press the main button with and without the app installed on Android and iPhone, in the usual browser and inside Telegram.
