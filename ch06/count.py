"""Count the configurations of a UVL model in three ways.

Usage: python count.py [model.uvl]
"""
import sys
import time

from common import load

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

path = sys.argv[1] if len(sys.argv) > 1 else "task-manager.uvl"
fm = load(path)

print("estimate without constraints:",
      fm.estimated_number_of_configurations())
for solver in ("sat", "bdd"):
    t = time.perf_counter()
    n = fm.configurations_number(backend=solver)
    ms = (time.perf_counter() - t) * 1000
    print(f"{solver}: {n} configurations in {ms:.1f} ms")

print("configurations by number of features:")
for k, n in enumerate(fm.product_distribution()):
    if n:
        print(f"  {k:2d} features: {n}")
