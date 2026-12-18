"""Measure the time of a typical use of the task manager on a sample
of products and fit a linear performance-influence model.

Usage: python performance.py [n]
It measures 2n products (80 by default). It learns from the first
half and validates with the second.

Each product runs once to warm up and is then measured REPETITIONS
times, in rounds, and the median is used. The two halves are
measured in the same rounds, so that a burst of load on the
computer affects learning and validation equally. The products
that fail because of the bug in the chapter are skipped. The
coefficients are fitted by least squares and the interval of each
one comes from repeating the fit on 1000 resamples of the products.
"""
import random
import statistics
import sys
import tempfile
import time
from datetime import date

import numpy as np

from common import load
from taskman import Product

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

OPTIONS = ["Web", "JSON", "SQLite", "Email", "Telegram",
           "CSV", "PDF", "OAuth", "EN"]
TASKS = 100
REPETITIONS = 5


def run_once(sel):
    """Milliseconds the product takes to create TASKS tasks
    and export them."""
    with tempfile.TemporaryDirectory() as folder:
        p = Product(sel, folder)
        try:
            p.log_in("ana", "secret")
            t = time.perf_counter()
            for i in range(TASKS):
                p.new_task(f"task {i}", date(2026, 12, 15))
            p.export()
            return (time.perf_counter() - t) * 1000
        finally:
            p.close()


def measure_sample(sample):
    """Design matrix, medians and position in the sample of each
    product that could be measured."""
    valid, positions = [], []
    for k, sel in enumerate(sample):  # warm-up, discards the failing ones
        try:
            run_once(sel)
        except ValueError:
            continue
        valid.append(sel)
        positions.append(k)
    times = [[] for _ in valid]
    for _ in range(REPETITIONS):  # rounds, to spread the noise
        for t, sel in zip(times, valid):
            t.append(run_once(sel))
    X = np.array([[1] + [int(o in sel) for o in OPTIONS]
                  for sel in valid])
    y = np.array([statistics.median(t) for t in times])
    return X, y, np.array(positions)


def fit(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]


fm = load()
n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
random.seed(7)
sample = [{f for f, v in c.items() if v} for c in fm.sampling(2 * n)]
X_all, y_all, pos = measure_sample(sample)
learn = pos < n
X, y = X_all[learn], y_all[learn]
Xp, yp = X_all[~learn], y_all[~learn]
print(f"learning {len(y)} products, validation {len(yp)}")

beta = fit(X, y)
rng = np.random.default_rng(0)
resamples = []
for _ in range(1000):
    i = rng.integers(0, len(y), len(y))
    resamples.append(fit(X[i], y[i]))
low, high = np.percentile(resamples, [2.5, 97.5], axis=0)
print(f"{'term':10} {'ms':>7}   95% interval")
for name, b, lo, hi in zip(["base"] + OPTIONS, beta, low, high):
    print(f"{name:10} {b:7.1f}   {lo:7.1f} to {hi:7.1f}")

pred = Xp @ beta
err = np.abs(pred - yp) / np.maximum(yp, 1)
print(f"median relative error in validation {np.median(err):.0%}")
