from lifecycle import Rule, Cond
RULE = Rule(id="52-saas-app-sunset", title="Saas App Sunset", rtype="saas_app",
            conds=[Cond("idle_days",">=",90)], grace_days=30)
