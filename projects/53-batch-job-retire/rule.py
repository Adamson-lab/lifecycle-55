from lifecycle import Rule, Cond
RULE = Rule(id="53-batch-job-retire", title="Batch Job Retire", rtype="batch_job",
            conds=[Cond("idle_days",">=",365)], grace_days=60)
