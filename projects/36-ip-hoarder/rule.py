from lifecycle import Rule, Cond
RULE = Rule(id="36-ip-hoarder", title="Ip Hoarder", rtype="ip",
            conds=[Cond("attached","==",False)], grace_days=7)
