"""Minimal preprocessor for Python.

Copies a source tree and removes the blocks
    # #if EXPRESSION
    ...
    # #endif
whose expression is false for the selected features.
The selected features and the names in the expressions are
checked against the UVL model of the task manager.
Usage: python preproc.py SOURCE TARGET Email Telegram ...
"""
import difflib
import logging
import re
import shutil
import sys
from pathlib import Path

from flamapy.metamodels.fm_metamodel.transformations import UVLReader

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

MATERIAL = Path(__file__).resolve().parents[2]
MODEL = MATERIAL / "models" / "task-manager.uvl"
OPEN = re.compile(r"^\s*# #if (.+)$")
CLOSE = re.compile(r"^\s*# #endif\s*$")
NAME = re.compile(r"[A-Za-z_]\w*")


def features(model=MODEL):
    """Names of the features in the UVL model."""
    logging.disable(logging.WARNING)
    fm = UVLReader(str(model)).transform()
    return {f.name for f in fm.get_features()}


def check(names, valid):
    """Fails with a clear message if a name is not in the model."""
    for n in names:
        if n not in valid:
            similar = difflib.get_close_matches(n, valid, 1)
            hint = f". Did you mean {similar[0]}?" if similar else ""
            raise ValueError(f"{n} is not a feature of the model"
                             f"{hint}")


def evaluate(expression, selected, valid=None):
    names = [n for n in NAME.findall(expression)
             if n not in ("and", "or", "not")]
    if valid is not None:
        check(names, valid)
    values = {n: n in selected for n in names}
    return eval(expression, {"__builtins__": {}}, values)


def process(text, selected, valid=None):
    stack, output = [], []
    for n, line in enumerate(text.splitlines(keepends=True), 1):
        if m := OPEN.match(line):
            try:
                stack.append(evaluate(m.group(1), selected, valid))
            except ValueError as e:
                raise ValueError(f"line {n}, {e}") from None
        elif CLOSE.match(line):
            if not stack:
                raise SyntaxError(f"#endif without #if on line {n}")
            stack.pop()
        elif all(stack):
            output.append(line)
    if stack:
        raise SyntaxError("missing #endif")
    return "".join(output)


def derive(source, target, selected, model=MODEL):
    source, target = Path(source), Path(target)
    valid = features(model)
    check(selected, valid)
    if not source.is_dir():
        raise ValueError(f"the folder {source} does not exist")
    texts = {}
    for f in source.rglob("*.py"):
        if "__pycache__" in f.parts:
            continue
        try:
            texts[f] = process(f.read_text("utf-8"), set(selected),
                               valid)
        except (SyntaxError, ValueError) as e:
            raise ValueError(f"{f}: {e}") from None
    shutil.rmtree(target, ignore_errors=True)
    for f, text in texts.items():
        new = target / f.relative_to(source)
        new.parent.mkdir(parents=True, exist_ok=True)
        new.write_text(text, "utf-8", newline="\n")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("Usage: python preproc.py SOURCE TARGET Email Telegram ...")
    try:
        derive(sys.argv[1], sys.argv[2], sys.argv[3:])
    except ValueError as e:
        sys.exit(f"error. {e}")
