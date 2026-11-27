# 18 · four-eyes
**Category:** Safe Decommission Workflow

## The problem (in executive language)
A single engineer can delete production assets.

## What it delivers
Enforced dual approval on every irreversible production action.

## Detection rule (`rule.py`)
Resource type: `any`
- `env == prod`
- `idle_days >= 120`

## What happens when it fires
1. **Guardrails:** legal hold blocks everything. Production or regulated data requires two approvers. Referenced assets require a dependency check.
2. **Reversible first:** notify owner (14-day grace), quarantine, verified snapshot where needed.
3. **Irreversible last:** delete or sanitise only after approvals, then a disposal certificate.
4. **Evidence:** every step is written to a hash-chained audit log.

## Run it
```
python run.py              # uses sample.json, dry-run only
python run.py my_inventory.json
```
Input is a JSON list of resource objects. Missing fields use the healthy defaults in `lifecycle/engine.py`.

## Taking it to production
Implement an `Executor` (the engine ships a `DryRunExecutor` that never acts), feed real inventory, and have Legal, Security and Compliance sign off on the thresholds. Retention periods and regulatory duties differ by jurisdiction and institution; the defaults here are illustrative, not legal advice.
