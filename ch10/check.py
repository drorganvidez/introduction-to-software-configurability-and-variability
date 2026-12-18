"""Test the task manager with three strategies.

Usage:
  python check.py all              test the 288 products
  python check.py 2wise            test a 2-wise sample
  python check.py random N         N random products, uniform
"""
import random
import sys
import time

from common import load, check, selected

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

fm = load()
mode = sys.argv[1] if len(sys.argv) > 1 else "2wise"
if mode == "all":
    sample = fm.configurations()
elif mode == "2wise":
    sample = fm.t_wise_sampling(2)
else:
    random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 0)
    sample = fm.sampling(int(sys.argv[2]))

t = time.perf_counter()
failures, healthy = [], []
for conf in sample:
    error = check(conf)
    if error:
        failures.append((sorted(selected(conf)), error))
    else:
        healthy.append(selected(conf))
s = time.perf_counter() - t
print(f"{len(sample)} products tested in {s:.1f} s,"
      f" {len(failures)} fail")
for conf, error in failures[:3] if mode == "all" else failures:
    print(" ", error)
    print("   ", " ".join(conf))
if failures:
    common = set.intersection(*(set(c) for c, _ in failures))
    suspects = sorted(common - set(fm.core_features()))
    print("common to all the failures, not counting the core:")
    print("   ", " ".join(suspects))
    print("healthy products that contain each one:")
    print("   ", "  ".join(f"{f} {sum(f in c for c in healthy)}"
                           for f in suspects))
