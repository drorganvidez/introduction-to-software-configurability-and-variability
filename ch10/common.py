"""Loads the model and runs a smoke test on a task manager product."""
import logging
import sys
import tempfile
import warnings
from datetime import date

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
warnings.filterwarnings("ignore")
logging.disable(logging.WARNING)

from flamapy.interfaces.python.flamapy_feature_model import (  # noqa: E402
    FLAMAFeatureModel)

from taskman import Product  # noqa: E402


def load(path="task-manager.uvl"):
    return FLAMAFeatureModel(path)


def selected(conf):
    if isinstance(conf, (set, frozenset)):
        return set(conf)
    if isinstance(conf, dict):
        return {f for f, v in conf.items() if v}
    return set(conf.get_selected_elements())


def check(conf):
    """Build the product and use it. Return None or the error."""
    with tempfile.TemporaryDirectory() as folder:
        p = Product(selected(conf), folder)
        try:
            p.log_in("ana", "secret")
            p.new_task("Hand in the lab", date(2026, 12, 15))
            p.new_task("Review grades", date(2027, 1, 8))
            p.export()
            return None
        except Exception as e:  # noqa: BLE001
            return f"{type(e).__name__}: {e}"
        finally:
            p.close()
