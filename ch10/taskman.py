"""Configurable task manager, minimal version for Chapter 10.

A product is built from a set of features of the model
task-manager.uvl. This code contains an interaction bug on
purpose. Find it with the tests before you read the
solution.
"""
import csv
import io
import json
import os
import sqlite3
import sys
from dataclasses import dataclass
from datetime import date

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

TEXTS = {
    "ES": {"new": "Nueva tarea", "due": "vence el"},
    "EN": {"new": "New task", "due": "due on"},
}


@dataclass
class Task:
    title: str
    due: date


# ------------------------------------------------------- persistence
class Memory:
    def __init__(self, folder):
        self.tasks = []

    def save(self, task):
        self.tasks.append(task)
        return task

    def all(self):
        return list(self.tasks)


class JSON:
    def __init__(self, folder):
        self.path = os.path.join(folder, "tasks.json")
        if not os.path.exists(self.path):
            self._write([])

    def _write(self, rows):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(rows, f)

    def save(self, task):
        with open(self.path, encoding="utf-8") as f:
            rows = json.load(f)
        rows.append([task.title, task.due.isoformat()])
        self._write(rows)
        return Task(task.title,
                    date.fromisoformat(rows[-1][1]))

    def all(self):
        with open(self.path, encoding="utf-8") as f:
            return [Task(t, date.fromisoformat(d))
                    for t, d in json.load(f)]


class SQLite:
    def __init__(self, folder):
        path = os.path.join(folder, "tasks.db")
        self.con = sqlite3.connect(path)
        self.con.execute("CREATE TABLE IF NOT EXISTS tasks"
                         " (id INTEGER PRIMARY KEY,"
                         " title TEXT, due TEXT)")

    def save(self, task):
        cur = self.con.execute(
            "INSERT INTO tasks (title, due) VALUES (?, ?)",
            (task.title, task.due.isoformat()))
        self.con.commit()
        row = self.con.execute(
            "SELECT title, due FROM tasks WHERE id = ?",
            (cur.lastrowid,)).fetchone()
        return Task(*row)

    def all(self):
        rows = self.con.execute(
            "SELECT title, due FROM tasks ORDER BY id")
        return [Task(*r) for r in rows]

    def close(self):
        self.con.close()


# ----------------------------------------------------- notifications
class Email:
    def __init__(self, texts):
        self.t, self.sent = texts, []

    def notify(self, task):
        text = (f"{self.t['new']}. {task.title}"
                f" {self.t['due']} {task.due}")
        self.sent.append(text)


class Telegram:
    def __init__(self, texts):
        self.t, self.sent = texts, []

    def notify(self, task):
        text = (f"*{task.title}* {self.t['due']}"
                f" {task.due:%d/%m}")
        self.sent.append(text)


# ------------------------------------------------------------ export
def to_csv(tasks):
    output = io.StringIO()
    w = csv.writer(output)
    w.writerow(["title", "due"])
    for t in tasks:
        w.writerow([t.title, str(t.due)])
    return output.getvalue()


def to_pdf(tasks):
    # A real PDF would need a library. The text is enough here.
    lines = [f"{t.title} ... {t.due}" for t in tasks]
    return "%PDF-simulated\n" + "\n".join(lines)


# ----------------------------------------------------------- product
class Product:
    def __init__(self, features, folder):
        c = set(features)
        self.c = c
        language = "ES" if "ES" in c else "EN"
        self.texts = TEXTS[language]
        classes = {"Memory": Memory, "JSON": JSON, "SQLite": SQLite}
        name = next(n for n in classes if n in c)
        self.store = classes[name](folder)
        self.notifiers = [cls(self.texts)
                          for n, cls in (("Email", Email),
                                         ("Telegram", Telegram))
                          if n in c]
        self.session = None

    def log_in(self, user, secret):
        if "Authentication" not in self.c:
            return True
        method = "OAuth" if "OAuth" in self.c else "UserPassword"
        self.session = (method, user) if secret else None
        return self.session is not None

    def new_task(self, title, due):
        if "Web" in self.c and self.session is None:
            raise PermissionError("you have to log in first")
        saved = self.store.save(Task(title, due))
        for notifier in self.notifiers:
            notifier.notify(saved)
        return saved

    def export(self):
        tasks = self.store.all()
        output = {}
        if "CSV" in self.c:
            output["csv"] = to_csv(tasks)
        if "PDF" in self.c:
            output["pdf"] = to_pdf(tasks)
        return output

    def close(self):
        if hasattr(self.store, "close"):
            self.store.close()
