import sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(here, "..", ".."), here]
from lifecycle import run_pipeline
from lifecycle.engine import report
from rule import RULE
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "sample.json")
plans, audit = run_pipeline(json.load(open(path)), RULE)
print(report(RULE, plans, audit))
