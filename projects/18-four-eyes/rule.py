from lifecycle import Rule, Cond
RULE = Rule(id="18-four-eyes", title="Four Eyes", rtype="any",
            conds=[Cond("env","==",'prod'), Cond("idle_days",">=",120)], grace_days=14)
