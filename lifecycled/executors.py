import json, urllib.request
class DryRun:
    real = False
    def execute(self, step, resource, finding): return {"dry_run": True}
class Webhook:
    """POSTs each action to your automation endpoint (ServiceNow flow, Lambda URL, Jenkins, Ansible AWX...).
    The receiver performs the real work; non-2xx marks the finding FAILED and stops the workflow."""
    real = True
    def __init__(self, url, token=""): self.url, self.token = url, token
    def execute(self, step, resource, finding):
        req = urllib.request.Request(self.url, json.dumps(dict(step=step, resource=resource, finding=finding)).encode(),
              {"Content-Type": "application/json", **({"Authorization": "Bearer " + self.token} if self.token else {})})
        with urllib.request.urlopen(req, timeout=30) as r:
            if not 200 <= r.status < 300: raise RuntimeError(f"executor HTTP {r.status}")
            return {"http": r.status}
