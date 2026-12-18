"""Counts the options of a Kconfig file or of a whole tree.

Usage
    python count_kconfig.py Kconfig
    python count_kconfig.py path/to/the/kernel

It counts by patterns, without evaluating macros or files
included with source. It is enough to get an idea of the size.
"""
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ENTRY = re.compile(r"^\s*(?:menu)?config\s+(\w+)")
TYPE = re.compile(r"^\s*(?:def_)?(bool|tristate|string|int|hex)\b")
OTHERS = {
    "choice": re.compile(r"^\s*choice\s*$"),
    "depends on": re.compile(r"^\s*depends\s+on\s"),
    "select": re.compile(r"^\s*select\s"),
    "imply": re.compile(r"^\s*imply\s"),
}


def files(path):
    path = Path(path)
    if path.is_file():
        return [path]
    return [f for f in path.rglob("Kconfig*") if f.is_file()]


def count(path):
    symbols, types, others = set(), Counter(), Counter()
    entries = 0
    found = files(path)
    for f in found:
        text = f.read_text(encoding="utf-8", errors="replace")
        for line in text.splitlines():
            m = ENTRY.match(line)
            if m:
                entries += 1
                symbols.add(m.group(1))
                continue
            m = TYPE.match(line)
            if m:
                types[m.group(1)] += 1
            for name, pattern in OTHERS.items():
                if pattern.match(line):
                    others[name] += 1
    return len(found), entries, symbols, types, others


def main():
    n, entries, symbols, types, others = count(sys.argv[1])
    print(f"Kconfig files      {n}")
    print(f"config entries     {entries}")
    print(f"distinct symbols   {len(symbols)}")
    for t in ("bool", "tristate", "string", "int", "hex"):
        print(f"  {t:<16} {types[t]}")
    for name in OTHERS:
        print(f"{name:<18} {others[name]}")


if __name__ == "__main__":
    main()
