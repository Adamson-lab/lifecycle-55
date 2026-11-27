from lifecycle import Rule, Cond
RULE = Rule(id="37-lb-ghost", title="Lb Ghost", rtype="load_balancer",
            conds=[Cond("req_30d","==",0)], grace_days=14)
