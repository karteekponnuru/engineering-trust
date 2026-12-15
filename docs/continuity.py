"""Illustrative authorization model. Python 3.10+, standard library only.
Run python continuity.py for the traces or python continuity.py --test.
Proof checks, storage and service integration are outside this model.
"""
from dataclasses import dataclass, replace
import sys
import unittest

@dataclass(frozen=True)
class State:
    agent: str = "atlas"
    owner: str = "O1"
    instance: str = "A"
    key: str = "K1"
    generation: int = 1
    model: str = "M1"
    memory: str = "D1"
    tools: str = "search,book"

@dataclass(frozen=True)
class Grant:
    binding: State
    task: str = "trip-7"
    action: str = "book"
    expires: int = 100

def decide(current, caller, grant, *, verified=True, task="trip-7",
           action="book", now=10, revoked=False):
    # verified is an upstream verifier result, never a client assertion.
    if current is None or not verified or caller != current:
        return "DENY"
    if not grant or revoked or now >= grant.expires:
        return "DENY"
    if (grant.task, grant.action) != (task, action):
        return "DENY"
    if action not in current.tools.split(","):
        return "DENY"
    if (current.agent, current.owner) != (grant.binding.agent, grant.binding.owner):
        return "DENY"
    if grant.binding != current:
        return "REVIEW"
    return "ALLOW"

a = State()
g = Grant(a)
b = replace(a, instance="B", key="K2", generation=2)
clone = replace(a, instance="C", key="K3")
cases = [
    ("Original", a, a, g, {}, "ALLOW"),
    ("Model update", replace(a, model="M2"), replace(a, model="M2"), g, {}, "REVIEW"),
    ("Memory move", replace(a, memory="D2"), replace(a, memory="D2"), g, {}, "REVIEW"),
    ("Tool removed", replace(a, tools="search"), replace(a, tools="search"), g, {}, "DENY"),
    ("Migration", b, b, g, {}, "REVIEW"),
    ("Retired runtime", b, a, g, {}, "DENY"),
    ("Copy", a, clone, g, {}, "DENY"),
    ("Reapproved", b, b, Grant(b), {}, "ALLOW"),
    ("Ownership change", replace(a, owner="O2"), replace(a, owner="O2"), g, {}, "DENY"),
    ("Key rotation", replace(a, key="K4"), replace(a, key="K4"), g, {}, "REVIEW"),
    ("Expired", a, a, g, {"now":100}, "DENY"),
    ("Revoked", a, a, g, {"revoked":True}, "DENY"),
    ("Unknown state", None, a, g, {}, "DENY"),
    ("Different task", a, a, g, {"task":"trip-8"}, "DENY"),
    ("Invalid proof", a, a, g, {"verified":False}, "DENY"),
    ("Indistinguishable copy", a, a, g, {}, "ALLOW"),
]

class PolicyTests(unittest.TestCase):
    def test_contract(self):
        for name, current, caller, grant, options, expected in cases:
            with self.subTest(name=name):
                self.assertEqual(decide(current, caller, grant, **options), expected)

if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]])
    else:
        for name, current, caller, grant, options, _ in cases:
            print(name, decide(current, caller, grant, **options))
