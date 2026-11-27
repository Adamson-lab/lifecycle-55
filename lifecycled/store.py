"""SQLite persistence + hash-chained audit log (survives restarts, verifiable at any time)."""
import sqlite3, json, hashlib, time, threading
SCHEMA = """
CREATE TABLE IF NOT EXISTS resources(id TEXT PRIMARY KEY, body TEXT, source TEXT, seen REAL);
CREATE TABLE IF NOT EXISTS findings(id INTEGER PRIMARY KEY AUTOINCREMENT, rule TEXT, resource TEXT, state TEXT,
  step INTEGER, step_started REAL, plan TEXT, created REAL, UNIQUE(rule,resource));
CREATE TABLE IF NOT EXISTS approvals(finding INTEGER, approver TEXT, decision TEXT, ts REAL, PRIMARY KEY(finding,approver));
CREATE TABLE IF NOT EXISTS audit(seq INTEGER PRIMARY KEY AUTOINCREMENT, body TEXT, hash TEXT);
CREATE INDEX IF NOT EXISTS ix_f_state ON findings(state);
"""
H = lambda s: hashlib.sha256(s.encode()).hexdigest()

class Store:
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path, check_same_thread=False, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.lock = threading.RLock()
        with self.lock:
            self.db.execute("PRAGMA journal_mode=WAL"); self.db.executescript(SCHEMA)
    def q(self, sql, *a):
        with self.lock: return self.db.execute(sql, a).fetchall()
    def x(self, sql, *a):
        with self.lock: return self.db.execute(sql, a).lastrowid
    def audit(self, actor, action, ref, detail=None, ts=None):
        with self.lock:
            r = self.db.execute("SELECT hash FROM audit ORDER BY seq DESC LIMIT 1").fetchone()
            body = json.dumps(dict(ts=ts or time.time(), actor=actor, action=action, ref=str(ref),
                                   detail=detail or {}, prev=r[0] if r else "0" * 64), sort_keys=True)
            self.db.execute("INSERT INTO audit(body,hash) VALUES(?,?)", (body, H(body)))
    def verify(self):
        prev = "0" * 64; n = 0
        for r in self.q("SELECT body,hash FROM audit ORDER BY seq"):
            if H(r["body"]) != r["hash"] or json.loads(r["body"])["prev"] != prev: return False, n
            prev = r["hash"]; n += 1
        return True, n
