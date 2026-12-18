"""Exercise E8.3. Flags queried versus flags declared.

Flags with a literal name are found in the code with a
regular expression. The export flags are formed with the name
of the plugin, so they are added from the exporters that
ship with the task manager and from the plugins that come with the
companion material, whether they are installed or not.
"""
import json
import re
import sys
import tomllib
from pathlib import Path

CH08 = Path(__file__).parents[2] / "ch08"
sys.path.insert(0, str(CH08))
from taskman.plugins import available  # noqa: E402

LITERAL = re.compile(r"""\.enabled\(\s*["'](\w+)["']""")


def queried():
    names = set()
    for f in (CH08 / "taskman").rglob("*.py"):
        names |= set(LITERAL.findall(f.read_text("utf-8")))
    names |= {f"export_{p}" for p in available()}
    names |= {f"export_{p}" for p in material_plugins()}
    return names


def material_plugins():
    """Exporters declared by the pyproject.toml files in ch08."""
    names = set()
    for f in CH08.glob("*/pyproject.toml"):
        project = tomllib.loads(f.read_text("utf-8")).get("project", {})
        group = project.get("entry-points", {}).get("taskman.exporters", {})
        names |= set(group)
    return names


def declared():
    text = (CH08 / "flags.json").read_text("utf-8")
    return set(json.loads(text))


def test_no_undeclared_flags():
    # Export flags may be missing, because default=True.
    missing = {n for n in queried() - declared()
               if not n.startswith("export_")}
    assert missing == set()


def test_no_orphan_flags():
    orphans = declared() - queried()
    assert orphans == set(), (
        f"declared flags that nobody queries: {sorted(orphans)}")
