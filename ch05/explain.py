"""Explain why the features of the modified task manager die.

Usage: python explain.py ../models/task-manager-dead.uvl
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

path = sys.argv[1] if len(sys.argv) > 1 else (
    "../models/task-manager-dead.uvl")
fm = FLAMAFeatureModel(path)
print("configurations", fm.configurations_number())
for name in fm.dead_features():
    print(name)
    for cause in fm.explain_dead_feature(name):
        print("   ", cause)
