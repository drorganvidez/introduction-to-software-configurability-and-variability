"""Explain why a model does not allow any product.

Usage: python diagnose.py ../models/task-manager-void.uvl

Prints one minimal conflict, computed with QuickXPlain, and all the
minimal diagnoses, one per line.
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from flamapy.interfaces.python.flamapy_feature_model import (  # noqa: E402
    FLAMAFeatureModel)

path = sys.argv[1] if len(sys.argv) > 1 else (
    "../models/task-manager-void.uvl")
fm = FLAMAFeatureModel(path)
if fm.satisfiable():
    print("the model allows products, there is nothing to explain")
    sys.exit()
print("conflict")
for part in fm.explain_void_model():
    print("   ", part)
print("diagnoses")
for diagnosis in fm.minimal_corrections():
    print("   ", "  and  ".join(diagnosis))
