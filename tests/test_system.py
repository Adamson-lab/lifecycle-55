import sys, os, json, threading, urllib.request, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lifecycled.store import Store
from lifecycled.service import Lifecycle, DAY
from lifecycled.rules import load_rules
from lifecycled.executors import DryRun
from lifecycled.api import serve, parse_tokens
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
class Rec:
    real = True
    def __init__(s): s.calls = []
    def execute(s, step, res, f): s.calls.append(step); return {"ok": True}
class Clock:
    t = 1_000_000.0
    def __call__(s): return s.t
RES = {"id": "vm-1", "type": "vm", "cpu_p95": 1, "idle_days": 30, "env": "prod", "owner": "carol", "cost_month": 800}

def mk(ex, armed):
    clk = Clock(); svc = Lifecycle(Store(), load_rules(os.path.join(ROOT, "projects"), {"33-zombie-compute"}), ex, armed, clk); return svc, clk

class T(unittest.TestCase):
    def test_full_lifecycle_armed(self):
        ex = Rec(); svc, clk = mk(ex, True); svc.ingest([RES]); self.assertEqual(svc.scan(), 1)
        svc.tick(); self.assertEqual(ex.calls, ["NOTIFY_OWNER"])
        clk.t += 13 * DAY; svc.tick(); self.assertEqual(ex.calls, ["NOTIFY_OWNER"])        # grace not over
        clk.t += 2 * DAY; svc.tick(); self.assertIn("QUARANTINE", ex.calls)
        clk.t += 31 * DAY; svc.tick(); self.assertEqual(svc.finding(1)["state"], "AWAITING_APPROVAL"); self.assertNotIn("DELETE", ex.calls)
        with self.assertRaises(PermissionError): svc.approve(1, "carol")                    # owner can't approve
        svc.approve(1, "alice"); svc.tick(); self.assertEqual(svc.finding(1)["state"], "AWAITING_APPROVAL")  # needs 2
        svc.approve(1, "bola"); svc.tick(); self.assertEqual(svc.finding(1)["state"], "COMPLETED"); self.assertIn("DELETE", ex.calls)
        ok, n = svc.s.verify(); self.assertTrue(ok); self.assertGreater(n, 5)
    def test_unarmed_never_deletes(self):
        ex = Rec(); svc, clk = mk(ex, False); svc.ingest([RES]); svc.scan()
        for _ in range(4): svc.tick(); clk.t += 40 * DAY
        svc.approve(1, "alice"); svc.approve(1, "bola"); svc.tick()
        self.assertNotIn("DELETE", ex.calls); self.assertEqual(svc.finding(1)["state"], "DRY_RUN_COMPLETE")
    def test_legal_hold_midflight_and_recovery(self):
        ex = Rec(); svc, clk = mk(ex, True); svc.ingest([RES]); svc.scan(); svc.tick()
        svc.ingest([dict(RES, legal_hold=True)]); clk.t += 99 * DAY; svc.tick(); self.assertEqual(svc.finding(1)["state"], "BLOCKED"); self.assertNotIn("DELETE", ex.calls)
        svc2, clk2 = mk(Rec(), True); svc2.ingest([RES]); svc2.scan(); svc2.tick(); svc2.ingest([dict(RES, cpu_p95=60)]); svc2.tick()
        self.assertEqual(svc2.finding(1)["state"], "CANCELLED")                              # resource came back to life
    def test_owner_objection_pauses_then_expires(self):
        ex = Rec(); svc, clk = mk(ex, True); svc.ingest([RES]); svc.scan(); svc.tick(); svc.object_(1, "carol", "month-end batch", 10)
        clk.t += 5 * DAY; svc.tick(); self.assertEqual(svc.finding(1)["state"], "EXCEPTION")
        clk.t += 6 * DAY; svc.tick(); self.assertNotEqual(svc.finding(1)["state"], "EXCEPTION")
    def test_tamper_detected(self):
        svc, _ = mk(DryRun(), False); svc.ingest([RES]); svc.scan()
        svc.s.x("UPDATE audit SET body=replace(body,'FLAGGED','NOTHING') WHERE seq=2"); self.assertFalse(svc.s.verify()[0])
    def test_http_api_authz(self):
        svc, _ = mk(DryRun(), False); tokens = parse_tokens("A=admin:ops,B=approver:alice,V=viewer:v")
        srv = serve(svc, tokens, "127.0.0.1", 0); threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{srv.server_port}"
        def call(m, p, tok=None, body=None):
            r = urllib.request.Request(base + p, json.dumps(body).encode() if body is not None else None, {"Authorization": f"Bearer {tok}"} if tok else {}, method=m)
            try:
                with urllib.request.urlopen(r) as x: return x.status, json.load(x) if x.headers["Content-Type"] == "application/json" else x.read()
            except urllib.error.HTTPError as e: return e.code, None
        self.assertEqual(call("GET", "/health")[0], 200)
        self.assertEqual(call("GET", "/findings")[0], 401)
        self.assertEqual(call("POST", "/ingest", "V", {"resources": [RES]})[0], 403)
        self.assertEqual(call("POST", "/ingest", "A", {"resources": [RES]})[0], 200)
        self.assertEqual(call("POST", "/scan", "A", {})[0], 200)
        self.assertEqual(len(call("GET", "/findings", "V")[1]), 1)
        self.assertEqual(call("POST", "/findings/1/approve", "V", {})[0], 403)
        self.assertEqual(call("POST", "/findings/1/approve", "B", {})[0], 200)
        self.assertTrue(call("GET", "/audit/verify", "V")[1]["intact"]); self.assertEqual(call("GET", "/metrics", "V")[0], 200); srv.shutdown()
if __name__ == "__main__": unittest.main()
