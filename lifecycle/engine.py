"""Lifecycle engine: detect -> guardrail -> plan -> (dry-run) execute -> tamper-evident audit.
Pure standard library. Plug a real Executor in to act on cloud / on-prem / SaaS.
"""
import hashlib, json, time, operator
from dataclasses import dataclass, field

OPS = {">=": operator.ge, "<=": operator.le, "==": operator.eq, "!=": operator.ne, ">": operator.gt, "<": operator.lt}
REGULATED = {"restricted", "financial", "personal"}

# Neutral "healthy resource" used for defaults and tests.
BASE = dict(type="generic", age_days=400, idle_days=0, in_iac=True, owner_active=True, has_owner_tag=True,
            env="prod", cost_month=10.0, legal_hold=False, public=False, encrypted=True, cert_days_left=365,
            ref_count=5, backup_ok=True, data_class="internal", unused_pct=0, ttl_expired=False,
            region_monitored=True, source_exists=True, attestation_days=10, team_active=True,
            project_state="active", lease_renewed=True, retention_expired=False, disposal_cert=True,
            retired=False, sanitized=True, cpu_p95=40, connections_30d=100, attached=True,
            req_30d=1000, utilization=90, target_exists=True, rotated_days=30, contract_active=True)

@dataclass(frozen=True)
class Cond:
    field: str
    op: str
    value: object
    def holds(self, r):
        return OPS[self.op](r.get(self.field, BASE.get(self.field)), self.value)

@dataclass
class Rule:
    id: str
    title: str
    rtype: str
    conds: list
    grace_days: int = 14
    quarantine_days: int = 30
    def matches(self, r):
        return (self.rtype == "any" or r.get("type") == self.rtype) and all(c.holds(r) for c in self.conds)

class AuditLog:
    """Hash-chained, append-only. Any edit to history breaks verify()."""
    def __init__(self):
        self.entries, self.head = [], "0" * 64
    def append(self, actor, action, resource, detail=None):
        e = dict(ts=time.time(), actor=actor, action=action, resource=resource, detail=detail or {}, prev=self.head)
        self.head = hashlib.sha256(json.dumps(e, sort_keys=True).encode()).hexdigest()
        e["hash"] = self.head
        self.entries.append(e)
    def verify(self):
        prev = "0" * 64
        for e in self.entries:
            body = {k: v for k, v in e.items() if k != "hash"}
            if body["prev"] != prev or hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != e["hash"]:
                return False
            prev = e["hash"]
        return True

def evaluate(resources, rule):
    return [r for r in resources if rule.matches(r)]

def build_plan(r, rule):
    """Guardrails first, then a reversible-first step ladder."""
    rid = r["id"]
    if r.get("legal_hold", False):
        return dict(resource=rid, status="BLOCKED", reason="legal hold", steps=[], approvals=0, monthly_savings=0.0)
    regulated = r.get("data_class", "internal") in REGULATED
    prod = r.get("env") == "prod"
    approvals = 2 if (prod or regulated) else 1 if r.get("ref_count", 0) > 0 else 0
    grace = rule.grace_days + (14 if r.get("ref_count", 0) > 0 else 0)
    steps = [dict(step="NOTIFY_OWNER", wait_days=grace)]
    if r.get("ref_count", 0) > 0:
        steps.append(dict(step="DEPENDENCY_CHECK", wait_days=0))
    steps.append(dict(step="QUARANTINE", reversible=True, wait_days=rule.quarantine_days))
    if not r.get("backup_ok", True) or regulated:
        steps.append(dict(step="SNAPSHOT_AND_VERIFY", reversible=True, wait_days=0))
    if regulated:
        steps.append(dict(step="CRYPTO_SHRED_OR_SANITIZE", reversible=False, wait_days=0))
    steps.append(dict(step="DELETE", reversible=False, wait_days=0, requires_approvals=approvals))
    steps.append(dict(step="ISSUE_DISPOSAL_CERTIFICATE", wait_days=0))
    return dict(resource=rid, status="PLANNED", rule=rule.id, approvals=approvals, steps=steps,
                monthly_savings=float(r.get("cost_month", 0)), total_wait_days=sum(s["wait_days"] for s in steps))

class DryRunExecutor:
    """Replace with a real executor (cloud SDK, ServiceNow, mainframe scheduler...). Never acts by default."""
    def run(self, plan, audit):
        for s in plan["steps"]:
            audit.append("engine", "DRY_RUN_" + s["step"], plan["resource"], s)

def run_pipeline(resources, rule, executor=None, audit=None):
    audit = audit or AuditLog(); executor = executor or DryRunExecutor()
    plans = []
    for r in evaluate(resources, rule):
        audit.append("engine", "FLAGGED", r["id"], dict(rule=rule.id))
        p = build_plan(r, rule)
        if p["status"] == "BLOCKED":
            audit.append("engine", "BLOCKED", r["id"], dict(reason=p["reason"]))
        else:
            executor.run(p, audit)
        plans.append(p)
    return plans, audit

def report(rule, plans, audit):
    ok = [p for p in plans if p["status"] == "PLANNED"]
    lines = [f"# {rule.title}", f"Rule: {rule.id}", f"Flagged: {len(plans)} | Planned: {len(ok)} | Blocked: {len(plans)-len(ok)}",
             f"Projected monthly savings: ${sum(p['monthly_savings'] for p in ok):,.2f}",
             f"Audit chain intact: {audit.verify()} (head {audit.head[:12]})"]
    for p in plans:
        lines.append(f"- {p['resource']}: {p['status']}" + (f" ({p['reason']})" if p["status"]=="BLOCKED" else
                     f", approvals={p['approvals']}, ~{p['total_wait_days']}d to completion"))
    return "\n".join(lines)
