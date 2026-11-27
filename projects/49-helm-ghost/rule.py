from lifecycle import Rule, Cond
RULE = Rule(id="49-helm-ghost", title="Helm Ghost", rtype="helm_release",
            conds=[Cond("in_iac","==",False), Cond("idle_days",">=",30)], grace_days=14)
