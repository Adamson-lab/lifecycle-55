from lifecycle import Rule, Cond
RULE = Rule(id="51-ci-runner-retire", title="Ci Runner Retire", rtype="ci_runner",
            conds=[Cond("idle_days",">=",30)], grace_days=14)
