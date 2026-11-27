from lifecycle import Rule, Cond
RULE = Rule(id="30-privacy-eraser", title="Privacy Eraser", rtype="any",
            conds=[Cond("data_class","==",'personal'), Cond("retention_expired","==",True)], grace_days=14)
