from lifecycle import Rule, Cond
RULE = Rule(id="15-sandbox-janitor", title="Sandbox Janitor", rtype="any",
            conds=[Cond("env","==",'sandbox'), Cond("age_days",">=",14)], grace_days=3)
