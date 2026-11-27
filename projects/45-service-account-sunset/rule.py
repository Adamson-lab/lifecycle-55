from lifecycle import Rule, Cond
RULE = Rule(id="45-service-account-sunset", title="Service Account Sunset", rtype="service_account",
            conds=[Cond("owner_active","==",False), Cond("idle_days",">=",60)], grace_days=7)
