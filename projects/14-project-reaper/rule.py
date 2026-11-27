from lifecycle import Rule, Cond
RULE = Rule(id="14-project-reaper", title="Project Reaper", rtype="any",
            conds=[Cond("project_state","==",'closed')], grace_days=14)
