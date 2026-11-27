from lifecycle import Rule, Cond
RULE = Rule(id="02-ghost-census", title="Ghost Census", rtype="any",
            conds=[Cond("in_iac","==",False), Cond("age_days",">=",30)], grace_days=14)
