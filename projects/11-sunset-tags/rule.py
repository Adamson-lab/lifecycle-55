from lifecycle import Rule, Cond
RULE = Rule(id="11-sunset-tags", title="Sunset Tags", rtype="any",
            conds=[Cond("has_owner_tag","==",False), Cond("age_days",">=",14)], grace_days=7)
