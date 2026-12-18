"""How often does a random sample of size n contain at least one
failing product? The experiment is repeated with 500 seeds.

Usage: python detection.py
"""
import random
import sys
from math import comb

from common import load, check

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

fm = load()
products = fm.configurations()
fails = {frozenset(c.get_selected_elements()): check(c) is not None
         for c in products}
bad = sum(fails.values())
print(f"{bad} of {len(products)} products fail")

for n in (3, 5, 13, 20):
    hits = 0
    for seed in range(500):
        random.seed(seed)
        s = fm.sampling(n)
        if any(fails[frozenset(f for f, v in c.items() if v)]
               for c in s):
            hits += 1
    theory = 1 - comb(len(products) - bad, n) / comb(len(products), n)
    print(f"n={n:2d} detected in {hits}/500 repetitions,"
          f" theory {theory:.3f}")

for seed in range(5):
    s = fm.covering_array(2, seed=seed)
    failing = sum(check(c) is not None for c in s)
    print(f"covering array seed {seed}: {len(s)} products,"
          f" {failing} fail")
