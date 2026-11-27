from lifecycle import Rule, Cond
RULE = Rule(id="03-orphanage", title="Orphanage", rtype="any",
            conds=[Cond("owner_active","==",False), Cond("idle_days",">=",30)], grace_days=14)
