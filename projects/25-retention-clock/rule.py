from lifecycle import Rule, Cond
RULE = Rule(id="25-retention-clock", title="Retention Clock", rtype="any",
            conds=[Cond("retention_expired","==",True)], grace_days=14)
