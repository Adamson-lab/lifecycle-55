from lifecycle import Rule, Cond
RULE = Rule(id="42-key-graveyard", title="Key Graveyard", rtype="access_key",
            conds=[Cond("idle_days",">=",90)], grace_days=7)
