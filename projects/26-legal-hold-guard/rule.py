from lifecycle import Rule, Cond
RULE = Rule(id="26-legal-hold-guard", title="Legal Hold Guard", rtype="any",
            conds=[Cond("legal_hold","==",True), Cond("idle_days",">=",90)], grace_days=14)
