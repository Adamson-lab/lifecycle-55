from lifecycle import Rule, Cond
RULE = Rule(id="41-dangling-takeover", title="Dangling Takeover", rtype="dns_record",
            conds=[Cond("target_exists","==",False)], grace_days=1)
