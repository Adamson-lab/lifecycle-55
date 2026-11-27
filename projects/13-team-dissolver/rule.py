from lifecycle import Rule, Cond
RULE = Rule(id="13-team-dissolver", title="Team Dissolver", rtype="any",
            conds=[Cond("team_active","==",False)], grace_days=14)
