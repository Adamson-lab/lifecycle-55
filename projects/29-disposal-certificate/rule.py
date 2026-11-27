from lifecycle import Rule, Cond
RULE = Rule(id="29-disposal-certificate", title="Disposal Certificate", rtype="any",
            conds=[Cond("retention_expired","==",True), Cond("disposal_cert","==",False)], grace_days=14)
