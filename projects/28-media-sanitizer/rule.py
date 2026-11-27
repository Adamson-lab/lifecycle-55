from lifecycle import Rule, Cond
RULE = Rule(id="28-media-sanitizer", title="Media Sanitizer", rtype="disk",
            conds=[Cond("retired","==",True), Cond("sanitized","==",False)], grace_days=14)
