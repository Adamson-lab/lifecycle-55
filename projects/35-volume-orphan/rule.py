from lifecycle import Rule, Cond
RULE = Rule(id="35-volume-orphan", title="Volume Orphan", rtype="volume",
            conds=[Cond("attached","==",False), Cond("age_days",">=",14)], grace_days=7)
