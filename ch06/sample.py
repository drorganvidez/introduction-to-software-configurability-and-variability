"""Compare uniform random samples with a 2-wise sample.

Usage: python sample.py
"""
import random
import statistics
import sys

from common import load, covered_pairs

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

fm = load()
products = fm.configurations()
names = sorted(fm.feature_inclusion_probability())
valid = covered_pairs(products, names)
print("valid configurations:", len(products))
print("features:", len(names))
print("pairs of literals possible in theory:",
      4 * len(names) * (len(names) - 1) // 2)
print("valid pairs (they appear in some product):", len(valid))

pair = fm.t_wise_sampling(2)
print("\n2-wise sample from flamapy:", len(pair), "configurations")
print("2-wise coverage:",
      len(covered_pairs(pair, names)) / len(valid))
print("3-wise coverage of that same sample:",
      round(fm.coverage(pair, 3), 3))

print("\nuniform random samples, 200 repetitions")
for n in (5, 13, 30, 60):
    cov = []
    for seed in range(200):
        random.seed(seed)
        s = fm.sampling(n)
        cov.append(len(covered_pairs(s, names)) / len(valid))
    print(f"  n={n:2d} mean coverage {statistics.mean(cov):.3f}"
          f"  minimum {min(cov):.3f}"
          f"  complete {sum(c == 1 for c in cov)}/200")
