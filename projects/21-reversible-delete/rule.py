from lifecycle import Rule, Cond
RULE = Rule(id="21-reversible-delete", title="Reversible Delete", rtype="any",
            conds=[Cond("idle_days",">=",90), Cond("backup_ok","==",True)], grace_days=14)
