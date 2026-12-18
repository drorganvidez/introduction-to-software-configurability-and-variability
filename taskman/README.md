# The task manager

This is the example that runs through the whole book. This folder contains the
starting version, small on purpose, written in Python without external
dependencies. It implements these features of the model
`models/task-manager.uvl`.

| Feature | Where it is |
|---|---|
| CLI Interface | `taskman/cli.py` |
| Memory, JSON and SQLite Persistence | `taskman/persistence.py` |
| ES and EN Language | `taskman/language.py` |

The web interface, authentication, notifications and export are not here.
Notifications are added in `ch07`, export in `ch08`, and the full version as a
product line is built in Chapter 13.

## Usage

It needs nothing that Python does not already include. Use the `.venv`
environment at the root of the companion material, the one described in the
root `README.md`, and run the commands from this folder, `taskman`.

```
python -m taskman add "water the plants"
python -m taskman list
python -m taskman done 1
python -m taskman --persistence sqlite --language es list
```

## Configuration

`taskman/config.py` reads the configuration in layers, and each layer overrides
the previous one.

1. Default values (JSON in `tasks.json`, English).
2. `taskman.toml` file in the current directory.
3. Environment variables `TASKMAN_PERSISTENCE`, `TASKMAN_PATH` and
   `TASKMAN_LANGUAGE`.
4. Arguments `--persistence`, `--path` and `--language`.

The companion material does not include any `taskman.toml`. If you want one,
create it in this folder. This is an example.

```toml
persistence = "sqlite"
path = "my-tasks.db"
language = "es"
```

A key other than `persistence`, `path` or `language`, for instance a misspelled
one such as `langauge`, makes the task manager refuse to start and say which
one it is.
If you create a `taskman.toml` to try things out, delete it when you finish.
The labs that start from this folder assume that there is none.

## Tests

pytest is already in the root `requirements.txt`.

```
python -m pytest
```
