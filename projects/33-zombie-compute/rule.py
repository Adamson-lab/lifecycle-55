from lifecycle import Rule, Cond
RULE = Rule(id="33-zombie-compute", title="Zombie Compute", rtype="vm",
            conds=[Cond("cpu_p95","<=",3), Cond("idle_days",">=",14)], grace_days=14)
