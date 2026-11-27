from lifecycle import Rule, Cond
RULE = Rule(id="12-offboard-sweep", title="Offboard Sweep", rtype="any",
            conds=[Cond("owner_active","==",False), Cond("age_days",">=",7)], grace_days=7)
