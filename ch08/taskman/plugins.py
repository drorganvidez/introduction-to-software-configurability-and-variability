"""Discovers exporters and enables or disables them at run time.

An exporter is a module with a function export(tasks, path).
They come from two places. Those in the package taskman.exporters
and those installed by any package that declares an entry point
in the group taskman.exporters. The list of enabled ones is kept in
a JSON file, so it can be changed without touching the code.
"""
import json
import pkgutil
from functools import partial
from importlib import import_module
from importlib.metadata import entry_points
from pathlib import Path

from . import exporters

GROUP = "taskman.exporters"


def available():
    """How to load each exporter without importing it yet."""
    loaders = {}
    for m in pkgutil.iter_modules(exporters.__path__):
        path = f"{exporters.__name__}.{m.name}"
        loaders[m.name] = partial(import_module, path)
    for ep in entry_points(group=GROUP):
        loaders.setdefault(ep.name, ep.load)
    return loaders


class Plugins:
    def __init__(self, state="plugins.json"):
        self.state = Path(state)
        self.enabled = {}
        self.missing = []  # enabled in the file but not installed
        if self.state.exists():
            for name in json.loads(self.state.read_text("utf-8")):
                try:
                    self.enable(name, save=False)
                except (LookupError, ImportError):
                    self.missing.append(name)

    def enable(self, name, save=True):
        loaders = available()
        if name not in loaders:
            raise LookupError(f"there is no exporter {name}")
        self.enabled[name] = loaders[name]()
        if save:
            self._save()

    def disable(self, name):
        self.enabled.pop(name, None)
        self._save()

    def export(self, name, tasks, path):
        if name not in self.enabled:
            raise LookupError(f"the {name} exporter is not enabled")
        self.enabled[name].export(tasks, path)

    def _save(self):
        names = sorted(self.enabled)
        self.state.write_text(json.dumps(names), "utf-8")
