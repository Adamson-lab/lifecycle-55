from lifecycle import Rule, Cond
RULE = Rule(id="27-crypto-shred", title="Crypto Shred", rtype="any",
            conds=[Cond("data_class","==",'restricted'), Cond("retention_expired","==",True)], grace_days=14)
