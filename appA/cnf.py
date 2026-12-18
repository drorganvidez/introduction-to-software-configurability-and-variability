"""The task manager in CNF, counted by brute force.

Builds the 38 clauses of the table in Appendix A and goes through
the 2^20 possible assignments. It must print 288.

Usage: python cnf.py
"""
import sys
from itertools import product

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

VARIABLES = ("G I CLI Web P M J S L ES EN "
             "A U O N E T X CSV PDF").split()


def neg(v):
    return "-" + v


def clauses():
    cs = [["G"]]
    for child in ["I", "P", "L"]:           # mandatory
        cs += [[neg(child), "G"], [neg("G"), child]]
    for child in ["A", "N", "X"]:           # optional
        cs.append([neg(child), "G"])
    alternatives = {"I": ["CLI", "Web"], "P": ["M", "J", "S"],
                    "L": ["ES", "EN"], "A": ["U", "O"]}
    ors = {"N": ["E", "T"], "X": ["CSV", "PDF"]}
    for parent, children in {**alternatives, **ors}.items():
        cs.append([neg(parent)] + children)
        cs += [[neg(c), parent] for c in children]
    for children in alternatives.values():
        for i, a in enumerate(children):
            for b in children[i + 1:]:
                cs.append([neg(a), neg(b)])
    cs += [[neg("Web"), "A"], [neg("N"), neg("M")],
           [neg("O"), "Web"]]                # constraints
    return cs


def holds(literal, assignment):
    if literal.startswith("-"):
        return not assignment[literal[1:]]
    return assignment[literal]


def count(cs):
    total = 0
    for values in product([False, True], repeat=len(VARIABLES)):
        a = dict(zip(VARIABLES, values))
        if all(any(holds(l, a) for l in c) for c in cs):
            total += 1
    return total


if __name__ == "__main__":
    cs = clauses()
    print(len(cs), "clauses")
    print(count(cs), "configurations")
