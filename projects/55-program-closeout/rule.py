from lifecycle import Rule, Cond
RULE = Rule(id="55-program-closeout", title="Program Closeout", rtype="program_asset",
            conds=[Cond("project_state","==",'closed'), Cond("idle_days",">=",30)], grace_days=30)
