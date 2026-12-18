import importlib
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent.parent


@pytest.fixture
def load(monkeypatch):
    """Imports the taskman package found in a given folder."""
    def _load(folder):
        for name in list(sys.modules):
            if name == "taskman" or name.startswith("taskman."):
                del sys.modules[name]
        monkeypatch.syspath_prepend(str(folder))
        return importlib.import_module("taskman.cli")
    yield _load
    for name in list(sys.modules):
        if name == "taskman" or name.startswith("taskman."):
            del sys.modules[name]
