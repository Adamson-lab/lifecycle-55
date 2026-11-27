from lifecycle import Rule, Cond
RULE = Rule(id="39-commitment-orphan", title="Commitment Orphan", rtype="commitment",
            conds=[Cond("utilization","<=",30)], grace_days=30)
