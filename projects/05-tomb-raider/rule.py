from lifecycle import Rule, Cond
RULE = Rule(id="05-tomb-raider", title="Tomb Raider", rtype="any",
            conds=[Cond("region_monitored","==",False), Cond("idle_days",">=",30)], grace_days=14)
