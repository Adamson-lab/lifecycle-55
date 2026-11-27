import csv, json, urllib.request
def _coerce(v):
    if v in ("true", "True"): return True
    if v in ("false", "False"): return False
    for t in (int, float):
        try: return t(v)
        except (ValueError, TypeError): pass
    return v
def load(src):
    """file:/path.json | file:/path.csv | http(s)://url (JSON list or {"resources":[...]}). Every record needs an id."""
    if src.startswith("file:"):
        p = src[5:]
        if p.endswith(".csv"):
            with open(p, newline="") as f: recs = [{k: _coerce(v) for k, v in r.items()} for r in csv.DictReader(f)]
        else:
            with open(p) as f: recs = json.load(f)
    elif src.startswith(("http://", "https://")):
        with urllib.request.urlopen(src, timeout=60) as r: recs = json.load(r)
    else: raise ValueError("unsupported source " + src)
    recs = recs["resources"] if isinstance(recs, dict) else recs
    bad = [r for r in recs if not r.get("id")]
    if bad: raise ValueError(f"{len(bad)} records missing id")
    return recs
