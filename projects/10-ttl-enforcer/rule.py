from lifecycle import Rule, Cond
RULE = Rule(id="10-ttl-enforcer", title="Ttl Enforcer", rtype="any",
            conds=[Cond("ttl_expired","==",True), Cond("env","==",'dev')], grace_days=14)
