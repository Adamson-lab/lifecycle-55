import os, sys, threading, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)
from lifecycled.store import Store
from lifecycled.service import Lifecycle
from lifecycled.executors import DryRun, Webhook
from lifecycled.rules import load_rules
from lifecycled.connectors import load
from lifecycled.api import serve, parse_tokens
E = os.environ.get

def build():
    only = set(E("LIFECYCLE_RULES", "").split(",")) - {""}
    ex = Webhook(E("LIFECYCLE_EXECUTOR_URL"), E("LIFECYCLE_EXECUTOR_TOKEN", "")) if E("LIFECYCLE_EXECUTOR") == "webhook" else DryRun()
    return Lifecycle(Store(E("LIFECYCLE_DB", "lifecycle.db")), load_rules(os.path.join(ROOT, "projects"), only or None), ex, armed=E("LIFECYCLE_ARMED") == "1")

def loop(svc, interval):
    while True:
        try:
            for src in filter(None, E("LIFECYCLE_SOURCES", "").split(",")): svc.ingest(load(src), src)
            svc.scan(); svc.tick()
        except Exception as e: print("loop error:", e, flush=True)
        time.sleep(interval)

if __name__ == "__main__":
    svc = build(); tokens = parse_tokens(E("LIFECYCLE_TOKENS"))
    if not tokens: sys.exit("Set LIFECYCLE_TOKENS, e.g. 'tokA=admin:ops,tokB=approver:alice'. Refusing to start unauthenticated.")
    threading.Thread(target=loop, args=(svc, int(E("LIFECYCLE_INTERVAL", "300"))), daemon=True).start()
    port = int(E("PORT", "8080")); print(f"lifecycled on :{port} | executor={type(svc.ex).__name__} armed={svc.armed} rules={len(svc.rules)}", flush=True)
    serve(svc, tokens, port=port).serve_forever()
