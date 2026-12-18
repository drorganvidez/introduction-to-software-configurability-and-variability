"""Basic analysis of a UVL model with flamapy 2.9.

Usage: python analyze.py ../models/task-manager.uvl
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

path = sys.argv[1] if len(sys.argv) > 1 else (
    "../models/task-manager.uvl")
fm = FLAMAFeatureModel(path)
print("satisfiable".ljust(17), fm.satisfiable())
print("configurations".ljust(17), fm.configurations_number())
print("core".ljust(17), fm.core_features())
print("dead".ljust(17), fm.dead_features())
print("false optional".ljust(17),
      fm.false_optional_features())
