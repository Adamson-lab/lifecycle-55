from lifecycle import Rule, Cond
RULE = Rule(id="46-open-port-orphan", title="Open Port Orphan", rtype="security_group",
            conds=[Cond("public","==",True), Cond("ref_count","==",0)], grace_days=3)
