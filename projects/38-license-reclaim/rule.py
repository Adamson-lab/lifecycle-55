from lifecycle import Rule, Cond
RULE = Rule(id="38-license-reclaim", title="License Reclaim", rtype="saas_license",
            conds=[Cond("unused_pct",">=",40)], grace_days=30)
