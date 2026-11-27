from lifecycle import Rule, Cond
RULE = Rule(id="19-blast-radius", title="Blast Radius", rtype="any",
            conds=[Cond("ref_count",">=",10), Cond("idle_days",">=",90)], grace_days=30)
