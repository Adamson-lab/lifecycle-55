from lifecycle import Rule, Cond
RULE = Rule(id="43-stale-cert", title="Stale Cert", rtype="cert",
            conds=[Cond("cert_days_left","<=",0)], grace_days=7)
