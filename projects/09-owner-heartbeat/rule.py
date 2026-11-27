from lifecycle import Rule, Cond
RULE = Rule(id="09-owner-heartbeat", title="Owner Heartbeat", rtype="any",
            conds=[Cond("attestation_days",">=",90)], grace_days=14)
