from lifecycle import Rule, Cond
RULE = Rule(id="01-necropolis", title="Necropolis", rtype="any",
            conds=[Cond("idle_days",">=",60), Cond("owner_active","==",False)], grace_days=14)
