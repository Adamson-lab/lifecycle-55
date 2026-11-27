"""Core workflow. States: OPEN -> AWAITING_APPROVAL -> (COMPLETED | DRY_RUN_COMPLETE)
side exits: BLOCKED (legal hold) | EXCEPTION (owner objection) | CANCELLED (recovered/rejected) | FAILED."""
import json, time, hashlib
from lifecycle.engine import build_plan
DAY = 86400
ACTIVE = ("OPEN", "AWAITING_APPROVAL")
IRREVERSIBLE = {"DELETE", "CRYPTO_SHRED_OR_SANITIZE"}

class Lifecycle:
    def __init__(self, store, rules, executor, armed=False, clock=time.time):
        self.s, self.rules, self.ex, self.armed, self.clock = store, rules, executor, armed, clock
    # ---- ingest & detect
    def ingest(self, records, source="api"):
        now = self.clock()
        for r in records:
            self.s.x("INSERT INTO resources(id,body,source,seen) VALUES(?,?,?,?) ON CONFLICT(id) DO UPDATE SET body=excluded.body,source=excluded.source,seen=excluded.seen",
                     r["id"], json.dumps(r), source, now)
        self.s.audit("system", "INGEST", source, {"count": len(records)}, now); return len(records)
    def resource(self, rid):
        r = self.s.q("SELECT body FROM resources WHERE id=?", rid); return json.loads(r[0]["body"]) if r else None
    def scan(self):
        now, created = self.clock(), 0
        for row in self.s.q("SELECT body FROM resources"):
            res = json.loads(row["body"])
            for rule in self.rules.values():
                if not rule.matches(res): continue
                if self.s.q("SELECT 1 FROM findings WHERE rule=? AND resource=?", rule.id, res["id"]): continue
                plan = build_plan(res, rule); st = "BLOCKED" if plan["status"] == "BLOCKED" else "OPEN"
                fid = self.s.x("INSERT INTO findings(rule,resource,state,step,step_started,plan,created) VALUES(?,?,?,?,?,?,?)",
                               rule.id, res["id"], st, 0, now, json.dumps(plan), now)
                self.s.audit("engine", "FLAGGED" if st == "OPEN" else "BLOCKED", fid, {"rule": rule.id, "resource": res["id"]}, now); created += 1
        return created
    # ---- human actions
    def approve(self, fid, who, decision="approve"):
        f = self.finding(fid)
        if not f or f["state"] not in ACTIVE: raise ValueError("finding not awaiting action")
        res = self.resource(f["resource"]) or {}
        if who in (res.get("owner"), res.get("created_by")): raise PermissionError("separation of duties: owner cannot approve")
        self.s.x("INSERT OR REPLACE INTO approvals VALUES(?,?,?,?)", fid, who, decision, self.clock())
        self.s.audit(who, "APPROVAL_" + decision.upper(), fid, {}, self.clock())
        if decision == "reject": self._set(fid, state="CANCELLED"); self.s.audit(who, "CANCELLED", fid, {"reason": "rejected"}, self.clock())
        return self.finding(fid)
    def object_(self, fid, who, reason, days=90):
        f = self.finding(fid)
        if not f or f["state"] not in ACTIVE: raise ValueError("finding not active")
        plan = f["plan"]; plan["exception_until"] = self.clock() + days * DAY
        self._set(fid, state="EXCEPTION", plan=json.dumps(plan))
        self.s.audit(who, "OWNER_OBJECTION", fid, {"reason": reason, "days": days}, self.clock()); return self.finding(fid)
    # ---- engine loop
    def tick(self):
        now, moved = self.clock(), 0
        for r in self.s.q("SELECT id FROM findings WHERE state IN ('OPEN','AWAITING_APPROVAL','EXCEPTION')"):
            moved += self._advance(self.finding(r["id"]), now)
        return moved
    def _advance(self, f, now):
        fid, plan = f["id"], f["plan"]; res = self.resource(f["resource"])
        if f["state"] == "EXCEPTION":
            if now < plan.get("exception_until", 0): return 0
            self._set(fid, state="OPEN", step_started=now); self.s.audit("engine", "EXCEPTION_EXPIRED", fid, {}, now); f["state"] = "OPEN"
        if res is None: return self._end(fid, "CANCELLED", "resource no longer exists", now)
        if res.get("legal_hold"): return self._end(fid, "BLOCKED", "legal hold", now)
        if not self.rules[f["rule"]].matches(res): return self._end(fid, "CANCELLED", "resource recovered (no longer matches rule)", now)
        steps, i, start, moved = plan["steps"], f["step"], f["step_started"], 0
        self._set(fid, state="OPEN") if f["state"] == "AWAITING_APPROVAL" else None
        while i < len(steps):
            s = steps[i]
            if now < start + (steps[i - 1]["wait_days"] if i else 0) * DAY: break
            if s["step"] == "DELETE":
                have = self.s.q("SELECT COUNT(*) c FROM approvals WHERE finding=? AND decision='approve'", fid)[0]["c"]
                if have < s.get("requires_approvals", 0):
                    self._set(fid, state="AWAITING_APPROVAL", step=i, step_started=start, plan=json.dumps(plan)); return moved
            try:
                detail = self._run(s, res, f, plan, now)
            except Exception as e:
                self._set(fid, state="FAILED", step=i, plan=json.dumps(plan)); self.s.audit("engine", "STEP_FAILED", fid, {"step": s["step"], "error": str(e)}, now); return moved
            self.s.audit("engine", s["step"], fid, detail, now); i += 1; start = now; moved += 1
        done = i >= len(steps)
        self._set(fid, step=i, step_started=start, plan=json.dumps(plan),
                  **({"state": ("DRY_RUN_COMPLETE" if plan.get("dry") else "COMPLETED")} if done else {}))
        return moved
    def _run(self, s, res, f, plan, now):
        name = s["step"]
        if name == "ISSUE_DISPOSAL_CERTIFICATE":
            ev = json.dumps({"resource": res, "plan": plan["steps"], "audit_head": self.s.verify()}, sort_keys=True, default=str)
            return {"certificate_sha256": hashlib.sha256(ev.encode()).hexdigest(), "dry_run": bool(plan.get("dry"))}
        if name in IRREVERSIBLE and not (self.armed and self.ex.real):
            plan["dry"] = True; return {"dry_run": True, "reason": "not armed"}
        out = self.ex.execute(name, res, {"id": f["id"], "rule": f["rule"]})
        if not self.ex.real: plan["dry"] = True
        return out
    def _end(self, fid, state, why, now):
        self._set(fid, state=state); self.s.audit("engine", state, fid, {"reason": why}, now); return 0
    # ---- helpers
    def finding(self, fid):
        r = self.s.q("SELECT * FROM findings WHERE id=?", fid)
        if not r: return None
        d = dict(r[0]); d["plan"] = json.loads(d["plan"]); return d
    def _set(self, fid, **kw):
        self.s.x("UPDATE findings SET " + ",".join(f"{k}=?" for k in kw) + " WHERE id=?", *kw.values(), fid)
    def report(self):
        by = {r["state"]: r["c"] for r in self.s.q("SELECT state,COUNT(*) c FROM findings GROUP BY state")}
        sav = sum(json.loads(r["plan"]).get("monthly_savings", 0) for r in self.s.q("SELECT plan FROM findings WHERE state IN ('OPEN','AWAITING_APPROVAL','COMPLETED','DRY_RUN_COMPLETE')"))
        ok, n = self.s.verify()
        return {"findings_by_state": by, "projected_monthly_savings": round(sav, 2), "audit_intact": ok, "audit_entries": n}
