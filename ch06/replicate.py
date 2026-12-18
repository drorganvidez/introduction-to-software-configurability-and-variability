"""Build a model with k independent copies of the task manager and
compare the time to count with SAT and with a BDD.

Usage: python replicate.py k
"""
import sys
import time

from common import load

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

TEMPLATE = open("task-manager.uvl", encoding="utf-8").read()


def copy(i):
    body = TEMPLATE.split("features", 1)[1]
    tree, constr = body.split("constraints")
    names = ["Manager", "Interface", "CLI", "Web", "Persistence",
             "Memory", "JSON", "SQLite", "Language", "ES", "EN",
             "Authentication", "UserPassword", "OAuth",
             "Notifications", "Email", "Telegram",
             "Export", "CSV", "PDF"]
    for n in sorted(names, key=len, reverse=True):
        tree = tree.replace(n, f"{n}{i}")
        constr = constr.replace(n, f"{n}{i}")
    tree = "\n".join("        " + l for l in tree.strip("\n").split("\n"))
    return tree, constr.strip()


k = int(sys.argv[1]) if len(sys.argv) > 1 else 3
parts = [copy(i) for i in range(1, k + 1)]
uvl = "features\n    Family\n        mandatory\n"
uvl += "\n".join(t for t, _ in parts)
uvl += "\n\nconstraints\n"
uvl += "\n".join("    " + l.strip() for _, c in parts
                 for l in c.split("\n") if l.strip())
output = f"family-{k}.uvl"
open(output, "w", encoding="utf-8").write(uvl + "\n")

fm = load(output)
for solver in ("bdd", "sat"):
    if solver == "sat" and k > 2:
        print("sat: skipped, it would enumerate", 288 ** k, "products")
        continue
    t = time.perf_counter()
    n = fm.configurations_number(backend=solver)
    s = time.perf_counter() - t
    print(f"{solver}: {n} configurations in {s:.2f} s")
print("288 to the power of", k, "=", 288 ** k)
