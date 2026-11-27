# 04 · shadow-ledger
**Category:** Discovery & Inventory

## The problem (in executive language)
Spend appears on the bill with no CMDB record or owner.

## What it delivers
Finance can attribute 100% of spend; unexplained spend becomes an exception list.

## Detection rule (`rule.py`)
Resource type: `any`
- `has_owner_tag == False`
- `cost_month >= 500`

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
