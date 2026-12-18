"""Composes a product with the selected features.

Copies the core and only the feature modules requested.
Each requested feature must exist in the UVL model of the
task manager and have its module in taskman/features.
Usage: python compose.py TARGET Email Telegram ...
"""
import difflib
import logging
import shutil
import sys
from pathlib import Path

from flamapy.metamodels.fm_metamodel.transformations import UVLReader

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

SOURCE = Path(__file__).parent / "taskman"
MATERIAL = Path(__file__).resolve().parents[2]
MODEL = MATERIAL / "models" / "task-manager.uvl"


def features(model=MODEL):
    """Names of the features in the UVL model."""
    logging.disable(logging.WARNING)
    fm = UVLReader(str(model)).transform()
    return {f.name for f in fm.get_features()}


def check(selected, model=MODEL):
    """Fails with a clear message if a name cannot be used."""
    valid = features(model)
    modules = {f.stem for f in (SOURCE / "features").glob("*.py")
               if f.stem != "__init__"}
    for n in selected:
        if n not in valid:
            similar = difflib.get_close_matches(n, valid, 1)
            hint = f". Did you mean {similar[0]}?" if similar else ""
            raise ValueError(f"{n} is not a feature of the model"
                             f"{hint}")
        if n.lower() not in modules:
            raise ValueError(f"{n} has no module in "
                             "taskman/features")


def compose(target, selected, model=MODEL):
    check(selected, model)
    target = Path(target) / "taskman"
    shutil.rmtree(target, ignore_errors=True)
    ignore = shutil.ignore_patterns("__pycache__")
    shutil.copytree(SOURCE, target, ignore=ignore)
    modules = {n.lower() for n in selected}
    for f in (target / "features").glob("*.py"):
        if f.stem != "__init__" and f.stem not in modules:
            f.unlink()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python compose.py TARGET Email Telegram ...")
    try:
        compose(sys.argv[1], sys.argv[2:])
    except ValueError as e:
        sys.exit(f"error. {e}")
