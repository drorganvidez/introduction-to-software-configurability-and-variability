import pytest

from taskman import config, language, persistence
from taskman.cli import main
from taskman.service import TaskService


@pytest.mark.parametrize("kind", ["memory", "json", "sqlite"])
def test_full_cycle(kind, tmp_path):
    repo = persistence.create(kind, tmp_path / f"t.{kind}")
    s = TaskService(repo)
    s.create("buy bread")
    s.create("call Ana")
    s.complete(1)
    s.delete(2)
    [t] = s.list_tasks()
    assert (t.id, t.title, t.done) == (1, "buy bread", True)


@pytest.mark.parametrize("kind", ["json", "sqlite"])
def test_persists_between_runs(kind, tmp_path):
    path = tmp_path / f"t.{kind}"
    TaskService(persistence.create(kind, path)).create("a")
    other = TaskService(persistence.create(kind, path))
    assert [t.title for t in other.list_tasks()] == ["a"]


def test_configuration_layers(tmp_path):
    f = tmp_path / "taskman.toml"
    f.write_text('persistence = "sqlite"\nlanguage = "en"\n')
    conf = config.load(f, env={"TASKMAN_LANGUAGE": "es"},
                       args={"persistence": "memory"})
    assert conf["persistence"] == "memory"
    assert conf["language"] == "es"


def test_invalid_value(tmp_path):
    with pytest.raises(ValueError):
        config.load(tmp_path / "no", env={"TASKMAN_LANGUAGE": "fr"})


def test_languages():
    assert language.translator("es")("created", id=3) == "Tarea 3 creada"


def test_unknown_key(tmp_path):
    f = tmp_path / "taskman.toml"
    f.write_text('persistense = "sqlite"\n')
    with pytest.raises(ValueError, match="persistense"):
        config.load(f)


def test_cli(tmp_path, capsys, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "flags.json").write_text("{}")
    assert main(["add", "water"]) == 0
    assert main(["--language", "es", "done", "1"]) == 0
    assert main(["done", "9"]) == 1
    main(["list"])
    out = capsys.readouterr().out
    assert "Task 1 created" in out and "[x] 1 water" in out
