import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
MATERIAL = HERE.parent.parent
sys.path.insert(0, str(HERE))
import traceability  # noqa: E402

MODEL = MATERIAL / "models" / "task-manager.uvl"
FEATURES = MATERIAL / "ch07/b_compositional/taskman/features"


def test_children():
    text = MODEL.read_text("utf-8")
    assert traceability.children(text, "Notifications") == [
        "Email", "Telegram"]
    assert traceability.children(text, "Persistence") == [
        "Memory", "JSON", "SQLite"]


def test_traceability(tmp_path):
    assert traceability.check(MODEL, FEATURES) == ([], [])
    copy = tmp_path / "c"
    shutil.copytree(FEATURES, copy)
    (copy / "telegram.py").unlink()
    (copy / "sms.py").write_text("")
    assert traceability.check(MODEL, copy) == (
        ["telegram"], ["sms"])


def test_traceability_command():
    script = str(HERE / "traceability.py")
    r = subprocess.run([sys.executable, script], capture_output=True,
                       text=True, encoding="utf-8")
    assert r.returncode == 1 and r.stderr.startswith("Usage:")
    r = subprocess.run([sys.executable, script, str(MODEL), str(FEATURES)],
                       capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0 and r.stdout.startswith("everything matches")


def test_email_with_language(capsys):
    import email_with_language as e
    from types import SimpleNamespace
    service = SimpleNamespace(listeners=[])
    e.install(service, {"language": "es"})
    task = SimpleNamespace(id=1, title="regar", done=False)
    service.listeners[0]("created", task)
    assert capsys.readouterr().out == "[email] Nueva tarea 1. regar\n"
