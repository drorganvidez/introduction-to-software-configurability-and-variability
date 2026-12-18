"""A naive sampling that walks down the tree tossing coins and
discards the invalid. Compares its frequencies with the real ones.

Usage: python bias.py
"""
import random
import sys

from common import load

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

fm = load()
real = fm.feature_inclusion_probability()


def coin():
    return random.random() < 0.5


def non_empty(children):
    while True:
        chosen = [c for c in children if coin()]
        if chosen:
            return chosen


def naive():
    c = {"Manager", "Interface", "Persistence", "Language"}
    c.add(random.choice(["CLI", "Web"]))
    c.add(random.choice(["Memory", "JSON", "SQLite"]))
    c.add(random.choice(["ES", "EN"]))
    if coin():
        c |= {"Authentication",
              random.choice(["UserPassword", "OAuth"])}
    if coin():
        c |= {"Notifications", *non_empty(["Email", "Telegram"])}
    if coin():
        c |= {"Export", *non_empty(["CSV", "PDF"])}
    return c


def valid(c):
    return (("Web" not in c or "Authentication" in c)
            and ("Notifications" not in c or "Memory" not in c)
            and ("OAuth" not in c or "Web" in c))


random.seed(1)
sample, attempts = [], 0
while len(sample) < 10000:
    attempts += 1
    c = naive()
    if valid(c):
        sample.append(c)
print(f"discarded {attempts - 10000} of {attempts}")
print(f"{'feature':16} {'real':>6} {'naive':>8}")
for f in ("Web", "Memory", "OAuth", "Notifications", "Telegram"):
    freq = sum(f in c for c in sample) / len(sample)
    print(f"{f:16} {real[f]:6.3f} {freq:8.3f}")
