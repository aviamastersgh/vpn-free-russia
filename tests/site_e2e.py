"""Browser checks of the built site, served from the /vpn-free-russia/ subfolder as on GitHub Pages. No request leaves the machine.

    pip install playwright && playwright install chromium
    python3 scripts/build_site.py && python3 tests/site_e2e.py [--shots DIR]

CHROME=/path/to/chrome uses an installed browser."""
import functools
import http.server
import os
import re
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
UA = {"android": "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/143 Mobile Safari/537.36",
      "ios": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1 Version/18 Mobile/15E Safari/604.1",
      "telegram": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Telegram-iOS",
      "win": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/143 Safari/537.36"}
STUB = "window.__ev=[];window.goatcounter={count:o=>window.__ev.push(o.path)};"
DEV, MAIN = ".dev:not([hidden])", ".dev:not([hidden]) [data-main]"
RESULTS = []


def ok(name, passed, extra=""):
    RESULTS.append(bool(passed))
    print("ok  " if passed else "FAIL", name, "" if passed else extra)


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if not path.startswith("/vpn-free-russia/"):
            return str(ROOT / "_site" / "no-such-file")
        return super().translate_path(path.removeprefix("/vpn-free-russia"))

    def log_message(self, *a):
        pass


def main(shots=None):
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=str(ROOT / "_site")))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    B = f"http://127.0.0.1:{srv.server_port}/vpn-free-russia/"
    with sync_playwright() as p:
        chrome = os.environ.get("CHROME")
        br = p.chromium.launch(executable_path=chrome, args=["--no-sandbox"]) if chrome else p.chromium.launch()

        def tab(ua="win", w=1280, h=900, js=True, clip=True, stub=True, init="", **k):
            c = br.new_context(user_agent=UA[ua], viewport={"width": w, "height": h}, java_script_enabled=js, **k)
            if clip:
                c.grant_permissions(["clipboard-read", "clipboard-write"], origin=B.split("/vpn")[0])
            g = c.new_page()
            g.errors, g.missing = [], []
            g.on("pageerror", lambda e: g.errors.append(str(e)))
            g.on("response", lambda r: g.missing.append(r.url) if r.url.startswith(B) and r.status >= 400 else None)
            g.route("**/*", lambda r: r.continue_() if r.request.url.startswith(B) else r.abort())
            if js and (stub or init):
                g.add_init_script((STUB if stub else "") + init)
            return g

        ev = lambda g: g.evaluate("window.__ev")
        clip = lambda g: g.evaluate("navigator.clipboard.readText()")

        # copying
        g = tab(); g.goto(B)
        g.click(".panel > [data-copy-from]"); g.wait_for_timeout(200)
        ok("copy: the main list is in the clipboard", clip(g).endswith("/ru_configs.txt"), clip(g))
        ok("copy: one attempt, one success", ev(g) == ["ev2-copy_attempt-hero", "ev2-copy_success-hero"], ev(g))
        for _ in range(4):
            g.click(".panel > [data-copy-from]")
        g.wait_for_timeout(2000)
        ok("copy: the label comes back after quick clicks", g.locator(".panel > [data-copy-from] .label").inner_text() == "Скопировать ссылку")
        g.click("#more summary"); g.click("#sub-seg [data-key=all]"); g.click(".panel > [data-copy-from]"); g.wait_for_timeout(150)
        ok("copy: the chosen list", clip(g).endswith("/all_configs.txt") and "ev2-list_select-all" in ev(g), ev(g))
        ok("main button uses the chosen list", "all_configs.txt" in g.get_attribute(MAIN, "href"))
        g.click("[data-mirror] .copy >> nth=0"); g.wait_for_timeout(150)
        ok("copy: mirror", "jsdelivr" in clip(g) and "all_configs" in clip(g))
        g.click(f"{DEV} [data-pick=v2rayN]")
        ok("an app without one-tap import gets a copy button", g.locator(MAIN).inner_text() == "Скопировать ссылку" and "ev2-client_select-v2rayn" in ev(g))
        g.evaluate("window.__ev.length=0"); g.click(MAIN); g.wait_for_timeout(150)
        ok("and it is counted as copying, not as opening", ev(g) == ["ev2-copy_attempt-manual", "ev2-copy_success-manual"], ev(g))
        g.reload(); ok("the chosen app is remembered, the page's own choices are not events", g.locator(f"{DEV} [data-name]").inner_text() == "v2rayN" and ev(g) == [], ev(g))
        g.click("#servers-load"); g.wait_for_selector("tbody tr"); g.evaluate("window.__ev.length=0"); g.click("tbody .copy >> nth=0"); g.wait_for_timeout(200)
        ok("catalogue: the key is copied and never sent", "://" in clip(g) and "raw.github" not in clip(g) and ev(g) == ["ev2-copy_attempt-server", "ev2-copy_success-server"], ev(g))
        ok("no script errors, no missing files", not g.errors and not g.missing, (g.errors, g.missing))
        g = tab(clip=False, init="Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject()}});document.execCommand=()=>false;"); g.goto(B)
        g.click(".panel > [data-copy-from]"); g.wait_for_timeout(200)
        ok("clipboard refused: failure and manual help, no false success", ev(g) == ["ev2-copy_attempt-hero", "ev2-copy_failure-hero", "ev2-manual_copy_instruction-hero"], ev(g))
        ok("clipboard refused: the link is visible and selected", g.is_visible("#sub-url") and "ru_configs" in g.evaluate("getSelection().toString()"))
        # QR code: a file of ours, follows the chosen list
        g = tab(); g.goto(B); ok("QR: hidden until asked", not g.is_visible("#qr-img"))
        g.click("#qr summary"); g.wait_for_timeout(200)
        ok("QR: opens with the main list and is counted once", g.get_attribute("#qr-img", "src").endswith("qr/ru.svg") and g.evaluate("document.querySelector('#qr-img').naturalWidth") > 0 and ev(g) == ["ev2-qr_open-hero"], ev(g))
        g.click("#more summary"); g.click("#sub-seg [data-key=verified]"); g.wait_for_timeout(200)
        ok("QR: follows the chosen list", g.get_attribute("#qr-img", "src").endswith("qr/verified.svg") and not g.missing, g.missing)

        # the page for parents
        FAM = "[data-fam]:not([hidden])"
        g = tab("android", 390, 844); g.goto(B + "roditelyam/")
        ok("parents: Android gets Hiddify, one phone is shown", g.locator(FAM).count() == 1 and "Hiddify" in g.inner_text(FAM) and ev(g) == [], ev(g))
        ok("parents: both big buttons fit the first screen", g.locator(f"{FAM} [data-fam-open]").bounding_box()["y"] + 64 <= 844, g.locator(f"{FAM} [data-fam-open]").bounding_box())
        g.evaluate("document.querySelectorAll('[data-fam-open]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()))")
        g.click(f"{FAM} [data-fam-open]"); g.wait_for_timeout(2600)
        ok("parents: no app – plain advice, one outcome", g.is_visible(f"{FAM} .fam-miss") and ev(g) == ["ev2-deep_link_attempt-hiddify.family", "ev2-deep_link_timeout-hiddify.family", "ev2-fallback_shown-hiddify.family"], ev(g))
        g.click("#fam-seg [data-key=ios]"); ok("parents: switching to iPhone gives Karing", "Karing" in g.inner_text(FAM) and g.locator(FAM).count() == 1)
        g = tab("ios", 390, 844, init="navigator.share=d=>{window.__shared=d.url;return Promise.resolve()};"); g.goto(B + "roditelyam/"); g.click("#fam-share")
        ok("parents: iPhone gets Karing; the system share window gets this address", "Karing" in g.inner_text(FAM) and g.evaluate("window.__shared").endswith("/roditelyam/") and ev(g) == ["ev2-share-family"], ev(g))
        g = tab(init="navigator.share=undefined;"); g.goto(B + "roditelyam/"); g.click("#fam-share"); g.wait_for_timeout(200)
        ok("parents: without a share window the link is copied", clip(g).endswith("/roditelyam/") and "ev2-copy_success-family" in ev(g), ev(g))
        g = tab(js=False); g.goto(B + "roditelyam/"); ok("parents: works without JavaScript", g.locator("[data-fam]:visible").count() == 2 and g.locator("[data-fam-open]:visible").count() == 2)
        for w in (320, 390, 768, 1280):
            for path in ("roditelyam/", "guides/ru/openwrt/", "guides/ru/vless-qr/", "guides/ru/linux/", "guides/ru/youtube-tv/", "guides/ru/limit-50-gb/", "guides/ru/zapret-discord-youtube/", "guides/ru/chatgpt-i-nejroseti/", "guides/"):
                g = tab(w=w, h=844); g.goto(B + path)
                ok(f"no sideways scrolling: {path} at {w}", g.evaluate("document.documentElement.scrollWidth") <= w, g.evaluate("document.documentElement.scrollWidth"))
        g = tab(); g.goto(B + "guides/ru/openwrt/"); g.click(".prose .copy >> nth=1"); g.wait_for_timeout(150)
        ok("commands are copied as written, with line breaks and quotes", clip(g).startswith("uci set netshift.free=section\nuci set") and clip(g).endswith("uci commit netshift") and "='proxy'" in clip(g), clip(g))

        heavy = []
        g = tab(); g.on("request", lambda r: heavy.append(r.url) if "/data/" in r.url else None); g.goto(B); g.wait_for_timeout(500)
        ok("the server list is not loaded until asked", not heavy, heavy)

        # opening an app
        def press(g):
            g.evaluate(f"document.querySelector('{MAIN}').addEventListener('click',e=>e.preventDefault())"); g.click(MAIN)
        hide = "Object.defineProperty(document,'hidden',{value:%s,configurable:true});document.dispatchEvent(new Event('visibilitychange'));"
        g = tab("ios", 390, 844); g.goto(B); press(g); g.wait_for_timeout(2600)
        ok("no sign of an app: a careful hint", g.is_visible(f"{DEV} [data-miss]") and "Не удалось подтвердить" in g.inner_text(f"{DEV} [data-miss]") and "не установлен" not in g.inner_text(f"{DEV} [data-miss]"))
        ok("one attempt, one outcome", ev(g) == ["ev2-deep_link_attempt-karing", "ev2-deep_link_timeout-karing", "ev2-fallback_shown-karing"], ev(g))
        ok("the install window opens by itself, for the right app and store", g.is_visible("#install") and g.inner_text("#install h2") == "Установите Karing" and g.get_attribute("[data-install-get]", "href").startswith("https://apps.apple.com/") and g.locator("#install .tile img").evaluate("i=>i.naturalWidth") > 0, g.inner_text("#install"))
        g.click("[data-install-retry]"); g.wait_for_timeout(300); first = g.is_visible("#install"); g.wait_for_timeout(2500)
        ok("install window: 'already installed' tries again", not first and g.is_visible("#install") and sum("attempt" in x for x in ev(g)) == 2, ev(g))
        g.keyboard.press("Escape"); ok("install window: Escape closes it", not g.is_visible("#install"))
        g.evaluate("window.__ev.length=0"); g.click(f"{DEV} [data-pick=INCY]"); press(g); g.wait_for_timeout(2600)
        g.evaluate("document.querySelector('[data-install-get]').addEventListener('click',e=>e.preventDefault())"); g.click("[data-install-get]")
        ok("INCY on iPhone: App Store page, counted as a download", g.get_attribute("[data-install-get]", "href") == "https://apps.apple.com/us/app/incy/id6756943388" and ev(g)[-1] == "ev2-download_click-incy", ev(g))
        g.evaluate(hide % "true"); ok("install window closes when the app opens late", not g.is_visible("#install"))
        g = tab("ios", 390, 844); g.goto(B); press(g); g.evaluate(hide % "true"); g.evaluate(hide % "false"); g.evaluate(hide % "true"); g.wait_for_timeout(2600)
        ok("browser went to the background: possible switch, once, no hint", ev(g) == ["ev2-deep_link_attempt-karing", "ev2-possible_app_switch-karing"] and not g.is_visible(f"{DEV} [data-miss]") and not g.is_visible("#install"), ev(g))
        g = tab("ios", 390, 844); g.goto(B); press(g); g.wait_for_timeout(300); press(g); g.wait_for_timeout(300); press(g); g.wait_for_timeout(2700)
        ok("three quick presses: only the last attempt gives an outcome", sum("timeout" in x for x in ev(g)) == 1 and sum("attempt" in x for x in ev(g)) == 3, ev(g))
        g = tab("ios", 390, 844); g.goto(B); press(g); g.evaluate(hide % "false"); g.wait_for_timeout(2600)
        ok("coming back to the page is not an outcome", ev(g)[-1] == "ev2-fallback_shown-karing", ev(g))
        g = tab("ios", 390, 844); g.goto(B); press(g); g.click(f"{DEV} [data-pick=Happ]"); g.wait_for_timeout(2600)
        ok("another app chosen: the old attempt is dropped", not any("timeout" in x for x in ev(g)), ev(g))
        g = tab("win"); g.goto(B); g.evaluate("document.hasFocus=()=>false"); press(g); g.wait_for_timeout(2600)
        ok("desktop: focus went to another window", ev(g)[-1] == "ev2-possible_app_switch-happ", ev(g))

        # sticky bar
        g = tab("android", 390, 844); g.goto(B); g.evaluate("scrollTo(0,2200)"); g.wait_for_timeout(500)
        ok("bottom bar says where it leads", g.is_visible("#bar-cta") and g.inner_text("#bar-cta a").strip() == "Перейти к подключению", g.inner_text("#bar-cta"))
        g.evaluate("window.__ev.length=0;document.querySelector('#bar-cta a').click()"); g.wait_for_timeout(2600)
        ok("bottom bar scrolls and is counted as scrolling only", not g.is_visible("#bar-cta") and ev(g) == ["ev2-cta_scroll-bar"], ev(g))

        # README buttons
        def imp(query, ua, **k):
            g = tab(ua, **k); g.goto(B + "import/" + query, wait_until="commit"); g.wait_for_timeout(500); return g
        g = imp("?auto=1&list=ru&utm_source=threads&utm_medium=%3Cb%3E&evil=1", "android"); t = g.evaluate('window.__autoTarget||""')
        ok("README, Android: first app, next step, source kept", t.startswith("intent://add/https://raw") and "step%3D1" in t and "utm_source%3Dthreads" in t and "evil" not in t and "utm_medium" not in t, t)
        t = imp("?auto=1&step=3&list=all", "android").evaluate('window.__autoTarget||""')
        ok("README, Android: the last step ends the chain", "v2rayng" in t and "auto%3Ddone" in t and "all_configs" in t, t)
        g = imp("?auto=1&list=ru", "ios", init="window.__stay=1;"); g.wait_for_timeout(2600)
        ok("README, iPhone: outcomes are marked as automatic", [x for x in ev(g) if "deep_link" in x or "switch" in x] in (["ev2-deep_link_timeout-happ.auto"], ["ev2-possible_app_switch-happ.auto"]) and "ev2-auto_import_attempt-happ" in ev(g), ev(g))
        for q in ("?auto=1&step=99", "?auto=1&step=-1", "?auto=1&step=abc", "?auto=done&ref=x", "?auto=1&step=1e3"):
            g = imp(q, "android")
            ok(f"bad step {q}: manual mode", not g.evaluate('window.__autoTarget||""') and g.is_visible("#auto-status") and not g.errors and "auto" not in g.evaluate("location.search"), g.errors)
        ok("README, no app found: the install window opens", imp("?auto=done", "android").is_visible("#install"))
        ok("the source survives the clean-up", imp("?auto=done&ref=x", "android").evaluate("location.search") == "?ref=x")
        for q in ("?auto=1&list=__proto__", "?list=%22%5D%3Cimg%3E", "?auto=evil&list=constructor"):
            g = imp(q, "win")
            ok(f"unknown list {q}", "ru_configs" in g.locator("#sub-url").text_content() and not g.errors, g.errors)
        for page in ("", "guides/ru/happ/"):
            g = tab("android"); g.goto(B + page + "?auto=1&list=ru"); g.wait_for_timeout(400)
            ok(f"no automatic opening on /{page}", not g.evaluate('window.__autoTarget||""'))

        # counter blocked, slow, late
        g = tab(stub=False); g.goto(B); g.click(".panel > [data-copy-from]"); g.wait_for_timeout(600)
        ok("counter blocked: copying works, events wait", clip(g).endswith("ru_configs.txt") and "copy_success-hero" in g.evaluate("sessionStorage.getItem('ev2')"))
        for _ in range(30):
            g.click(".panel > [data-copy-from]")
        ok("the queue is bounded", len(g.evaluate("JSON.parse(sessionStorage.getItem('ev2'))")) == 20)
        g.evaluate("sessionStorage.setItem('ev2',JSON.stringify(['copy_success-hero','<img>','https://x/?k=1',5]))")
        g.route("https://gc.zgo.at/**", lambda r: r.fulfill(content_type="text/javascript", body=STUB)); g.goto(B + "en/"); g.wait_for_timeout(900)
        ok("late counter gets the clean part of the queue once", ev(g) == ["ev2-copy_success-hero"] and g.evaluate("sessionStorage.getItem('ev2')") is None, ev(g))

        # without JavaScript, in-app browser
        g = tab(js=False); g.goto(B)
        ok("no JavaScript: the main button is a real link", g.get_attribute(MAIN, "href").startswith("happ://add/https://raw") and g.locator("h1").count() == 1)
        g.click("#more summary"); ok("no JavaScript: the link is available", g.is_visible("#sub-url"))
        g = tab("telegram", 390, 700); g.goto(B); ok("Telegram browser: iPhone panel", g.locator(f"{DEV} [data-name]").inner_text() == "Karing" and not g.errors)
        for ua, app in (("android", "Happ"), ("ios", "Karing"), ("win", "Happ")):
            g = tab(ua, 390, 844); g.goto(B); y = g.locator(MAIN).bounding_box()
            ok(f"{ua}: {app} is suggested, the button is on the first screen and names it", g.locator(MAIN).inner_text() == f"Добавить в {app}" and y["y"] + y["height"] < 700, y)

        # freshness
        html = (ROOT / "_site" / "index.html").read_text(encoding="utf-8")
        for name, iso, stale, word in (("old", "2026-12-20T00:00:00Z", 1, "давно"), ("future", "2099-01-01T00:00:00Z", 1, None), ("broken", "вчера", 1, None)):
            g = tab(); body = re.sub(r'data-iso="[^"]+"', f'data-iso="{iso}"', html, count=1)
            g.route(B, functools.partial(lambda b, r: r.fulfill(body=b, content_type="text/html"), body)); g.goto(B); text = g.inner_text("#live")
            ok(f"{name} date is not shown as fresh", g.locator("#live.stale").count() == stale and (word is None or word in text) and "сейчас" not in text and "через" not in text and not g.errors, text)

        # keyboard and layout
        g = tab(); g.goto(B); g.keyboard.press("Tab"); ok("keyboard: skip link first", g.evaluate("document.activeElement.className") == "skip")
        g.focus("#menu-btn"); g.keyboard.press("Enter"); g.wait_for_timeout(350); opened = g.is_visible(".sheet-panel"); g.keyboard.press("Escape"); g.wait_for_timeout(300)
        ok("keyboard: menu opens, Escape returns the focus", opened and g.evaluate("document.activeElement.id") == "menu-btn")
        g.focus("#dev-seg [aria-selected=true]"); g.keyboard.press("ArrowRight"); ok("keyboard: arrows switch the device", g.evaluate("document.activeElement.getAttribute('aria-selected')") == "true")
        wrong = []
        for path in ("", "en/", "fa/", "ar/", "zh/", "tr/", "import/", "guides/", "guides/ru/happ/", "guides/ru/iphone/", "guides/vless-configs/", "statistics/", "star/", "methodology/", "404.html"):
            for w in (320, 360, 390, 430, 768, 1440):
                g = tab("android" if w < 800 else "win", w, 800, color_scheme="dark" if w in (360, 1440) else "light", reduced_motion="reduce" if w == 390 else "no-preference"); g.goto(B + path)
                wide = g.evaluate("document.documentElement.scrollWidth-innerWidth")
                small = g.evaluate("[...document.querySelectorAll('.btn,.devs button,.app,.copy,.menu-btn,.seg button')].filter(e=>e.offsetParent&&e.offsetHeight<34).length")
                cut = g.evaluate("[...document.querySelectorAll('.btn')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+1).length")
                if wide > 0 or small or cut or g.errors or g.missing:
                    wrong.append((path, w, wide, small, cut, g.errors, g.missing))
                if shots and path in ("", "fa/") and w in (390, 1440):
                    g.screenshot(path=f"{shots}/{path.strip('/') or 'ru'}-{w}.png")
                g.context.close()
        ok("15 pages at 6 widths, light and dark: nothing overflows or fails", not wrong, wrong)
        br.close()
    srv.shutdown()
    print(f"{sum(RESULTS)} of {len(RESULTS)}")
    return not all(RESULTS)


if __name__ == "__main__":
    sys.exit(main(sys.argv[2] if "--shots" in sys.argv else None))
