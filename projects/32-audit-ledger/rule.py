from lifecycle import Rule, Cond
RULE = Rule(id="32-audit-ledger", title="Audit Ledger", rtype="any",
            conds=[Cond("in_iac","==",False), Cond("env","==",'prod')], grace_days=14)
