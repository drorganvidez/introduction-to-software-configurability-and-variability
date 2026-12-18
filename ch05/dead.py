"""List the UVL models in a directory that have dead features.

Usage: python dead.py <directory or .uvl file>

Walks the directory recursively. If it is given a file, it analyzes
only that model. The models that do not allow
any product, in which every feature is dead,
and those that flamapy cannot read are reported separately and do not
stop the walk.
"""
import logging
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

logging.disable(logging.WARNING)


def models(path):
    path = Path(path)
    if path.is_file():
        return [path]
    return sorted(path.rglob("*.uvl"))


def analyze(directory):
    with_dead, void, unreadable = [], [], []
    for path in models(directory):
        try:
            fm = FLAMAFeatureModel(str(path))
            satisfiable = fm.satisfiable(backend="auto")
            if satisfiable is None:
                # flamapy 2.9.0 returns None if no solver covers it
                unreadable.append((path, "no flamapy solver can analyze it"))
                continue
            if not satisfiable:
                void.append(path)
                continue
            dead = fm.dead_features(backend="auto")
        except Exception as error:
            unreadable.append((path, error))
            continue
        if dead:
            with_dead.append((path, dead))
    return with_dead, void, unreadable


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python dead.py <directory or .uvl file>",
              file=sys.stderr)
        sys.exit(2)
    directory = sys.argv[1]
    if not Path(directory).exists():
        print(f"{directory} does not exist", file=sys.stderr)
        sys.exit(2)
    if not models(directory):
        print(f"there is no .uvl file in {directory}", file=sys.stderr)
        sys.exit(2)
    with_dead, void, unreadable = analyze(directory)
    for path, dead in with_dead:
        print(f"{path}  {', '.join(dead)}")
    for path in void:
        print(f"{path}  does not allow any product")
    for path, error in unreadable:
        print(f"could not analyze {path}  {error}", file=sys.stderr)
    print(f"{len(with_dead)} models with dead features")
