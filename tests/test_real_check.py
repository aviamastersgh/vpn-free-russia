"""The real check: link parsing always, tunnels through local servers when XRAY_BIN and SINGBOX_BIN exist."""
import base64
import http.server
import json
import os
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import real_check as r  # noqa: E402

UID = "b831381d-6324-4d53-ad4f-8cda48b30811"
VM = "vmess://" + base64.b64encode(json.dumps(dict(v="2", ps="old", add="1.2.3.4", port="443", id=UID, aid="0", net="ws", path="/x", host="h.com", tls="tls")).encode()).decode()


class Links(unittest.TestCase):
    def test_every_protocol(self):
        ss = base64.b64encode(b"aes-256-gcm:pw").decode()
        for link, proto in ((f"vless://{UID}@1.2.3.4:443?security=reality&pbk=k&sni=a.com#n", "vless"), (VM, "vmess"), ("trojan://p%40w@1.2.3.4:443?sni=a.com", "trojan"),
                            (f"ss://{ss}@1.2.3.4:8388#n", "ss"), ("hy2://pw@1.2.3.4:443?insecure=1", "hysteria2"), (f"tuic://{UID}:pw@1.2.3.4:443", "tuic")):
            self.assertEqual(r.parse(link)["proto"], proto)

    def test_broken_links_do_not_raise(self):
        for bad in ("vless://", "vmess://%%%", "ss://x", "trojan://@h:1", "vless://a@b:port", "wireguard://x", f"vless://{UID}@127.0.0.1:1"):
            self.assertIsNone(r.parse(bad), bad)

    def test_name_changes_but_server_does_not(self):
        for link in (VM, f"vless://{UID}@1.2.3.4:443?security=tls#old"):
            new = r.rename(link, "🇩🇪 DE 01 | vpn-free-russia")
            self.assertEqual(r.key(r.parse(new)), r.key(r.parse(link)))
            self.assertNotIn("old", new)

    def test_country_list(self):
        def row(host, ms, cc, sec="reality"):
            d = r.parse(f"vless://{UID}@{host}:443?security={sec}&pbk=k")
            return (host, d, ms, cc)
        ok = [row("a", 10, "US"), row("b", 90, "TR"), row("c", 5, "RU"), row("d", 99, "US"), row("e", 1, "TR", "none")]
        got = [x[0] for x in r.country_list(ok, ("TR",), {"RU"}, {r.key(ok[3][1])})]
        self.assertEqual(got, ["d", "b", "a"])  # tested for the country, nearby, the rest; Russian exit and bare traffic are out

    def test_happ_variant_is_the_same_server(self):
        link = f"vless://{UID}@1.2.3.4:443?security=reality&pbk=k&sni=a.com&fragment=1,2&path=%2Fa%3Fb#n"
        new = r.happ_link(link)
        self.assertEqual(r.key(r.parse(new)), r.key(r.parse(link)))
        self.assertEqual(new.count("fragment="), 1)
        self.assertIn("fragment=50-100,10-20,tlshello#n", new)
        _, cfg = r.config("xray", [(0, {**r.parse(link), "frag": True})], 20000)
        self.assertEqual(cfg["outbounds"][0]["streamSettings"]["finalmask"]["tcp"][0]["type"], "fragment")
        self.assertNotIn("noises", new)

    def test_one_country_cannot_fill_a_list(self):
        rows = [(f"u{i}", {"host": f"h{i}"}, i, "US") for i in range(9)] + [("same", {"host": "h0"}, 9, "DE"), ("de", {"host": "x"}, 10, "DE")]
        self.assertEqual([x[0] for x in r.pick(rows, 5, 3)], ["u0", "u1", "u2", "de"])


@unittest.skipUnless(os.path.exists(r.XRAY) and os.path.exists(r.SING), "no cores")
class Tunnels(unittest.TestCase):
    def test_only_working_servers_pass(self):
        with tempfile.TemporaryDirectory() as t:
            def cert(name, cn):
                subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "2", "-keyout", f"{t}/{name}.key", "-out", f"{t}/{name}.crt", "-subj", f"/CN={cn}",
                                "-addext", "subjectAltName=DNS:www.gstatic.com,DNS:www.cloudflare.com"], check=True, capture_output=True)
            cert("good", "good"), cert("fake", "fake")

            class H(http.server.BaseHTTPRequestHandler):
                def do_GET(self):
                    body = b"" if "204" in self.path else b"ip=1.1.1.1\nloc=DE\ntls=x\n"
                    self.send_response(200 if body else 204)
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)

                def log_message(self, *a):
                    pass
            for name, port in (("good", 9443), ("fake", 9444)):
                s = http.server.ThreadingHTTPServer(("127.0.0.1", port), H)
                c = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
                c.load_cert_chain(f"{t}/{name}.crt", f"{t}/{name}.key")
                s.socket = c.wrap_socket(s.socket, server_side=True)
                threading.Thread(target=s.serve_forever, daemon=True).start()

            def inb(port, proto, settings, tag="ok", stream=None):
                return {"tag": tag if tag == "swap" else f"in{port}", "listen": "127.0.0.1", "port": port, "protocol": proto, "settings": settings, **({"streamSettings": stream} if stream else {})}
            vless = {"clients": [{"id": UID}], "decryption": "none"}
            srv = {"log": {"loglevel": "none"}, "inbounds": [
                inb(9101, "vless", vless, stream={"network": "ws", "wsSettings": {"path": "/w"}}), inb(9102, "vmess", {"clients": [{"id": UID}]}),
                inb(9103, "shadowsocks", {"method": "aes-256-gcm", "password": "pw"}), inb(9104, "vless", vless, "swap"),
                inb(9105, "vless", vless, stream={"network": "xhttp", "xhttpSettings": {"path": "/x"}})],
                "outbounds": [{"tag": "ok", "protocol": "freedom", "settings": {"redirect": "127.0.0.1:9443"}}, {"tag": "swap", "protocol": "freedom", "settings": {"redirect": "127.0.0.1:9444"}}],
                "routing": {"rules": [{"type": "field", "inboundTag": ["swap"], "outboundTag": "swap"}]}}
            for i in srv["outbounds"]:
                i["settings"]["finalRules"] = [{"action": "allow"}]
            hy = {"log": {"disabled": True}, "inbounds": [{"type": "hysteria2", "listen": "127.0.0.1", "listen_port": 9106, "users": [{"password": "pw"}],
                  "tls": {"enabled": True, "alpn": ["h3"], "certificate_path": f"{t}/good.crt", "key_path": f"{t}/good.key"}}], "outbounds": [{"type": "direct", "tag": "d"}],
                  "route": {"rules": [{"action": "route-options", "override_address": "127.0.0.1", "override_port": 9443}]}}
            Path(f"{t}/s.json").write_text(json.dumps(srv)), Path(f"{t}/h.json").write_text(json.dumps(hy))
            procs = [subprocess.Popen([r.XRAY, "run", "-c", f"{t}/s.json"], stdout=subprocess.DEVNULL), subprocess.Popen([r.SING, "run", "-c", f"{t}/h.json"])]
            time.sleep(2)
            ss = base64.b64encode(b"aes-256-gcm:pw").decode()
            links = {
                "ws": f"vless://{UID}@127.0.0.1:9101?type=ws&path=%2Fw", "ss": f"ss://{ss}@127.0.0.1:9103", "xhttp": f"vless://{UID}@127.0.0.1:9105?type=xhttp&path=%2Fx",
                "vmess": "vmess://" + base64.b64encode(json.dumps(dict(add="127.0.0.1", port=9102, id=UID, net="tcp")).encode()).decode(),
                "hy2": "hysteria2://pw@127.0.0.1:9106?insecure=1",
                "bad id": f"vless://{UID[:-1]}2@127.0.0.1:9101?type=ws&path=%2Fw", "bad hy2": "hysteria2://no@127.0.0.1:9106?insecure=1", "closed": f"vless://{UID}@127.0.0.1:9199",
                "swapped certificate": f"vless://{UID}@127.0.0.1:9104", "core rejects it": f"ss://{base64.b64encode(b'rot13:pw').decode()}@127.0.0.1:9103"}
            try:
                with mock.patch.dict(os.environ, ALLOW_LOCAL="1", SSL_CERT_FILE=f"{t}/good.crt"):
                    parsed = [r.parse(x) for x in links.values()]
                    names = list(links)
                    one = r.run_round(parsed, range(len(parsed)), 1, time.monotonic() + 90)
                    two = r.run_round(parsed, list(one), 2, time.monotonic() + 90)
                self.assertEqual({names[i] for i in two}, {"ws", "ss", "xhttp", "vmess", "hy2"})
                self.assertEqual({c for _, c in two.values()}, {"DE"})
            finally:
                for p in procs:
                    p.kill()


if __name__ == "__main__":
    unittest.main()
