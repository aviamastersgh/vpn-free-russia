#!/usr/bin/env python3
"""Real check of public configs: open a tunnel through each server and load an HTTPS page.

Runs after fetch_vpn.py. An open TCP port proves nothing, so a server counts as
working only if a page with a valid certificate loads through it twice. The exit
country is what Cloudflare saw on the second request.

Writes verified_configs.txt, top100_configs.txt and the country lists, and moves
working servers up in all_configs.txt. ru_configs.txt is never touched.
The check runs from GitHub's network: it shows that a server is alive, not that
it opens from a particular country or operator.
"""
import base64
import json
import os
import re
import socket
import ssl
import subprocess
import sys
import tempfile
import time
import urllib.parse as U
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import fetch_vpn as F
from sub_head import happ_routing, sub_head

ROOT = Path(__file__).resolve().parents[1]
XRAY = os.environ.get("XRAY_BIN", "xray")
SING = os.environ.get("SINGBOX_BIN", "sing-box")
BATCH, PARALLEL, TIMEOUT = 150, 4, 6  # servers per core process, processes at once, seconds
BUDGET = int(os.environ.get("CHECK_BUDGET", "1500"))  # seconds for both rounds
MAX_VERIFIED, TOP, MAX_COUNTRY, MIN_OK = 500, 100, 200, 50
MAX_HAPP, MIN_HAPP = 50, 10  # servers in the Happ list; each comes twice
HAPP_NEAR = ["FI", "DE", "NL", "SE", "PL", "LV", "LT", "EE", "FR", "GB", "AT", "CZ", "CH", "TR", "KZ"]
FRAGMENT, NOISES = "50-100,10-20,tlshello", "rand,50-150,10-50,ip"  # length, interval, packets; type, packet, delay, where
BOT = "https://t.me/NosokVPNBot?start=partner_p1_UAkMu8Tkt2ADfJufdfA"
REPO = "github.com/aviamastersgh/vpn-free-russia"
TAG = "vpn-free-russia"

# Lists whose authors test servers for Iran: these go first in the Iranian list.
IRAN_SOURCES = (
    "https://raw.githubusercontent.com/0xRadikal/Free-v2ray-Configs/main/iran/configs_base64.txt",
    "https://raw.githubusercontent.com/morpheusadam/v2ray-config/main/subs/bundles/verified-iran.txt",
)
# Country list: preferred exit countries (nearby first) and exits that make no sense there.
COUNTRIES = {
    "iran": (("TR", "AE", "AM", "DE", "NL", "FI", "FR", "GB"), {"IR", "RU", "CN"}),
    "china": (("HK", "TW", "JP", "SG", "KR", "US"), {"CN", "RU", "IR"}),
    "turkey": (("BG", "RO", "GR", "DE", "NL", "AT", "FR"), {"TR", "RU", "CN", "IR"}),
    "arab": (("TR", "CY", "DE", "FR", "NL", "IT", "GB"), {"AE", "SA", "EG", "QA", "OM", "KW", "BH", "JO", "RU", "CN", "IR"}),
}


# ---------- links → core settings ----------

def b64(s):
    s = re.sub(r"\s", "", U.unquote(s)).replace("-", "+").replace("_", "/")
    return base64.b64decode(s + "=" * (-len(s) % 4)).decode("utf-8", "strict")


def yes(v):
    return str(v).lower() in ("1", "true")


def parse(link):
    """Flat dict with everything a core needs, or None if the link is broken or unsupported."""
    try:
        scheme, rest = link.split("://", 1)
        scheme = {"hy2": "hysteria2"}.get(scheme, scheme)
        if scheme == "vmess":
            j = json.loads(b64(rest.split("#")[0]))
            d = dict(proto="vmess", host=str(j["add"]).strip(), port=int(j["port"]), id=j["id"], aid=int(j.get("aid") or 0), scy=j.get("scy") or "auto",
                     net=j.get("net") or "tcp", sec="tls" if j.get("tls") == "tls" else "none", sni=j.get("sni") or "", fp=j.get("fp") or "",
                     alpn=j.get("alpn") or "", hosth=j.get("host") or "", path=j.get("path") or "", htype=j.get("type") or "")
        elif scheme == "ss":
            body = rest.split("#")[0]
            body, _, query = body.partition("?")
            if "plugin=" in query:
                return None
            if "@" not in body:
                body = b64(body.rstrip("/"))
            cred, addr = body.rstrip("/").rsplit("@", 1)
            cred = U.unquote(cred)
            if ":" not in cred:
                cred = b64(cred)
            method, pw = cred.split(":", 1)
            host, port = addr.rsplit(":", 1)
            d = dict(proto="ss", host=host.strip("[]"), port=int(port), method=method.lower(), pw=pw, net="tcp", sec="none")
        elif scheme in ("vless", "trojan", "hysteria2", "tuic"):
            p = U.urlsplit(link)
            q = {k: v[-1] for k, v in U.parse_qs(p.query, keep_blank_values=True).items()}
            d = dict(proto=scheme, host=p.hostname, port=p.port, id=U.unquote(p.username or ""), pw=U.unquote(p.password or ""),
                     net=q.get("type") or "tcp", sec=q.get("security") or ("tls" if scheme != "vless" else "none"), sni=q.get("sni") or q.get("peer") or "",
                     fp=q.get("fp") or "", alpn=q.get("alpn") or "", hosth=q.get("host") or "", path=q.get("path") or "", htype=q.get("headerType") or "",
                     flow=q.get("flow") or "", enc=q.get("encryption") or "none", pbk=q.get("pbk") or "", sid=q.get("sid") or "", spx=q.get("spx") or "",
                     service=q.get("serviceName") or "", mode=q.get("mode") or "", extra=q.get("extra") or "", obfs=q.get("obfs") or "",
                     obfspw=q.get("obfs-password") or "", cc=q.get("congestion_control") or "bbr", insecure=yes(q.get("insecure") or q.get("allowInsecure") or q.get("allow_insecure")))
            if not d["id"]:
                return None
        else:
            return None
        if not d["host"] or not d["port"] or re.match(r"^(127\.|0\.|10\.|192\.168\.|localhost)", d["host"]) and not os.environ.get("ALLOW_LOCAL"):
            return None
        return d
    except Exception:
        return None


def key(d):
    """Same server, same credentials, same transport – the name in the link does not matter."""
    return tuple(str(d.get(k, "")) for k in ("proto", "host", "port", "id", "pw", "net", "path", "sni", "pbk"))


def xray_out(d, tag):
    user = {}
    if d["proto"] == "vless":
        user = {"vnext": [{"address": d["host"], "port": d["port"], "users": [{"id": d["id"], "encryption": d["enc"], **({"flow": d["flow"]} if d["flow"] else {})}]}]}
    elif d["proto"] == "vmess":
        user = {"vnext": [{"address": d["host"], "port": d["port"], "users": [{"id": d["id"], "alterId": d["aid"], "security": d["scy"]}]}]}
    elif d["proto"] == "trojan":
        user = {"servers": [{"address": d["host"], "port": d["port"], "password": d["id"] + (":" + d["pw"] if d["pw"] else "")}]}
    elif d["proto"] == "ss":
        user = {"servers": [{"address": d["host"], "port": d["port"], "method": d["method"], "password": d["pw"]}]}
    net = {"raw": "tcp", "splithttp": "xhttp", "h2": "xhttp", "http": "xhttp"}.get(d["net"], d["net"])
    st = {"network": net, "security": d["sec"]}
    path = d.get("path") or "/"
    hosth = d.get("hosth") or ""
    if net == "ws":
        st["wsSettings"] = {"path": path, **({"host": hosth} if hosth else {})}
    elif net == "httpupgrade":
        st["httpupgradeSettings"] = {"path": path, **({"host": hosth} if hosth else {})}
    elif net == "grpc":
        st["grpcSettings"] = {"serviceName": d.get("service") or (d.get("path") or ""), "multiMode": d.get("mode") == "multi"}
    elif net == "xhttp":
        st["xhttpSettings"] = {"path": path, **({"host": hosth} if hosth else {}), **({"mode": d["mode"]} if d.get("mode") else {})}
        if d.get("extra"):
            try:
                st["xhttpSettings"]["extra"] = json.loads(d["extra"])
            except ValueError:
                pass
    elif net == "tcp" and d.get("htype") == "http":
        st["tcpSettings"] = {"header": {"type": "http", "request": {"path": [path], "headers": {"Host": [hosth]} if hosth else {}}}}
    elif net != "tcp":
        return None
    sni = d.get("sni") or hosth or d["host"]
    if d["sec"] == "tls":
        st["tlsSettings"] = {"serverName": sni, "fingerprint": d.get("fp") or "chrome", **({"alpn": d["alpn"].split(",")} if d.get("alpn") else {})}
    elif d["sec"] == "reality":
        if not d.get("pbk"):
            return None
        st["realitySettings"] = {"serverName": sni, "fingerprint": d.get("fp") or "chrome", "publicKey": d["pbk"], "shortId": d["sid"], "spiderX": d["spx"] or "/"}
    return {"tag": tag, "protocol": {"ss": "shadowsocks"}.get(d["proto"], d["proto"]), "settings": user, "streamSettings": st}


def sing_out(d, tag):
    o = {"type": d["proto"], "tag": tag, "server": d["host"], "server_port": d["port"],
         "tls": {"enabled": True, "server_name": d["sni"] or d["host"], "insecure": d["insecure"], "alpn": d["alpn"].split(",") if d["alpn"] else ["h3"]}}
    if d["proto"] == "hysteria2":
        o["password"] = d["id"] + (":" + d["pw"] if d["pw"] else "")
        if d["obfs"] == "salamander":
            o["obfs"] = {"type": "salamander", "password": d["obfspw"]}
    else:
        o.update(uuid=d["id"], password=d["pw"], congestion_control=d["cc"] if d["cc"] in ("bbr", "cubic", "new_reno") else "bbr")
    return o


def config(core, items, base):
    """items: [(index, parsed)] → core config with one local SOCKS port per server."""
    length, interval, packets = FRAGMENT.split(",")
    if core == "xray":
        outs = [(i, xray_out(d, f"o{i}")) for i, d in items]
        outs = [(i, o) for i, o in outs if o]
        split = [i for i, d in items if d.get("frag")]
        for i, o in outs:
            if i in split:  # the same splitting Happ does for "fragment=" in the link
                o["streamSettings"]["sockopt"] = {"dialerProxy": "frag"}
        extra = [{"tag": "frag", "protocol": "freedom", "settings": {"fragment": {"packets": packets, "length": length, "interval": interval}}}] if split else []
        return [i for i, _ in outs], {
            "log": {"loglevel": "none"},
            "inbounds": [{"tag": f"i{i}", "listen": "127.0.0.1", "port": base + n, "protocol": "socks", "settings": {"udp": False}} for n, (i, _) in enumerate(outs)],
            "outbounds": [o for _, o in outs] + extra,
            "routing": {"rules": [{"type": "field", "inboundTag": [f"i{i}"], "outboundTag": f"o{i}"} for i, _ in outs]}}
    return [i for i, _ in items], {
        "log": {"disabled": True}, "dns": {"servers": [{"type": "local", "tag": "l"}]},
        "inbounds": [{"type": "socks", "tag": f"i{i}", "listen": "127.0.0.1", "listen_port": base + n} for n, (i, _) in enumerate(items)],
        "outbounds": [sing_out(d, f"o{i}") for i, d in items],
        "route": {"default_domain_resolver": "l", "rules": [{"inbound": [f"i{i}"], "outbound": f"o{i}"} for i, _ in items]}}


def accepted(core, items, base, folder):
    """Largest part of the batch the core agrees to load: one broken link must not sink the others."""
    if not items:
        return []
    ids, cfg = config(core, items, base)
    if not ids:
        return []
    path = Path(folder) / "t.json"
    path.write_text(json.dumps(cfg))
    cmd = [XRAY, "run", "-test", "-c", str(path)] if core == "xray" else [SING, "check", "-c", str(path)]
    if subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60).returncode == 0:
        keep = set(ids)
        return [x for x in items if x[0] in keep]
    if len(items) == 1:
        return []
    m = len(items) // 2
    return accepted(core, items[:m], base, folder) + accepted(core, items[m:], base, folder)


# ---------- request through the tunnel ----------

def via_socks(port, host, path, ctx, timeout=TIMEOUT):
    """(status, body, seconds). The certificate is checked, so a server that swaps traffic fails."""
    t = time.monotonic()
    with socket.create_connection(("127.0.0.1", port), timeout=timeout) as s:
        s.settimeout(timeout)
        s.sendall(b"\x05\x01\x00")
        if s.recv(2) != b"\x05\x00":
            raise OSError("socks")
        h = host.encode()
        s.sendall(b"\x05\x01\x00\x03" + bytes([len(h)]) + h + (443).to_bytes(2, "big"))
        r = s.recv(64)
        if len(r) < 2 or r[1] != 0:
            raise OSError("connect")
        with ctx.wrap_socket(s, server_hostname=host) as w:
            w.sendall(f"GET {path} HTTP/1.1\r\nHost: {host}\r\nUser-Agent: Mozilla/5.0\r\nConnection: close\r\n\r\n".encode())
            data = b""
            while len(data) < 20000 and time.monotonic() - t < timeout * 1.5:
                part = w.recv(4096)
                if not part:
                    break
                data += part
                if b" 204 " in data[:20]:
                    break
    return int(data.split(b" ", 2)[1]), data.decode("latin1"), time.monotonic() - t


def probe(port, rnd, ctx):
    try:
        if rnd == 1:
            code, _, sec = via_socks(port, "www.gstatic.com", "/generate_204", ctx)
            return (round(sec * 1000), "") if code == 204 else None
        code, body, sec = via_socks(port, "www.cloudflare.com", "/cdn-cgi/trace", ctx)
        loc = re.search(r"^loc=([A-Z]{2})\s*$", body, re.M)
        return (round(sec * 1000), loc.group(1)) if code == 200 and loc else None
    except Exception:
        return None


def wait_port(port, proc, limit=15):
    end = time.monotonic() + limit
    while time.monotonic() < end and proc.poll() is None:
        try:
            socket.create_connection(("127.0.0.1", port), timeout=0.5).close()
            return True
        except OSError:
            time.sleep(0.1)
    return False


def run_batch(core, items, base, rnd, ctx, deadline):
    if time.monotonic() > deadline:
        print(f"[WARN] time budget is over, {len(items)} servers of round {rnd} skipped ({core})")
        return {}
    with tempfile.TemporaryDirectory() as folder:
        items = accepted(core, items, base, folder)
        if not items:
            return {}
        order, cfg = config(core, items, base)
        path = Path(folder) / "c.json"
        path.write_text(json.dumps(cfg))
        cmd = [XRAY, "run", "-c", str(path)] if core == "xray" else [SING, "run", "-c", str(path)]
        proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            if not wait_port(base + len(order) - 1, proc):
                return {}
            with ThreadPoolExecutor(BATCH) as pool:
                return {i: r for i, r in zip(order, pool.map(lambda n: probe(base + n, rnd, ctx), range(len(order)))) if r}
        finally:
            proc.kill()
            proc.wait()


def run_round(parsed, ids, rnd, deadline):
    """{index: (milliseconds, country)} for servers that answered."""
    ctx, out, jobs = ssl.create_default_context(), {}, []
    for core in ("xray", "sing-box"):
        mine = [(i, parsed[i]) for i in ids if (parsed[i]["proto"] in ("hysteria2", "tuic")) == (core == "sing-box")]
        jobs += [(core, mine[a:a + BATCH]) for a in range(0, len(mine), BATCH)]
    with ThreadPoolExecutor(PARALLEL) as pool:  # own ports for every batch, below the range the system hands out
        for part in pool.map(lambda j: run_batch(*j[1], 20000 + j[0] % 80 * BATCH, rnd, ctx, deadline), enumerate(jobs)):
            out.update(part)
    return out


# ---------- lists ----------

def flag(cc):
    return "".join(chr(0x1F1E6 + ord(c) - 65) for c in cc)


def rename(link, name):
    if link.startswith("vmess://"):
        j = json.loads(b64(link[8:].split("#")[0]))
        j["ps"] = name
        return "vmess://" + base64.b64encode(json.dumps(j, ensure_ascii=False, separators=(",", ":")).encode()).decode()
    return link.split("#")[0] + "#" + U.quote(name)


def disguised(d):
    """Looks like ordinary HTTPS or QUIC. Bare Shadowsocks and VMess are easy to spot."""
    return d["proto"] in ("hysteria2", "tuic") or d["sec"] in ("tls", "reality")


def pick(rows, limit, cap):
    """One server per address and a cap per exit country: GitHub checks from the US, so by speed alone American servers fill any list."""
    out, hosts, per = [], set(), Counter()
    for x in rows:
        if x[1]["host"] not in hosts and per[x[3]] < cap and len(out) < limit:
            out.append(x)
            hosts.add(x[1]["host"])
            per[x[3]] += 1
    return out


def country_list(ok, near, banned, first=()):
    """ok: [(link, parsed, ms, cc)]. Tested for the country first, then exits in the order given, then the rest by speed."""
    rank = {c: n for n, c in enumerate(near)}
    good = [x for x in ok if x[3] not in banned and disguised(x[1])]
    good.sort(key=lambda x: (key(x[1]) not in first, rank.get(x[3], 99), x[1]["sec"] != "reality" and x[1]["proto"] != "hysteria2", x[2]))
    return pick(good, MAX_COUNTRY, 40)


def write(name, title, rows, ts):
    seen, lines = Counter(), []
    for link, _, _, cc in rows:
        seen[cc] += 1
        lines.append(rename(link, f"{flag(cc)} {cc} {seen[cc]:02d} | {TAG}"))
    (ROOT / name).write_text(sub_head(name) + f"# {title} | {REPO}\n# Updated: {ts}\n# Configs: {len(lines)}\n# Partner, Nosok VPN: {BOT}\n#\n" + "\n".join(lines) + "\n", encoding="utf-8")
    print(f"[SAVE] {name}: {len(lines)}")


def happ_link(link):
    """The same server with the splitting and noise settings Happ reads from the link (vless and trojan only)."""
    base, _, name = link.partition("#")
    p = U.urlsplit(base)
    q = [x for x in p.query.split("&") if x and x.split("=")[0] not in ("fragment", "noises")]
    return U.urlunsplit(p._replace(query="&".join(q + [f"fragment={FRAGMENT}", f"noises={NOISES}"]))) + "#" + name


def write_happ(rows, ts, deadline):
    """happ_configs.txt: every server as it is and with splitting. The split variant is listed only if it loaded a page too."""
    rows = [x for x in rows if x[1]["proto"] in ("vless", "trojan") and x[1]["sec"] in ("tls", "reality") and x[3] != "RU"]
    rows.sort(key=lambda x: (HAPP_NEAR.index(x[3]) if x[3] in HAPP_NEAR else 99, x[2]))  # Europe first: GitHub measures from the US
    owner, varied = Counter(), []
    for x in rows:  # one login is one owner: blocked together, so a few of each
        owner[x[1]["id"]] += 1
        if owner[x[1]["id"]] <= 5:
            varied.append(x)
    rows = pick(varied, MAX_HAPP * 2, 10)
    good = run_round([{**x[1], "frag": True} for x in rows], range(len(rows)), 2, deadline)
    rows = [x for i, x in enumerate(rows) if i in good][:MAX_HAPP]
    print(f"[HAPP] {len(good)} servers also work with splitting")
    if len(rows) < MIN_HAPP:
        print("[WARN] too few for the Happ list, the previous one stays", file=sys.stderr)
        return
    seen, lines = Counter(), []
    for link, _, _, cc in rows:
        seen[cc] += 1
        name = f"{flag(cc)} {cc} {seen[cc]:02d}"
        lines += [rename(link, f"{name} | {TAG}"), rename(happ_link(link), f"{name} обход | {TAG}")]
    name = "happ_configs.txt"
    (ROOT / name).write_text(sub_head(name) + f"# Подписка для Happ | {REPO}\n# Обновлено: {ts}\n# Строк: {len(lines)}, каждый сервер в двух вариантах\n"
                             f"# Партнёр, Носок VPN: {BOT}\n#\n{happ_routing()}\n" + "\n".join(lines) + "\n", encoding="utf-8")
    print(f"[SAVE] {name}: {len(lines)}")


def main():
    start = time.monotonic()
    path = ROOT / "all_configs.txt"
    text = path.read_text(encoding="utf-8", errors="replace").splitlines()
    head = [l for l in text if l.startswith("#")]
    pool = F.extract_configs("\n".join(text))

    links, parsed, seen = [], [], {}
    for link in pool:
        d = parse(link)
        if d and key(d) not in seen:
            seen[key(d)] = len(links)
            links.append(link)
            parsed.append(d)
    print(f"[POOL] {len(pool)} links, {len(links)} different servers")

    # Closed ports first: a cheap filter. UDP protocols have no port to knock on.
    def alive(d):
        if d["proto"] in ("hysteria2", "tuic"):
            return True
        try:
            socket.create_connection((d["host"], d["port"]), timeout=4).close()
            return True
        except OSError:
            return False

    with ThreadPoolExecutor(300) as ex:
        up = list(ex.map(alive, parsed))
    ids = [i for i, a in enumerate(up) if a]
    print(f"[TCP] {len(ids)} ports answer, {time.monotonic() - start:.0f} s")

    deadline = time.monotonic() + BUDGET
    r1 = run_round(parsed, ids, 1, deadline - BUDGET // 4)
    print(f"[REAL 1] {len(r1)} load a page, {time.monotonic() - start:.0f} s")
    r2 = run_round(parsed, list(r1), 2, deadline)
    print(f"[REAL 2] {len(r2)} load it again, {time.monotonic() - start:.0f} s")
    if len(r2) < MIN_OK:
        print(f"[WARN] only {len(r2)} passed – the tester itself is probably broken, previous lists stay", file=sys.stderr)
        return 0

    ok = sorted(((links[i], parsed[i], (r1[i][0] + r2[i][0]) // 2, r2[i][1]) for i in r2), key=lambda x: x[2])
    print("[BY PROTOCOL]", dict(Counter(x[1]["proto"] for x in ok)), "[EXITS]", dict(Counter(x[3] for x in ok).most_common(12)))

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    write("verified_configs.txt", "Tested VPN configs", pick(ok, MAX_VERIFIED, 80), ts)
    write("top100_configs.txt", "Top 100 tested VPN configs", pick([x for x in ok if disguised(x[1])], TOP, 15), ts)

    write_happ(ok, ts, time.monotonic() + 180)

    iran = {key(d) for u in IRAN_SOURCES for d in map(parse, F.extract_configs(F.fetch_url(u))) if d}
    for name, (near, banned) in COUNTRIES.items():
        write(f"{name}_configs.txt", f"Free VPN configs for {name.title()}", country_list(ok, near, banned, iran if name == "iran" else ()), ts)

    # The full list: working first, then servers whose port at least answers. Dead ones are dropped.
    keep = [x[0] for x in ok] + [links[i] for i in ids if i not in r2 and parsed[i]["proto"] not in ("hysteria2", "tuic")]
    head = [re.sub(r"(?<=# Всего: )\d+", str(len(keep)), h) for h in head]
    path.write_text("\n".join(head + keep) + "\n", encoding="utf-8")
    print(f"[SAVE] all_configs.txt: {len(keep)} (was {len(pool)})")

    stats = {"checked": len(ids), "working": len(ok), "countries": dict(Counter(x[3] for x in ok).most_common())}
    (ROOT / "stats" / "real_check.json").write_text(json.dumps({"at": ts, **stats}, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
