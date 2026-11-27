from lifecycle import Rule, Cond
RULE = Rule(id="54-vendor-offboarding", title="Vendor Offboarding", rtype="vendor_access",
            conds=[Cond("contract_active","==",False)], grace_days=1)
