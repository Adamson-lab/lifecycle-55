from lifecycle import Rule, Cond
RULE = Rule(id="08-bucket-bones", title="Bucket Bones", rtype="bucket",
            conds=[Cond("idle_days",">=",180), Cond("data_class","==",'archive')], grace_days=14)
