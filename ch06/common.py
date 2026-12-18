"""Utilities shared by the scripts of Chapter 6."""
import logging
import sys
import warnings

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

warnings.filterwarnings("ignore")
logging.disable(logging.WARNING)

from flamapy.interfaces.python.flamapy_feature_model import (  # noqa: E402
    FLAMAFeatureModel)


def load(path="task-manager.uvl"):
    return FLAMAFeatureModel(path)


def selected(conf):
    """Set of features chosen in a configuration."""
    if isinstance(conf, dict):
        return {f for f, v in conf.items() if v}
    return set(conf.get_selected_elements())


def literals(conf, names):
    """A configuration as a set of (feature, value) pairs."""
    sel = selected(conf)
    return {(f, f in sel) for f in names}


def covered_pairs(confs, names):
    """All the pairs of literals that appear in some configuration."""
    covered = set()
    for c in confs:
        lits = sorted(literals(c, names))
        for i in range(len(lits)):
            for j in range(i + 1, len(lits)):
                covered.add((lits[i], lits[j]))
    return covered
