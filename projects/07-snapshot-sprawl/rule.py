from lifecycle import Rule, Cond
RULE = Rule(id="07-snapshot-sprawl", title="Snapshot Sprawl", rtype="snapshot",
            conds=[Cond("source_exists","==",False), Cond("age_days",">=",90)], grace_days=14)
