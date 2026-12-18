import csv
import json
from datetime import date

import pytest

from taskman import plugins as plugins_module
from taskman.cli import main
from taskman.flags import Flags
from taskman.model import Task
from taskman.plugins import Plugins

TASKS = [Task(1, "water", True), Task(2, "pay (rent)")]


@pytest.fixture
def here(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_enable_at_run_time(here):
    p = Plugins()
    with pytest.raises(LookupError):
        p.export("csv", TASKS, "t.csv")
    p.enable("csv")
    p.export("csv", TASKS, "t.csv")
    rows = list(csv.reader(open("t.csv", encoding="utf-8")))
    assert rows[2] == ["2", "pay (rent)", "0"]
    assert json.loads(open("plugins.json").read()) == ["csv"]
    p.disable("csv")
    with pytest.raises(LookupError):
        p.export("csv", TASKS, "t.csv")


def test_state_survives(here):
    Plugins().enable("pdf")
    assert "pdf" in Plugins().enabled


def test_valid_pdf(here):
    p = Plugins()
    p.enable("pdf")
    p.export("pdf", TASKS, "t.pdf")
    data = open("t.pdf", "rb").read()
    assert data.startswith(b"%PDF-1.4") and data.endswith(b"%%EOF\n")
    xref = int(data.split(b"startxref\n")[1].split()[0])
    assert data[xref:xref + 4] == b"xref"
    assert b"pay \\(rent\\)" in data


def test_unknown(here):
    with pytest.raises(LookupError):
        Plugins().enable("docx")


def test_entry_point(here, monkeypatch):
    class Fake:
        name = "md"

        def load(self):
            import types
            m = types.ModuleType("fake")
            m.export = lambda tasks, path: open(path, "w").write(
                str(len(tasks)))
            return m
    monkeypatch.setattr(plugins_module, "entry_points",
                        lambda group: [Fake()])
    p = Plugins()
    p.enable("md")
    p.export("md", TASKS, "t.md")
    assert open("t.md").read() == "2"


def write_flags(content):
    with open("flags.json", "w", encoding="utf-8") as f:
        json.dump(content, f)


def test_stable_percentage(here):
    write_flags({"x": {"type": "release", "enabled": True,
                       "percentage": 30}})
    f = Flags()
    users = [f"u{i}" for i in range(1000)]
    enabled = [u for u in users if f.enabled("x", u)]
    assert 250 < len(enabled) < 350
    assert enabled == [u for u in users if Flags().enabled("x", u)]


def test_types_and_expiry(here):
    write_flags({
        "a": {"type": "permission", "enabled": True, "users": ["nora"]},
        "b": {"type": "release", "enabled": True, "expires": "2026-01-01"},
        "c": {"type": "ops", "enabled": False}})
    f = Flags()
    assert f.enabled("a", "nora") and not f.enabled("a", "bruno")
    assert not f.enabled("c") and not f.enabled("nothing")
    assert f.enabled("nothing", default=True)
    assert f.expired(date(2026, 6, 1)) == ["b"]
    write_flags({"z": {"type": "other"}})
    with pytest.raises(ValueError):
        Flags()


def test_cli_flag_and_plugin(here, capsys):
    write_flags({"export_pdf": {"type": "permission", "enabled": True,
                                "users": ["nora"]},
                 "read_only": {"type": "ops",
                               "enabled": False}})
    main(["add", "water"])
    assert main(["--user", "nora", "export", "pdf", "a.pdf"]) == 1
    main(["enable", "pdf"])
    assert main(["--user", "bruno", "export", "pdf", "a.pdf"]) == 2
    assert main(["--user", "nora", "export", "pdf", "a.pdf"]) == 0
    main(["plugins"])
    assert "* pdf" in capsys.readouterr().out


def test_read_only(here):
    write_flags({"read_only": {"type": "ops",
                               "enabled": True}})
    assert main(["add", "x"]) == 2
    assert main(["list"]) == 0


def test_does_not_start_without_flags(here, capsys):
    assert main(["--user", "bruno", "list"]) == 2
    assert "flags.json" in capsys.readouterr().err
    (here / "flags.json").write_text("{broken")
    assert main(["list"]) == 2
    assert "is not valid JSON" in capsys.readouterr().err


def test_misspelled_key(here, capsys):
    write_flags({})
    (here / "taskman.toml").write_text('langage = "es"\n')
    assert main(["list"]) == 2
    assert "langage" in capsys.readouterr().err


def test_uninstalled_plugin(here, capsys):
    write_flags({})
    (here / "plugins.json").write_text('["csv", "ghost"]')
    assert main(["list"]) == 0
    err = capsys.readouterr().err
    assert "ghost" in err and "is not installed" in err
    assert main(["disable", "ghost"]) == 0
    assert json.loads((here / "plugins.json").read_text()) == ["csv"]


def test_pdf_with_euro(here):
    p = Plugins()
    p.enable("pdf")
    p.export("pdf", [Task(1, "pay 10 €"), Task(2, "café 😀")],
             "t.pdf")
    data = open("t.pdf", "rb").read()
    assert b"pay 10 \x80" in data and b"caf\xe9 ?" in data
    length = int(data.split(b"/Length ")[1].split()[0])
    stream = data.split(b">>\nstream\n")[1].split(b"\nendstream")[0]
    assert len(stream) == length
