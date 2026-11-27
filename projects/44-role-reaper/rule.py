from lifecycle import Rule, Cond
RULE = Rule(id="44-role-reaper", title="Role Reaper", rtype="iam_role",
            conds=[Cond("idle_days",">=",90)], grace_days=7)
