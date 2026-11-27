from lifecycle import Rule, Cond
RULE = Rule(id="20-dependency-unwinder", title="Dependency Unwinder", rtype="any",
            conds=[Cond("ref_count",">=",1), Cond("idle_days",">=",90)], grace_days=21)
