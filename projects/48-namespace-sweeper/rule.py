from lifecycle import Rule, Cond
RULE = Rule(id="48-namespace-sweeper", title="Namespace Sweeper", rtype="namespace",
            conds=[Cond("idle_days",">=",45), Cond("env","==",'staging')], grace_days=14)
