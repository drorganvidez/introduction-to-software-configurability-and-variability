"""Exercise E7.4. Checks the traceability between model and modules.

Usage: python traceability.py MODEL.uvl FEATURES_FOLDER
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

GROUPS = {"mandatory", "optional", "alternative", "or"}


def children(uvl, parent):
    """Features that hang from parent, at any level."""
    lines = [x for x in uvl.splitlines() if x.strip()]
    found, indent = [], None
    for line in lines:
        level = len(line) - len(line.lstrip())
        name = line.split()[0].strip('"')
        if indent is None:
            if name == parent:
                indent = level
            continue
        if level <= indent or name == "constraints":
            break
        if name not in GROUPS:
            found.append(name)
    return found


def check(model, folder, parent="Notifications"):
    expected = {n.lower() for n in children(
        Path(model).read_text("utf-8"), parent)}
    modules = {f.stem for f in Path(folder).glob("*.py")
               if f.stem != "__init__"}
    return sorted(expected - modules), sorted(modules - expected)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python traceability.py MODEL.uvl "
                 "FEATURES_FOLDER")
    model, folder = sys.argv[1:3]
    for path in (Path(model), Path(folder)):
        if not path.exists():
            sys.exit(f"error. {path} does not exist")
    without_module, without_feature = check(model, folder)
    for n in without_module:
        print(f"the module for the feature {n} is missing")
    for n in without_feature:
        print(f"the module {n} does not match any feature")
    if not without_module and not without_feature:
        print("everything matches. Each child of Notifications has its "
              "module and there are none left over")
    sys.exit(1 if without_module or without_feature else 0)
