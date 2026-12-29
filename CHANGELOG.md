<!-- NAV:START -->
<p align="center">
  <a href="README.en.md"><img src="assets/buttons/back-en.svg" alt="← Back to main page" height="44"></a>
  <a href="https://aviamastersgh.github.io/vpn-free-russia/"><img src="assets/buttons/site-en.svg" alt=" Project website" height="44"></a>
</p>
<!-- NAV:END -->

# Changelog

All notable changes to this project are documented here.

## 2026-12-29 – site v2.1

- The main button says what it does: “Add to Happ” instead of “Connect VPN”. The bottom bar only leads to the panel and says so.
- The site no longer claims that an app is not installed: a page cannot know that. The hint suggests opening it by hand or installing it.
- Outcomes of README buttons are counted apart from the main button.
- Event names, schema 2: scrolling, copying, opening an app and a missing confirmation are separate events. One attempt gives at most one outcome.
- A future or broken date of the list is never shown as fresh. The page says what the server check proves and what it does not.
- README buttons keep `utm_*` and `ref` marks. Automatic opening works only on the import page.
- Stricter build check, its own tests and browser tests in a separate workflow.

## 2026-12-29 – site v2

- Fixed: the main “Copy link” button did nothing, and presses were counted as copies.
- Fixed: dead download links. Happ left Google Play, most iPhone clients left the Russian App Store. The site now offers what can really be installed.
- New first screen: the device is detected, one button opens the app and adds the subscription.
- Russian guides for Happ, v2rayNG, Karing, Hiddify, v2rayN, Android, iPhone, Windows, macOS and “VPN not working”.
- The list age is shown as it is instead of “every 2 hours”.
- `scripts/check_site.py` stops a broken build before deploy.

## 2026-12-21 – growth v1

- Single updater in GitHub Actions every 2 hours with direct Pages deploy; the site no longer freezes after bot commits.
- `status.json` as the one source of counts; local SVG badges and stats cards instead of shields.io.
- README redesign: CTA-first header, stars pill, quiet stats card (local time per language), buttons instead of text links, navigation, GitHub alerts, emoji only in main headings.
- Country-positioned READMEs: English, 中文, فارسی (new), Türkçe (new), العربية; no partner links outside the Russian version.
- New FAQ answers for real search questions (RU and all foreign versions).
- Docs and service pages: navigation header and CTA footer.

## 2026-09-10

### Added

- Multilingual documentation structure.
- Android, iPhone, Windows and macOS setup guides.
- Client-specific guides for v2rayNG, Hiddify, NekoBox and Karing.
- FAQ and troubleshooting documentation.
- Sources documentation.
- Stable VPN information page.
- SEO-oriented documentation page.
- GitHub issue templates.
- Pull request template.
- Security policy.
- Markdown repository checks.
- Configuration sanity checks.

### Repository

- Russian remains the primary project language.
- English, Chinese and Arabic README versions remain available.
- Server-side updater scripts remain excluded from the public repository.

---

<!-- CTA:START -->
<p align="center">
  <a href="https://github.com/aviamastersgh/vpn-free-russia"><img src="assets/buttons/star-sm-en.svg" alt=" Support the project" height="44"></a>
</p>
<!-- CTA:END -->
