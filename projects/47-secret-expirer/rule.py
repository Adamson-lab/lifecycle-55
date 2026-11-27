from lifecycle import Rule, Cond
RULE = Rule(id="47-secret-expirer", title="Secret Expirer", rtype="secret",
            conds=[Cond("rotated_days",">=",365)], grace_days=14)
