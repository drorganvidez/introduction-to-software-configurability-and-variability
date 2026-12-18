"""Analyzes every UVL model in a folder with flamapy.

Usage
    python analyze_folder.py folder [seconds]

For each .uvl file it prints in CSV the number of features
and the number of configurations. If the count takes longer than the limit
(60 seconds by default), it marks it as not finished. The exact column
is no when flamapy warns that the count leaves out constraints
that are not Boolean, such as arithmetic ones over attributes. That number
is not the number of valid configurations of the model.
"""
import csv
import logging
import multiprocessing as mp
import sys
import warnings
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
logging.disable(logging.WARNING)


def analyze(path, queue):
    from flamapy.interfaces.python.flamapy_feature_model import (
        FLAMAFeatureModel)
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            fm = FLAMAFeatureModel(str(path))
            n = len(fm.fm_model.get_features())
            total = fm.configurations_number()
        exact = not any("not exact" in str(w.message) for w in caught)
        queue.put((n, total, "yes" if exact else "no"))
    except Exception as e:  # model that flamapy cannot read
        queue.put(("error", type(e).__name__, ""))


def with_limit(path, seconds):
    queue = mp.Queue()
    p = mp.Process(target=analyze, args=(path, queue))
    p.start()
    p.join(seconds)
    if p.is_alive():
        p.terminate()
        return ("", "not finished", "")
    return queue.get()


def main():
    folder = Path(sys.argv[1])
    seconds = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    output = csv.writer(sys.stdout)
    output.writerow(["model", "features",
                     "configurations", "exact"])
    for path in sorted(folder.rglob("*.uvl")):
        output.writerow([path.name, *with_limit(path, seconds)])


if __name__ == "__main__":
    main()
