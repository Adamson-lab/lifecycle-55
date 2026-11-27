from lifecycle import Rule, Cond
RULE = Rule(id="23-change-ticket-bot", title="Change Ticket Bot", rtype="any",
            conds=[Cond("age_days",">=",365), Cond("idle_days",">=",180)], grace_days=14)
