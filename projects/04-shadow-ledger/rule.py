from lifecycle import Rule, Cond
RULE = Rule(id="04-shadow-ledger", title="Shadow Ledger", rtype="any",
            conds=[Cond("has_owner_tag","==",False), Cond("cost_month",">=",500)], grace_days=14)
