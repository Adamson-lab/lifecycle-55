from lifecycle import Rule, Cond
RULE = Rule(id="06-dns-archaeologist", title="Dns Archaeologist", rtype="dns_record",
            conds=[Cond("ref_count","==",0), Cond("idle_days",">=",45)], grace_days=14)
