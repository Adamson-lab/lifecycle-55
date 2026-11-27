import sys, os, json, glob, importlib.util, unittest
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, root)
from lifecycle import run_pipeline, AuditLog

def load(d):
    spec = importlib.util.spec_from_file_location("rule_" + os.path.basename(d).replace("-", "_"), os.path.join(d, "rule.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.RULE

class AllProjects(unittest.TestCase):
    def test_every_project(self):
        dirs = sorted(glob.glob(os.path.join(root, "projects", "*")))
        self.assertEqual(len(dirs), 55)
        for d in dirs:
            rule = load(d)
            with open(os.path.join(d, "sample.json")) as fh: res = json.load(fh)
            plans, audit = run_pipeline(res, rule)
            by = {p["resource"]: p for p in plans}
            name = os.path.basename(d)
            self.assertEqual(len(plans), 2, name)                                  # candidate + held, never healthy
            expect = "BLOCKED" if "legal-hold-guard" in name else "PLANNED"   # its candidate is itself on hold
            self.assertTrue(any(k.endswith("-candidate") and v["status"] == expect for k, v in by.items()), name)
            self.assertTrue(any(k.endswith("-on-legal-hold") and v["status"] == "BLOCKED" for k, v in by.items()), name)
            self.assertTrue(audit.verify(), name)

    def test_audit_tamper_detected(self):
        a = AuditLog(); a.append("x", "A", "r1"); a.append("x", "B", "r2")
        self.assertTrue(a.verify()); a.entries[0]["action"] = "EDITED"; self.assertFalse(a.verify())

if __name__ == "__main__": unittest.main()
