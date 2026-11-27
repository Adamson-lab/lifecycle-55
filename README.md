# lifecycle-55
55 hands-on projects for **resource lifecycle and decommissioning automation**, built for enterprises, banks and public institutions.

One shared engine (`lifecycle/`, standard library only) and 55 policy packs (`projects/NN-name/`). Each pack has a rule, sample data, a runnable script and an executive-readable README.

```
make test              # runs all 55 packs plus audit tamper test
make demo              # runs project 01
python projects/18-four-eyes/run.py
```

Safety model: **dry-run by default**, legal hold always blocks, dual approval for production/regulated data, reversible steps first, hash-chained audit trail.

See `docs/EXEC_BRIEF.md` for the leadership summary and `docs/PROJECT_INDEX.md` for all 55.

Extend: write a real `Executor` (cloud SDK, ticketing, mainframe scheduler) and replace `DryRunExecutor`.

## Running the real system
```
export LIFECYCLE_TOKENS='adminTok=admin:ops,apprTok1=approver:alice,apprTok2=approver:bola'
export LIFECYCLE_SOURCES='file:/path/inventory.json'      # or .csv or https://cmdb/resources
python3 -m lifecycled                                      # API on :8080, scan+tick every 300s
curl -H 'Authorization: Bearer adminTok' localhost:8080/report
```
Or `docker compose up` (set ADMIN_TOKEN, APPROVER1_TOKEN, APPROVER2_TOKEN).

Endpoints: `GET /findings /findings/{id} /report /audit/verify /metrics`, `POST /ingest /scan /tick`, `POST /findings/{id}/approve|reject|object`.

Safety defaults: dry-run executor; irreversible steps need `LIFECYCLE_ARMED=1` AND `LIFECYCLE_EXECUTOR=webhook`; refuses to start without tokens.
Diagrams: `docs/ARCHITECTURE.md` (GitHub) or `docs/diagrams.html` (browser).
