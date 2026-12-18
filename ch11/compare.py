"""Classifies the edit between two versions of a UVL model.

Usage
    python compare.py before.uvl after.uvl

It follows the classification by Thüm, Batory and Kästner
(ICSE 2009), which compares the product sets of the two models.
It enumerates every configuration, so it only works for small
models like the task manager's.
"""
import logging
import sys

from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
logging.disable(logging.WARNING)


def selected(c):
    if isinstance(c, dict):  # sample from fm.sampling
        return frozenset(f for f, v in c.items() if v)
    return frozenset(c.get_selected_elements())


def products(path):
    fm = FLAMAFeatureModel(path)
    return {selected(c) for c in fm.configurations()}


def classify(before, after):
    if before == after:
        return "refactoring"
    if before < after:
        return "generalization"
    if after < before:
        return "specialization"
    return "arbitrary"


def main():
    before, after = products(sys.argv[1]), products(sys.argv[2])
    print(f"products before    {len(before)}")
    print(f"products after     {len(after)}")
    print(f"kept               {len(before & after)}")
    print(f"lost               {len(before - after)}")
    print(f"new                {len(after - before)}")
    print(f"edit               {classify(before, after)}")
    lost = sorted(before - after, key=sorted)[:3]
    for p in lost:
        print("  lost:", ", ".join(sorted(p)))


if __name__ == "__main__":
    main()
