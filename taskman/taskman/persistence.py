"""The three variants of Persistence in the model."""
import json
import sqlite3
from pathlib import Path

from .model import Task


class Memory:
    def __init__(self):
        self._tasks = {}

    def save(self, task):
        self._tasks[task.id] = task

    def delete(self, id):
        self._tasks.pop(id, None)

    def all(self):
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def next_id(self):
        return max(self._tasks, default=0) + 1


class JSON(Memory):
    def __init__(self, path):
        super().__init__()
        self._path = Path(path)
        if self._path.exists():
            data = json.loads(self._path.read_text("utf-8"))
            for d in data:
                self._tasks[d["id"]] = Task(**d)

    def _dump(self):
        data = [t.__dict__ for t in self.all()]
        text = json.dumps(data, ensure_ascii=False, indent=2)
        self._path.write_text(text, "utf-8")

    def save(self, task):
        super().save(task)
        self._dump()

    def delete(self, id):
        super().delete(id)
        self._dump()


class SQLite:
    def __init__(self, path):
        self._con = sqlite3.connect(path)
        self._con.execute(
            "CREATE TABLE IF NOT EXISTS task (id INTEGER "
            "PRIMARY KEY, title TEXT, done INTEGER)")

    def save(self, task):
        self._con.execute(
            "INSERT OR REPLACE INTO task VALUES (?, ?, ?)",
            (task.id, task.title, int(task.done)))
        self._con.commit()

    def delete(self, id):
        self._con.execute("DELETE FROM task WHERE id = ?", (id,))
        self._con.commit()

    def all(self):
        rows = self._con.execute(
            "SELECT id, title, done FROM task ORDER BY id")
        return [Task(i, t, bool(d)) for i, t, d in rows]

    def next_id(self):
        row = self._con.execute("SELECT MAX(id) FROM task")
        return (row.fetchone()[0] or 0) + 1


def create(kind, path=None):
    if kind == "memory":
        return Memory()
    if kind == "json":
        return JSON(path or "tasks.json")
    if kind == "sqlite":
        return SQLite(path or "tasks.db")
    raise ValueError(f"unknown persistence: {kind}")
