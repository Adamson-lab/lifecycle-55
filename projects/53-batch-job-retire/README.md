# 53 · batch-job-retire
**Category:** Platform, SaaS & Enterprise

## The problem (in executive language)
Legacy mainframe and batch jobs run for a year with no consumer.

## What it delivers
Safe path to retire legacy cost in banks and agencies.

## Detection rule (`rule.py`)
Resource type: `batch_job`
- `idle_days >= 365`

## What happens when it fires
1. **Guardrails:** legal hold blocks everything. Production or regulated data requires two approvers. Referenced assets require a dependency check.
2. **Reversible first:** notify owner (60-day grace), quarantine, verified snapshot where needed.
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
