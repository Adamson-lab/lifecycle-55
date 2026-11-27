from lifecycle import Rule, Cond
RULE = Rule(id="50-image-prune", title="Image Prune", rtype="image",
            conds=[Cond("age_days",">=",180), Cond("ref_count","==",0)], grace_days=14)
