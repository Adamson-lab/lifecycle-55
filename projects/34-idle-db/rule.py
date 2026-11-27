from lifecycle import Rule, Cond
RULE = Rule(id="34-idle-db", title="Idle Db", rtype="database",
            conds=[Cond("connections_30d","==",0)], grace_days=14)
