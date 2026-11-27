from lifecycle import Rule, Cond
RULE = Rule(id="31-sox-evidence-pack", title="Sox Evidence Pack", rtype="any",
            conds=[Cond("data_class","==",'financial'), Cond("idle_days",">=",90)], grace_days=14)
