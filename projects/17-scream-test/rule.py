from lifecycle import Rule, Cond
RULE = Rule(id="17-scream-test", title="Scream Test", rtype="any",
            conds=[Cond("idle_days",">=",60), Cond("ref_count","==",0)], grace_days=14)
