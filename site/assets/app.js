(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const T = window.SITE || {};
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch { /* storage unavailable */ } },
  };

  /* cookie-free event counter. Sends event names only – never links, keys or clipboard contents. The site works the same without it. */
  const queue = [];
  const track = (name) => {
    const g = window.goatcounter;
    if (g && g.count) g.count({ path: `ev-${name}`, title: name, event: true }); else if (T.counter && queue.length < 20) queue.push(name);
  };
  if (T.counter) addEventListener("load", () => setTimeout(() => {
    const c = document.createElement("script"); c.async = true; c.dataset.goatcounter = T.counter; c.src = "https://gc.zgo.at/count.js";
    c.onload = () => queue.splice(0).forEach(track); document.body.append(c);
  }, 300));
  document.addEventListener("click", (e) => { const el = e.target.closest("[data-ev]"); if (el) track(el.dataset.ev); });

  /* theme: follows the system until the visitor chooses */
  const root = document.documentElement;
  const themeBtn = $("#theme-toggle");
  const mark = () => themeBtn?.setAttribute("aria-checked", root.dataset.theme === "dark");
  themeBtn?.addEventListener("click", () => { root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark"; store.set("theme", root.dataset.theme); mark(); });
  mark();

  /* menu */
  const sheet = $("#sheet"), menuBtn = $("#menu-btn");
  const openSheet = (open) => { sheet.classList.toggle("open", open); menuBtn.setAttribute("aria-expanded", open); (open ? $("#menu-close") : menuBtn)?.focus(); };
  menuBtn?.addEventListener("click", () => openSheet(true));
  $$(".sheet-bg, #menu-close, .sheet-panel > a").forEach((el) => el.addEventListener("click", () => openSheet(false)));
  document.addEventListener("keydown", (e) => {
    if (!sheet?.classList.contains("open")) return;
    if (e.key === "Escape") openSheet(false);
    if (e.key === "Tab") { const f = $$("a, button", sheet), a = f[0], z = f[f.length - 1]; if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } }
  });

  /* toast */
  const toast = $("#toast");
  let toastTimer;
  const showToast = (msg, ms = 1800) => { toast.textContent = msg; toast.classList.add("show"); clearTimeout(toastTimer); toastTimer = setTimeout(() => toast.classList.remove("show"), ms); };

  /* copy – one behaviour for every copy button; success is counted only when the text really reached the clipboard */
  const copyText = async (text) => {
    try { await navigator.clipboard.writeText(text); return true; } catch {
      const ta = document.createElement("textarea"); ta.value = text; ta.readOnly = true; ta.style.cssText = "position:fixed;opacity:0";
      document.body.append(ta); ta.select(); let ok = false; try { ok = document.execCommand("copy"); } catch { ok = false; } ta.remove(); return ok;
    }
  };
  const subUrl = $("#sub-url"), more = $("#more");
  document.addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-copy], [data-copy-from]");
    if (!btn) return;
    const text = btn.dataset.copy || (btn.dataset.copyFrom === "#sub-url" ? subUrl?.textContent.trim() : "");
    const place = btn.dataset.evCopy || "text";
    track(`copy-try-${place}`);
    if (!text || !(await copyText(text))) {
      track(`copy-fail-${place}`); showToast(T.failed, 5000);
      if (subUrl && text === subUrl.textContent.trim()) { if (more) more.open = true; const r = document.createRange(); r.selectNodeContents(subUrl); const sel = getSelection(); sel.removeAllRanges(); sel.addRange(r); subUrl.scrollIntoView({ block: "center" }); }
      return;
    }
    track(`copy-ok-${place}`); showToast(T.copied);
    const label = $(".label", btn), icon = $("svg", btn);
    if (btn.classList.contains("done")) return;
    const was = [label?.textContent, icon?.outerHTML];
    btn.classList.add("done"); if (label) label.textContent = T.copiedShort; if (icon) icon.outerHTML = T.checkIcon;
    setTimeout(() => { btn.classList.remove("done"); if (label) label.textContent = was[0]; const i = $("svg", btn); if (i && was[1]) i.outerHTML = was[1]; }, 1600);
  });

  /* segmented controls */
  const bindSeg = (seg, onSelect) => {
    const tabs = $$("button", seg);
    const pick = (b) => { tabs.forEach((x) => { x.setAttribute("aria-selected", x === b); x.tabIndex = x === b ? 0 : -1; }); onSelect(b.dataset.key, b); };
    tabs.forEach((b, i) => {
      b.tabIndex = b.getAttribute("aria-selected") === "true" ? 0 : -1;
      b.addEventListener("click", () => pick(b));
      b.addEventListener("keydown", (e) => {
        const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key] * (root.dir === "rtl" ? -1 : 1);
        if (d) { e.preventDefault(); const n = tabs[(i + d + tabs.length) % tabs.length]; n.focus(); pick(n); }
      });
    });
    return (key) => { const b = tabs.find((x) => x.dataset.key === key); if (b) pick(b); return !!b; };
  };

  /* freshness: real age of the list, not the date of the page */
  const live = $("#live[data-iso]");
  if (live) {
    const min = Math.round((Date.now() - Date.parse(live.dataset.iso)) / 6e4), time = $("time", live);
    if (min >= 0 && window.Intl?.RelativeTimeFormat) {
      const rel = new Intl.RelativeTimeFormat(T.lang, { numeric: "auto" });
      time.title = time.textContent;
      time.textContent = `${T.updated} ${min < 60 ? rel.format(-min, "minute") : min < 2880 ? rel.format(-Math.round(min / 60), "hour") : rel.format(-Math.round(min / 1440), "day")}`;
      if (min > 720) { live.classList.add("stale"); time.textContent += `. ${T.stale}`; }
    }
  }

  /* connect panel */
  const ua = navigator.userAgent;
  const isAndroid = /Android/i.test(ua), isIos = /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  const panel = $("#connect"), U = T.ui || {};
  const deep = (app, url) => { const tpl = T.deeplinks?.[app]; return tpl ? tpl.replace("{u}", url).replace("{e}", encodeURIComponent(url)).replace("{n}", encodeURIComponent(T.subName)) : ""; };
  let missTimer;
  if (panel) {
    const paint = (dev, app) => {
      const pickEl = $(`[data-pick="${app}"]`, dev), main = $("[data-main]", dev), get = $("[data-get-link]", dev), url = subUrl.textContent.trim(), link = deep(app, url);
      $$("[data-pick]", dev).forEach((x) => { if (x === pickEl) x.setAttribute("aria-current", "true"); else x.removeAttribute("aria-current"); });
      $("[data-name]", dev).textContent = app; $("[data-note]", dev).textContent = pickEl.dataset.note;
      $(".tile", dev).replaceWith($(".tile", pickEl).cloneNode(true));
      get.href = pickEl.dataset.get; get.dataset.ev = `get-${app.toLowerCase()}`;
      main.dataset.app = app; main.dataset.ev = link ? `connect-${app.toLowerCase()}` : "connect-manual";
      $("span", main).textContent = link ? U.connect : U.copy;
      if (link) { main.href = link; delete main.dataset.copyFrom; delete main.dataset.evCopy; } else { main.href = "#connect"; main.dataset.copyFrom = "#sub-url"; main.dataset.evCopy = "manual"; }
      $("[data-hint]", dev).textContent = (link ? U.connect_p : U.copy_p).replace("{app}", app);
      $("[data-miss]", dev).hidden = true; $("[data-miss-h]", dev).textContent = U.miss.replace("{app}", app);
    };
    const current = () => $(".dev:not([hidden])", panel);
    const repaint = () => $$(".dev", panel).forEach((d) => paint(d, $("[data-main]", d).dataset.app));
    const setDev = bindSeg($("#dev-seg"), (key) => { $$(".dev", panel).forEach((d) => { d.hidden = d.dataset.dev !== key; }); });
    const setList = bindSeg($("#sub-seg"), (key, b) => {
      if (!T.lists[key]) return;
      subUrl.textContent = T.lists[key]; $("#sub-hint").textContent = b.dataset.hint; $("#sub-open").href = T.lists[key];
      $$("[data-mirror]", panel).forEach((el) => { const m = el.dataset.mirror.replace("{file}", T.files[key]); $("code", el).textContent = m; $(".copy", el).dataset.copy = m; });
      repaint();
    });
    const hint = panel.closest("[data-app-hint]")?.dataset.appHint;
    $$(".dev", panel).forEach((d) => { const saved = store.get(`app-${d.dataset.dev}`); const has = (a) => a && $$("[data-pick]", d).some((x) => x.dataset.pick === a); paint(d, has(hint) ? hint : has(saved) ? saved : $("[data-main]", d).dataset.app); });
    setDev(isAndroid ? "android" : isIos ? "ios" : /Windows/i.test(ua) ? "windows" : /Macintosh/i.test(ua) ? "macos" : "android");
    if (hint && !$(`.dev:not([hidden]) [data-pick="${hint}"]`, panel)) { const d = $$(".dev", panel).find((x) => $(`[data-pick="${hint}"]`, x)); if (d) setDev(d.dataset.dev); }

    panel.addEventListener("click", (e) => {
      const p = e.target.closest("[data-pick]");
      if (p) { e.preventDefault(); const d = p.closest(".dev"); paint(d, p.dataset.pick); store.set(`app-${d.dataset.dev}`, p.dataset.pick); return; }
      const m = e.target.closest("[data-main]");
      if (!m) return;
      if (m.dataset.copyFrom) { e.preventDefault(); return; }
      watchOpen(m.closest(".dev"));
    });
    /* a link to an app that is not installed does nothing: say so instead of leaving the visitor alone */
    const watchOpen = (d) => {
      clearTimeout(missTimer);
      const left = () => { clearTimeout(missTimer); };
      addEventListener("blur", left, { once: true }); document.addEventListener("visibilitychange", left, { once: true });
      missTimer = setTimeout(() => { removeEventListener("blur", left); const box = $("[data-miss]", d); box.hidden = false; $("[data-get-link]", d).classList.add("attention"); track("app-missing"); }, 2200);
    };
    /* the bar at the bottom does the same thing as the main button */
    const bar = $("#bar-cta");
    $("[data-connect]", bar || document)?.addEventListener("click", (e) => { e.preventDefault(); panel.scrollIntoView({ block: "start", behavior: "instant" }); const m = $("[data-main]", current()); m.focus({ preventScroll: true }); });
    if (bar && window.IntersectionObserver) new IntersectionObserver(([x]) => { bar.hidden = x.isIntersecting; }).observe(panel);

    /* README buttons: ?auto=1&list=ru. Android tries apps one by one, iOS tries one app */
    const st = $("#auto-status"), q = new URLSearchParams(location.search);
    const listQ = Object.hasOwn(T.lists, q.get("list")) ? q.get("list") : "ru";
    if (q.get("list")) setList(listQ);
    if (st && T.autoChain && ["1", "done"].includes(q.get("auto"))) {
      const url = T.lists[listQ];
      const done = () => { st.hidden = false; st.textContent = st.dataset.notfound; history.replaceState(null, "", location.pathname); $("[data-get-link]", current()).classList.add("attention"); };
      const step = /^\d{1,2}$/.test(q.get("step") || "0") ? Number(q.get("step") || 0) : 99, chain = T.autoChain.android;
      if (q.get("auto") === "done" || (isAndroid && step >= chain.length)) done();
      else if (isAndroid) {
        st.hidden = false; st.textContent = st.dataset.trying;
        const next = `${location.origin}${location.pathname}?auto=${step + 1 < chain.length ? "1" : "done"}&step=${step + 1}&list=${listQ}`;
        const d = deep(chain[step], url).split("#")[0], cut = d.indexOf("://");
        window.__autoTarget = `intent://${d.slice(cut + 3)}#Intent;scheme=${d.slice(0, cut)};S.browser_fallback_url=${encodeURIComponent(next)};end`;
        location.replace(window.__autoTarget);
      } else if (isIos) {
        st.hidden = false; st.textContent = st.dataset.trying;
        const t = setTimeout(done, 1600);
        document.addEventListener("visibilitychange", () => { if (document.hidden) clearTimeout(t); }, { once: true });
        window.__autoTarget = deep(T.autoChain.ios[0], url); location.href = window.__autoTarget;
      }
    }
  }

  /* servers catalog – loaded only on request */
  const box = $("#servers-box");
  if (!box) return;
  const PER = 20;
  let all = [], view = [], page = 1, proto = "", query = "";
  const b64 = (s) => { try { s = s.replace(/-/g, "+").replace(/_/g, "/"); return decodeURIComponent(escape(atob(s + "===".slice((s.length + 3) % 4)))); } catch { return ""; } };
  const parse = (line) => {
    const m = line.match(/^([a-z0-9]+):\/\//i); if (!m) return null;
    let p = m[1].toLowerCase(); if (p === "hy2") p = "hysteria2";
    let host = "", name = "";
    try {
      if (p === "vmess") { const j = JSON.parse(b64(line.slice(8))); host = `${j.add}:${j.port}`; name = j.ps || ""; }
      else {
        const hash = line.indexOf("#"); name = hash > -1 ? decodeURIComponent(line.slice(hash + 1)) : "";
        const at = line.lastIndexOf("@", hash > -1 ? hash : line.length);
        const rest = (at > -1 ? line.slice(at + 1) : line.slice(m[0].length)).split(/[?#/]/)[0];
        host = rest;
      }
    } catch { /* keep partial data */ }
    return { p, host: host || "–", name: name.replace(/\s+/g, " ").trim().slice(0, 80), raw: line };
  };
  const el = (tag, attrs = {}, text) => { const n = document.createElement(tag); Object.entries(attrs).forEach(([k, v]) => n.setAttribute(k, v)); if (text != null) n.textContent = text; return n; };

  const render = () => {
    const q = query.toLowerCase();
    view = all.filter((r) => (!proto || r.p === proto) && (!q || r.host.toLowerCase().includes(q) || r.name.toLowerCase().includes(q) || r.p.includes(q)));
    const pages = Math.max(1, Math.ceil(view.length / PER)); page = Math.min(page, pages);
    const tb = $("tbody", box); tb.replaceChildren();
    $(".servers-empty", box).hidden = view.length > 0;
    $(".table-wrap", box).hidden = view.length === 0;
    view.slice((page - 1) * PER, page * PER).forEach((r) => {
      const tr = el("tr");
      const t1 = el("td"); t1.append(el("span", { class: "tag" }, r.p)); tr.append(t1);
      tr.append(el("td", { class: "host" }, r.host));
      tr.append(el("td", { class: "name", title: r.name }, r.name || "–"));
      const t4 = el("td", { class: "act" });
      const c = el("button", { class: "copy", type: "button", "data-copy": r.raw, "data-ev-copy": "server" });
      c.innerHTML = T.copyIcon; c.append(el("span", { class: "label" }, T.copyShort)); t4.append(c); tr.append(t4);
      tb.append(tr);
    });
    $(".count", box).textContent = `${T.found}: ${view.length}`;
    const pg = $(".pager", box); pg.replaceChildren();
    const add = (label, n, opts = {}) => { const b = el("button", { type: "button", ...opts }, label); if (n === page && !opts["aria-label"]) b.setAttribute("aria-current", "page"); if (opts.disabled) b.disabled = true; b.addEventListener("click", () => { page = n; render(); box.scrollIntoView({ block: "start" }); }); pg.append(b); };
    if (pages > 1) {
      add("‹", page - 1, { "aria-label": T.prev, disabled: page === 1 || undefined });
      const nums = new Set([1, pages, page - 1, page, page + 1].filter((n) => n >= 1 && n <= pages));
      let last = 0; [...nums].sort((a, b) => a - b).forEach((n) => { if (n - last > 1) pg.append(el("span", { class: "count" }, "…")); add(String(n), n); last = n; });
      add("›", page + 1, { "aria-label": T.next, disabled: page === pages || undefined });
    }
  };

  let currentList = "ru";
  const load = async (key) => {
    currentList = key;
    $(".servers-start", box).hidden = true; $(".servers-body", box).hidden = false;
    $(".search input", box).value = ""; query = "";
    $(".servers-empty", box).hidden = false; $(".servers-empty", box).textContent = T.loading; $(".table-wrap", box).hidden = true;
    try {
      const r = await fetch(`${T.base}data/${key}.json?v=${T.version}`);
      if (!r.ok) throw new Error(r.status);
      all = (await r.json()).map(parse).filter(Boolean);
      $(".servers-empty", box).textContent = T.empty;
      const protos = [...new Set(all.map((x) => x.p))];
      const chips = $(".chips", box); chips.replaceChildren();
      const mk = (label, val) => { const b = el("button", { class: "chip", type: "button", "aria-pressed": proto === val }, label); b.addEventListener("click", () => { proto = val; $$(".chip", chips).forEach((x) => x.setAttribute("aria-pressed", x === b)); page = 1; render(); }); chips.append(b); };
      mk(T.protoAll, ""); protos.forEach((p) => mk(p, p));
      page = 1; render();
    } catch { $(".servers-empty", box).textContent = T.loadError; }
  };
  $("#servers-load")?.addEventListener("click", () => load(currentList));
  const srvSeg = $("#servers-seg");
  if (srvSeg) bindSeg(srvSeg, (key) => { proto = ""; load(key); });
  $(".search input", box)?.addEventListener("input", (e) => { query = e.target.value; page = 1; render(); });
})();
