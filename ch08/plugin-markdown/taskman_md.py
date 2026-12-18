"""Markdown exporter that is installed as a separate package."""


def export(tasks, path):
    with open(path, "w", encoding="utf-8") as f:
        for t in tasks:
            f.write(f"- [{'x' if t.done else ' '}] {t.title}\n")
