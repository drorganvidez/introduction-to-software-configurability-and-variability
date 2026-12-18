import subprocess
import sys

import pytest

from conftest import HERE

sys.path.insert(0, str(HERE / "a_annotative"))
sys.path.insert(0, str(HERE / "b_compositional"))
import compose  # noqa: E402
import preproc  # noqa: E402

COMBINATIONS = [[], ["Email"], ["Telegram"], ["Email", "Telegram"]]


def expected(channels):
    return {c.lower() for c in channels}


def channels_in(output):
    return {x[1:x.index("]")] for x in output.splitlines()
            if x.startswith("[") and "]" in x and x[1] != "x"
            and x[1] != " "}


def run(cli, capsys, args):
    cli.main(["--persistence", "json"] + args)
    return capsys.readouterr().out


@pytest.mark.parametrize("channels", COMBINATIONS)
def test_annotative(channels, tmp_path, monkeypatch, capsys, load):
    preproc.derive(HERE / "a_annotative" / "taskman",
                   tmp_path / "p" / "taskman", channels)
    monkeypatch.chdir(tmp_path)
    cli = load(tmp_path / "p")
    output = run(cli, capsys, ["add", "x"])
    assert channels_in(output) == expected(channels)
    code = (tmp_path / "p/taskman/service.py").read_text("utf-8")
    assert "#if" not in code
    assert ("telegram" in code) == ("Telegram" in channels)


@pytest.mark.parametrize("channels", COMBINATIONS)
def test_compositional(channels, tmp_path, monkeypatch, capsys,
                       load):
    compose.compose(tmp_path / "p", channels)
    monkeypatch.chdir(tmp_path)
    cli = load(tmp_path / "p")
    output = run(cli, capsys, ["add", "x"])
    assert channels_in(output) == expected(channels)


@pytest.mark.parametrize("channels", COMBINATIONS)
def test_injection(channels, tmp_path, monkeypatch, capsys, load):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("TASKMAN_NOTIFICATIONS",
                       ",".join(c.lower() for c in channels))
    cli = load(HERE / "c_injection")
    output = run(cli, capsys, ["add", "x"])
    assert channels_in(output) == expected(channels)


def test_constraint_in_all_three(tmp_path, monkeypatch, capsys,
                                 load):
    monkeypatch.chdir(tmp_path)
    preproc.derive(HERE / "a_annotative" / "taskman",
                   tmp_path / "a" / "taskman", ["Email"])
    compose.compose(tmp_path / "b", ["Email"])
    monkeypatch.setenv("TASKMAN_NOTIFICATIONS", "email")
    for folder in (tmp_path / "a", tmp_path / "b",
                   HERE / "c_injection"):
        cli = load(folder)
        assert cli.main(["--persistence", "memory", "list"]) == 2
        assert capsys.readouterr().err == (
            "configuration error. notifications need to be "
            "saved to disk\n")


@pytest.mark.parametrize("toml, channels", [
    ('notifications = "email"', {"email"}),
    ('notifications = "email, telegram"', {"email", "telegram"}),
    ('notifications = ["telegram"]', {"telegram"}),
])
def test_injection_formats(toml, channels, tmp_path, monkeypatch, capsys,
                           load):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("TASKMAN_NOTIFICATIONS", raising=False)
    (tmp_path / "taskman.toml").write_text(toml + "\n", "utf-8")
    cli = load(HERE / "c_injection")
    assert channels_in(run(cli, capsys, ["add", "x"])) == channels


@pytest.mark.parametrize("toml", ['notifications = ["sms"]',
                                  "notifications = 3",
                                  'notification = ["email"]'])
def test_injection_errors(toml, tmp_path, monkeypatch, capsys, load):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("TASKMAN_NOTIFICATIONS", raising=False)
    (tmp_path / "taskman.toml").write_text(toml + "\n", "utf-8")
    cli = load(HERE / "c_injection")
    assert cli.main(["list"]) == 2
    assert capsys.readouterr().err.startswith("configuration error.")


def test_names_against_the_model(tmp_path):
    with pytest.raises(ValueError, match="Did you mean Telegram?"):
        preproc.derive(HERE / "a_annotative" / "taskman",
                       tmp_path / "p" / "taskman", ["telegram"])
    with pytest.raises(ValueError, match="Telgram"):
        preproc.process("# #if Telgram\nx\n# #endif\n", set(),
                        preproc.features())
    with pytest.raises(ValueError, match="Did you mean Email?"):
        compose.compose(tmp_path / "q", ["Emai"])
    with pytest.raises(ValueError, match="has no module"):
        compose.compose(tmp_path / "q", ["Web"])
    assert not (tmp_path / "p").exists() and not (tmp_path / "q").exists()


def test_nested_preproc():
    text = "a\n# #if X\nb\n# #if Y\nc\n# #endif\n# #endif\nd\n"
    assert preproc.process(text, {"X"}) == "a\nb\nd\n"
    with pytest.raises(SyntaxError):
        preproc.process("# #if X\n", {"X"})


def test_measure_works():
    r = subprocess.run([sys.executable, str(HERE / "measure.py")],
                       capture_output=True, text=True, check=True)
    assert "c_injection" in r.stdout
