from lifecycle import Rule, Cond
RULE = Rule(id="22-quarantine-lane", title="Quarantine Lane", rtype="any",
            conds=[Cond("public","==",True), Cond("idle_days",">=",30)], grace_days=3)
