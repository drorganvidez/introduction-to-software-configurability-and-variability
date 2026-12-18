"""Checks the figures of the test solutions with flamapy.

Usage: python check.py

Run it from the self-assessment folder. It reads the task manager's
model from ../models and the proposals from ../ch11, and writes the
variants it needs to a temporary folder. Each block of the output has
the number of the question it belongs to. Do not run it before you
take the test, because the output contains the answers.
"""
import gc
import logging
import sys
import tempfile
import warnings
from itertools import combinations
from math import comb
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
warnings.filterwarnings("ignore")
logging.disable(logging.WARNING)

from flamapy.interfaces.python.flamapy_feature_model import (  # noqa: E402
    FLAMAFeatureModel)

HERE = Path(__file__).resolve().parent
MANAGER = HERE.parent / "models" / "task-manager.uvl"
TMP = Path(tempfile.mkdtemp(prefix="self-assessment-"))


def model(name, text):
    path = TMP / name
    path.write_text(text, encoding="utf-8")
    return FLAMAFeatureModel(str(path))


def manager(name, remove=(), add=()):
    """Copy of the task manager without some constraints and with others."""
    lines = MANAGER.read_text(encoding="utf-8").rstrip().splitlines()
    lines = [x for x in lines if x.strip() not in remove]
    lines += ["    " + r for r in add]
    path = TMP / name
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def products(path):
    fm = FLAMAFeatureModel(str(path))
    return {frozenset(c.get_selected_elements())
            for c in fm.configurations()}


def classify(before, after):
    if before == after:
        return "refactoring"
    if before < after:
        return "generalization"
    if after < before:
        return "specialization"
    return "arbitrary edit"


def having(prods, *fs, without=()):
    return sum(1 for p in prods
               if all(f in p for f in fs) and not any(f in p for f in without))


def heading(text):
    print()
    print(text)


fm = FLAMAFeatureModel(str(MANAGER))
P = products(MANAGER)
print("original task manager", len(P), "products")

heading("Q7. Sensors of the watch")
header = "features\n    Watch\n"
children = ("                    HeartRate\n                    Sleep\n"
            "                    Oxygen\n")
a = model("p7a.uvl", header + "        optional\n"
          "            Sensors {abstract}\n                or\n" + children)
b = model("p7b.uvl", header + "        mandatory\n"
          "            Sensors {abstract}\n                or\n" + children)
c = model("p7c.uvl", header + "        optional\n"
          "            HeartRate\n            Sleep\n            Oxygen\n")
print("  Sensors optional with an or group ", a.configurations_number())
print("  Sensors mandatory with an or group", b.configurations_number())
print("  three optional sensors            ", c.configurations_number())

heading("Q8. Group [2..3] with four children")
m = model("p8.uvl", "include\n    Boolean.group-cardinality\n\n"
          "features\n    Insurance\n        [2..3]\n"
          "            Home\n            Car\n"
          "            Life\n            Travel\n")
print("  products", m.configurations_number())

heading("Q10. Constraints equivalent to Telegram => Web | SQLite")
ref = products(manager("p10ref.uvl", add=["Telegram => Web | SQLite"]))
print("  reference", len(ref), "products")
for r in ("!Telegram | Web | SQLite", "Telegram & !Web => SQLite",
          "(Telegram => Web) | SQLite", "Telegram => Web & SQLite"):
    other = products(manager("p10.uvl", add=[r]))
    print(f"  {r:28s} {len(other):3d} products, equivalent {other == ref}")

heading("Q11. Configurations of the task manager")
for leaves in (["Web", "UserPassword", "JSON", "ES"],
               ["CLI", "OAuth", "JSON", "EN"],
               ["Web", "SQLite", "EN"],
               ["CLI", "Memory", "ES", "Email"],
               ["CLI", "Memory", "EN", "CSV", "PDF"]):
    closed = [p for p in P if set(leaves) <= p
              and not (p - set(leaves)) - {
                  "Manager", "Interface", "Persistence", "Language",
                  "Authentication", "Notifications", "Export"}]
    print(f"  {', '.join(leaves):30s} valid {bool(closed)}")

heading("Q14. Task manager with CSV => JSON")
print("  products", len(products(manager("p14.uvl", add=["CSV => JSON"]))))

heading("Q15. Task manager with the constraint Telegram")
f15 = FLAMAFeatureModel(str(manager("p15.uvl", add=["Telegram"])))
print("  products      ", f15.configurations_number())
print("  dead          ", f15.dead_features())
print("  false optional", f15.false_optional_features())

heading("Q16. Task manager with Web, PDF, PDF => !Authentication, Notifications and Memory")
f16 = FLAMAFeatureModel(str(manager("p16.uvl", add=[
    "Web", "PDF", "PDF => !Authentication", "Notifications", "Memory"])))
print("  satisfiable", f16.satisfiable())
print("  one minimal conflict")
for part in f16.explain_void_model():
    print("   ", part)
diags = f16.minimal_corrections()
print("  diagnoses", len(diags), "of sizes",
      sorted({len(d) for d in diags}))
for d in diags:
    print("   ", "  and  ".join(d))
originals = ["Web => Authentication", "Notifications => !Memory",
             "OAuth => Web"]
added = ["Web", "PDF", "PDF => !Authentication", "Notifications",
         "Memory"]
everything = originals + added
unsatisfiable = []
for n in range(1, len(everything) + 1):
    for sub in combinations(everything, n):
        if any(set(m) <= set(sub) for m in unsatisfiable):
            continue
        path = manager("p16sub.uvl", remove=originals, add=list(sub))
        if not FLAMAFeatureModel(str(path)).satisfiable():
            unsatisfiable.append(sub)
print("  minimal conflicts among the eight constraints",
      len(unsatisfiable))
for m in unsatisfiable:
    print("   ", " ; ".join(m))

heading("Q18. Configurator with +CLI +Telegram")
print("  compatible products", having(P, "CLI", "Telegram"))

heading("Q25. Guarantees of a 2-wise sample")
print("  products with CLI and without Authentication", having(
    P, "CLI", without=["Authentication"]))
print("  products with CLI and OAuth                 ", having(P, "CLI", "OAuth"))
print("  products without Web and without Memory     ", having(P, without=["Web", "Memory"]))
print("  products with SQLite, Telegram and EN       ", having(P, "SQLite", "Telegram",
                                                               "EN"))
without_triple = [s for s in range(10)
                  if not any({"SQLite", "Telegram", "EN"}
                             <= set(x.get_selected_elements())
                             for x in fm.covering_array(2, seed=s))]
print("  seeds 0 to 9 of covering_array without that triple", without_triple)

heading("Q26. Bug with Web and PDF")
bad = having(P, "Web", "PDF")
print("  products that fail", bad)
for n in (5, 13):
    print(f"  n={n:2d} probability", round(1 - comb(288 - bad, n)
                                         / comb(288, n), 3))

heading("Q27. Prediction of the performance-influence model")
beta = {"base": -2.7, "JSON": 76.6, "EN": 4.8, "Email": 6.3, "CSV": 2.4}
print("  CLI, JSON, EN, Email and CSV", round(sum(beta.values()), 1), "ms")

heading("Q28. Three edits of task manager 1.4.0")
for name, remove, add in (
        ("add PDF => Web", (), ["PDF => Web"]),
        ("remove OAuth => Web", ["OAuth => Web"], []),
        ("Web => Authentication by Web => UserPassword | OAuth",
         ["Web => Authentication"], ["Web => UserPassword | OAuth"])):
    after = products(manager("p28.uvl", remove, add))
    print(f"  {name}\n    {len(after)} products, loses "
          f"{len(P - after)}, gains {len(after - P)}, "
          f"{classify(P, after)}")

heading("Q29. covering_array of the task manager with several seeds")
for s in range(5):
    ca = fm.covering_array(2, seed=s)
    print(f"  seed {s}", len(ca), "products, coverage",
          fm.coverage(ca, 2))

heading("Q30. The 2-wise sample of version 1 against the PostgreSQL proposal")
v2 = FLAMAFeatureModel(str(HERE.parent / "ch11" / "task-manager-v2-postgresql.uvl"))
old = fm.t_wise_sampling(2)
new = v2.t_wise_sampling(2)
print("  products of version 2", v2.configurations_number())
print("  2-wise sample of version 1", len(old), "products")
print("  pair coverage of that sample in version 2",
      round(v2.coverage(old, 2), 3))
print("  new 2-wise sample", len(new), "products, coverage",
      v2.coverage(new, 2))


def pairs(confs, names):
    seen = set()
    for x in confs:
        sel = set(x.get_selected_elements())
        lits = sorted((f, f in sel) for f in names)
        seen.update(combinations(lits, 2))
    return seen


names = sorted(v2.feature_inclusion_probability())
valid = pairs(v2.configurations(), names)
missing = valid - pairs(old, names)
print("  valid pairs of version 2", len(valid))
print("  pairs the old sample does not cover", len(missing))
print("  all of them have PostgreSQL selected",
      all(("PostgreSQL", True) in p for p in missing))

heading("Level criterion. Passing a level of six multiple-choice questions "
        "with four options by answering at random")
for minimum in (4, 5):
    p = sum(comb(6, k) * 0.25 ** k * 0.75 ** (6 - k)
            for k in range(minimum, 7))
    print(f"  at least {minimum} out of 6", round(p, 4))

# The dd library writes a harmless warning if its diagrams are freed
# while Python is closing. They are freed here, before the end.
del a, b, c, m, f15, f16, fm, v2
gc.collect()
