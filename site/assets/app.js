(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const T = window.SITE || {};
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch { /* storage unavailable */ } },
  };

  /* cookie-free event counter (only when GoatCounter is configured); sends event names, never URLs or keys */
  document.addEventListener("click", (e) => {
    const el = e.target.closest("[data-ev]");
    if (el && window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: `ev-${el.dataset.ev}`, title: el.dataset.ev, event: true });
  });

  /* theme */
  const root = document.documentElement;
  const setTheme = (t) => { root.dataset.theme = t; store.set("theme", t); const b = $("#theme-toggle"); if (b) b.setAttribute("aria-checked", t === "dark"); };
  $("#theme-toggle")?.addEventListener("click", () => setTheme(root.dataset.theme === "dark" ? "light" : "dark"));

  /* menu sheet: closes on outside tap and Esc */
  const sheet = $("#sheet");
  const openSheet = (open) => { sheet.classList.toggle("open", open); $("#menu-btn").setAttribute("aria-expanded", open); if (open) $(".sheet-panel a, .sheet-panel button", sheet)?.focus(); };
  $("#menu-btn")?.addEventListener("click", () => openSheet(true));
  $(".sheet-bg")?.addEventListener("click", () => openSheet(false));
  $$(".sheet-panel a[href^='#']").forEach((a) => a.addEventListener("click", () => openSheet(false)));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && sheet?.classList.contains("open")) openSheet(false); });

  /* toast */
  const toast = $("#toast");
  let toastTimer;
  const showToast = (msg) => { toast.textContent = msg; toast.classList.add("show"); clearTimeout(toastTimer); toastTimer = setTimeout(() => toast.classList.remove("show"), 1800); };

  /* copy – one behaviour for every copy button */
  const copyText = async (text) => {
    try { await navigator.clipboard.writeText(text); return true; } catch {
      const ta = document.createElement("textarea"); ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select(); let ok = false; try { ok = document.execCommand("copy"); } catch { ok = false; } ta.remove(); return ok;
    }
  };
  document.addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-copy]");
    if (!btn) return;
    const text = btn.dataset.copy || $(btn.dataset.copyFrom)?.textContent.trim();
    if (!text || !(await copyText(text))) return;
    showToast(btn.dataset.toast || T.copied);
    const label = $(".label", btn);
    if (!label) { btn.classList.add("done"); setTimeout(() => btn.classList.remove("done"), 1600); }
    if (label) {
      const prev = label.textContent; label.textContent = btn.dataset.done || T.copiedShort;
      btn.classList.add("done"); setTimeout(() => { label.textContent = prev; btn.classList.remove("done"); }, 1600);
    }
  });

  /* segmented controls */
  const bindSeg = (seg, onSelect) => {
    const tabs = $$("button", seg);
    tabs.forEach((b, i) => {
      b.addEventListener("click", () => { tabs.forEach((x) => x.setAttribute("aria-selected", x === b)); onSelect(b.dataset.key, b); });
      b.addEventListener("keydown", (e) => {
        const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key] * (root.dir === "rtl" ? -1 : 1);
        if (d) { e.preventDefault(); const n = tabs[(i + d + tabs.length) % tabs.length]; n.focus(); n.click(); }
      });
    });
  };

  /* subscription picker */
  const subSeg = $("#sub-seg");
  if (subSeg) bindSeg(subSeg, (key, b) => {
    const url = T.lists[key];
    $("#sub-url").textContent = url;
    $("#sub-hint").textContent = b.dataset.hint;
    const so = $("#sub-open"); if (so) so.href = url;
    $$("[data-mirror]").forEach((el) => { const m = el.dataset.mirror.replace("{file}", T.files[key]); $("code", el).textContent = m; $(".copy", el).dataset.copy = m; });
  });

  /* one-tap import: build deep links for the selected list; pick device from user agent */
  const buildLinks = () => {
    if (!T.deeplinks) return;
    const url = $("#sub-url")?.textContent.trim();
    $$("[data-app]").forEach((a) => {
      const tpl = T.deeplinks[a.dataset.app];
      a.href = tpl.replace("{u}", url).replace("{e}", encodeURIComponent(url)).replace("{n}", encodeURIComponent(T.subName));
    });
  };
  if (subSeg) subSeg.addEventListener("click", () => setTimeout(buildLinks, 0));
  buildLinks();

  /* auto import: Android tries apps one by one via intent fallback, iOS tries Happ once */
  const autoImport = () => {
    const q = new URLSearchParams(location.search);
    const mode = q.get("auto");
    const st = $("#auto-status");
    if (!mode || !T.autoChain || !st) return;
    const list = q.get("list") || "verified";
    $(`#sub-seg button[data-key="${list}"]`)?.click();
    const url = T.lists[list];
    const ua = navigator.userAgent;
    const android = /Android/i.test(ua), ios = /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
    const done = () => { st.hidden = false; st.textContent = st.dataset.notfound; history.replaceState(null, "", location.pathname); };
    if (mode === "done") { done(); return; }
    const link = (app) => T.deeplinks[app].replace("{u}", url).replace("{e}", encodeURIComponent(url)).replace("{n}", encodeURIComponent(T.subName));
    if (android) {
      const chain = T.autoChain.android, i = parseInt(q.get("step") || "0", 10);
      if (i >= chain.length) { done(); return; }
      st.hidden = false; st.textContent = st.dataset.trying;
      const next = `${location.origin}${location.pathname}?auto=${i + 1 < chain.length ? "1" : "done"}&step=${i + 1}&list=${list}`;
      const deep = link(chain[i]).split("#")[0];
      const cut = deep.indexOf("://"), scheme = deep.slice(0, cut), rest = deep.slice(cut + 3);
      window.__autoTarget = `intent://${rest}#Intent;scheme=${scheme};S.browser_fallback_url=${encodeURIComponent(next)};end`;
      location.replace(window.__autoTarget);
    } else if (ios) {
      st.hidden = false; st.textContent = st.dataset.trying;
      const t = setTimeout(done, 1600);
      document.addEventListener("visibilitychange", () => { if (document.hidden) clearTimeout(t); }, { once: true });
      window.__autoTarget = link(T.autoChain.ios[0]);
      location.href = window.__autoTarget;
    }
  };

  /* clients by device */
  const devSeg = $("#dev-seg");
  if (devSeg) {
    bindSeg(devSeg, (key) => { $$("[data-dev]").forEach((l) => { l.hidden = l.dataset.dev !== key; }); });
    const ua = navigator.userAgent;
    const dev = /Android/i.test(ua) ? "android" : /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1) ? "ios" : /Windows/i.test(ua) ? "windows" : /Macintosh/i.test(ua) ? "macos" : "";
    if (dev) $(`button[data-key="${dev}"]`, devSeg)?.click();
  }
  autoImport();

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
      const c = el("button", { class: "copy", type: "button", "data-copy": r.raw, "data-toast": T.copiedKey, "data-ev": "copy-server" });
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

  let currentList = "verified";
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
