"""Measures how much code each variant touches in the base task manager.

For each variant it counts the core files that change, the
lines added and removed in them, and the lines in the
new files. Blank lines do not count.
Usage: python measure.py
"""
import difflib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

HERE = Path(__file__).parent
BASE = HERE.parent / "taskman" / "taskman"
VARIANTS = ["a_annotative", "b_compositional", "c_injection"]


def lines(f):
    return [x for x in f.read_text("utf-8").splitlines() if x.strip()]


def measure(variant):
    root = HERE / variant / "taskman"
    touched, plus, minus, new, annot = [], 0, 0, 0, 0
    for f in sorted(root.rglob("*.py")):
        rel = f.relative_to(root)
        if "__pycache__" in rel.parts:
            continue
        current = lines(f)
        annot += sum("# #if" in x or "# #endif" in x for x in current)
        base = BASE / rel
        if not base.exists():
            new += len(current)
            continue
        diff = list(difflib.ndiff(lines(base), current))
        a = sum(d.startswith("+ ") for d in diff)
        r = sum(d.startswith("- ") for d in diff)
        if a or r:
            touched.append(str(rel))
            plus, minus = plus + a, minus + r
    return touched, plus, minus, new, annot


if __name__ == "__main__":
    print(f"{'variant':16} {'core':>6} {'+':>4} {'-':>4} "
          f"{'new':>6} {'annot':>5}")
    results = {v: measure(v) for v in VARIANTS}
    for v, (touched, plus, minus, new, annot) in results.items():
        print(f"{v:16} {len(touched):>6} {plus:>4} {minus:>4} "
              f"{new:>6} {annot:>5}")
    print("core files that change")
    for v, (touched, *_) in results.items():
        print(f"  {v:16} {', '.join(touched)}")
