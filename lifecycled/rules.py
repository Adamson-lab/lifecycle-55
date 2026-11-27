import os, glob, sys, importlib.util
def load_rules(projects_dir, only=None):
    root = os.path.dirname(os.path.abspath(projects_dir)); sys.path.insert(0, root)
    out = {}
    for d in sorted(glob.glob(os.path.join(projects_dir, "*"))):
        spec = importlib.util.spec_from_file_location("r_" + os.path.basename(d).replace("-", "_"), os.path.join(d, "rule.py"))
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        if not only or m.RULE.id in only: out[m.RULE.id] = m.RULE
    return out
