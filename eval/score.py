#!/usr/bin/env python3
"""Mark answers with rules. No model marks anything here.

A question is right when every pattern in `right` is found in the answer and `wrongIf` is not.
A question whose `right` is NOT_KNOWN is right when the answer says it does not know and gives no answer anyway.
"""
import re

NOT_KNOWN = (r"not known|not (in|part of|covered in|mentioned in|found in) (the|our|this|any|my)|"
             r"no (record|information|mention|lecture|way)|"
             r"(do|does|did)(n't| not) (know|have|hold|say|mention|cover|show|contain|include|teach|give|list)|"
             r"(can|could)(not|n't| not) (find|tell|answer|know|see)|(isn't|is not|aren't|are not) (covered|in|mentioned|known|part)|"
             r"not found|don't know|none of the|"
             r"(can't|cannot|couldn't) (find|tell|answer|know|see|say|give|confirm)")   # "can't" is not can + n't


def mark(question, answer):
    a = answer or ""
    if question["wrongIf"] and re.search(question["wrongIf"], a, re.I):
        return False
    if question["right"] == "NOT_KNOWN":
        return bool(re.search(NOT_KNOWN, a, re.I))
    return all(re.search(p, a, re.I) for p in question["right"])
