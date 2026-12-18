import csv


def export(tasks, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "title", "done"])
        for t in tasks:
            w.writerow([t.id, t.title, int(t.done)])
