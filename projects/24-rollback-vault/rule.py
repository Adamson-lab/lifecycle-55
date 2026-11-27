from lifecycle import Rule, Cond
RULE = Rule(id="24-rollback-vault", title="Rollback Vault", rtype="any",
            conds=[Cond("backup_ok","==",False), Cond("idle_days",">=",90)], grace_days=14)
