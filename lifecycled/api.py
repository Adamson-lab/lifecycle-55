import json, os, re, hmac, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
LEVEL = {"viewer": 1, "owner": 2, "approver": 3, "admin": 4}

def parse_tokens(spec):
    """LIFECYCLE_TOKENS='tokA=admin:ops,tokB=approver:alice,tokC=owner:bob'"""
    out = {}
    for p in filter(None, (spec or "").split(",")):
        t, rest = p.split("=", 1); role, _, user = rest.partition(":"); out[t] = (role, user or role)
    return out

def make_handler(svc, tokens):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def _send(self, code, body, ctype="application/json"):
            b = body.encode() if isinstance(body, str) else json.dumps(body, default=str).encode()
            self.send_response(code); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        def _who(self):
            t = self.headers.get("Authorization", "").removeprefix("Bearer ").strip()
            for k, v in tokens.items():
                if hmac.compare_digest(k, t): return v
        def _body(self):
            n = int(self.headers.get("Content-Length") or 0)
            if n > 5_000_000: raise ValueError("body too large")
            return json.loads(self.rfile.read(n) or b"{}")
        def _go(self, method):
            path = self.path.split("?")[0]; q = dict(x.split("=", 1) for x in (self.path.split("?") + [""])[1].split("&") if "=" in x)
            if path == "/health": return self._send(200, {"ok": True})
            who = self._who()
            if not who: return self._send(401, {"error": "unauthenticated"})
            role, user = who
            def need(r):
                if LEVEL[role] < LEVEL[r]: self._send(403, {"error": f"requires {r}"}); return False
                return True
            try:
                if method == "GET" and path == "/findings":
                    if not need("viewer"): return
                    rows = svc.s.q("SELECT id FROM findings" + (" WHERE state=?" if "state" in q else "") + " ORDER BY id LIMIT 500", *([q["state"]] if "state" in q else []))
                    return self._send(200, [svc.finding(r["id"]) for r in rows])
                m = re.fullmatch(r"/findings/(\d+)", path)
                if method == "GET" and m:
                    if not need("viewer"): return
                    f = svc.finding(int(m[1])); return self._send(200 if f else 404, f or {"error": "not found"})
                if method == "GET" and path == "/report":
                    return self._send(200, svc.report()) if need("viewer") else None
                if method == "GET" and path == "/audit/verify":
                    if not need("viewer"): return
                    ok, n = svc.s.verify(); return self._send(200, {"intact": ok, "entries": n})
                if method == "GET" and path == "/metrics":
                    if not need("viewer"): return
                    r = svc.report(); lines = [f'lifecycle_findings{{state="{k}"}} {v}' for k, v in r["findings_by_state"].items()]
                    lines += [f'lifecycle_projected_monthly_savings {r["projected_monthly_savings"]}', f'lifecycle_audit_intact {int(r["audit_intact"])}']
                    return self._send(200, "\n".join(lines) + "\n", "text/plain")
                if method == "POST" and path == "/ingest":
                    if not need("admin"): return
                    b = self._body(); return self._send(200, {"ingested": svc.ingest(b["resources"], b.get("source", "api"))})
                if method == "POST" and path == "/scan":
                    return self._send(200, {"created": svc.scan()}) if need("admin") else None
                if method == "POST" and path == "/tick":
                    return self._send(200, {"moved": svc.tick()}) if need("admin") else None
                m = re.fullmatch(r"/findings/(\d+)/(approve|reject|object)", path)
                if method == "POST" and m:
                    fid, act = int(m[1]), m[2]; b = self._body()
                    if act == "object":
                        if not need("owner"): return
                        return self._send(200, svc.object_(fid, user, b.get("reason", ""), int(b.get("days", 90))))
                    if not need("approver"): return
                    return self._send(200, svc.approve(fid, user, "approve" if act == "approve" else "reject"))
                self._send(404, {"error": "not found"})
            except PermissionError as e: self._send(403, {"error": str(e)})
            except (ValueError, KeyError, json.JSONDecodeError) as e: self._send(400, {"error": str(e)})
            except Exception as e: self._send(500, {"error": "internal error"}); print("ERR", e)
        do_GET = lambda s: s._go("GET"); do_POST = lambda s: s._go("POST")
    return H

def serve(svc, tokens, host="0.0.0.0", port=8080):
    return ThreadingHTTPServer((host, port), make_handler(svc, tokens))
