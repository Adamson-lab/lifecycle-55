from lifecycle import Rule, Cond
RULE = Rule(id="40-nat-waste", title="Nat Waste", rtype="nat_gateway",
            conds=[Cond("req_30d","==",0)], grace_days=14)
