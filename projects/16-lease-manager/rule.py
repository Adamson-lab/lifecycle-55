from lifecycle import Rule, Cond
RULE = Rule(id="16-lease-manager", title="Lease Manager", rtype="any",
            conds=[Cond("ttl_expired","==",True), Cond("lease_renewed","==",False)], grace_days=14)
