# Chapter 8. Configuration at startup and at run time

This folder starts from the base task manager and adds two things to it.

- A system of export plugins (`taskman/plugins.py`). Two exporters come
  in `taskman/exporters` (CSV and PDF, the latter written by
  hand with no dependencies) and a third one, to Markdown, as a separate
  package in `plugin-markdown`, which is announced with an entry point.
- A minimal manager of feature flags (`taskman/flags.py`) that reads
  `flags.json`, with the four types of flag, gradual rollout by
  percentage and expiry dates.

## Lab. Turn the export into a plugin that can be enabled at run time

1. Start from the `taskman` folder of the repository.
2. Create the `exporters` package with one module for CSV and another for
   PDF, each with a function `export(tasks, path)`.
3. Write a class that discovers the exporters without importing them,
   enables and disables them and keeps the list of enabled ones in a file.
4. Add the commands `plugins`, `enable`, `disable` and `export`.
5. Create an installable package with a Markdown exporter, announce it with
   an entry point in the group `taskman.exporters` and install it with `pip`.
6. Put the export to PDF behind a release flag with gradual rollout
   and an expiry date.

## How to run it

This chapter has no installation of its own except for the Markdown plugin.
Use the `.venv` environment at the root of the companion material, created
with `pip install -r requirements.txt` as the root `README.md` explains, and
activate it. All the commands are run from this folder, `ch08`, because the
task manager looks for `flags.json` here and saves `plugins.json` and the
tasks here.

The plugin is installed in that same environment, also from `ch08`.

```
pip install ./plugin-markdown
```

pip leaves the folders `build` and `taskman_md.egg-info` in
`plugin-markdown`, which you can delete. To remove the plugin, run
`pip uninstall taskman-md`.

```
python -m taskman add "water"
python -m taskman plugins
python -m taskman enable csv
python -m taskman export csv tasks.csv
python -m taskman enable pdf
python -m taskman --user nora export pdf tasks.pdf
python -m taskman --user bruno export pdf tasks.pdf
python -m taskman flags
```

### Expected output

```
Task 1 created
  csv
  md
  pdf
pdf is not yet available to bruno
sort_by_title expired on 2026-11-30, delete it
```

`enable` and `export` print nothing when all goes well. The folder ends up
with `tasks.csv`, with the header `id,title,done` and the row
`1,water,0`, and `tasks.pdf`, exported for `nora`. With the example
`flags.json`, `nora` falls inside the 20% that sees the export to PDF and
`bruno` does not. The `sort_by_title` flag is expired on purpose, so that
`flags` has something to say. Before December 1, 2026 it says nothing, and
from March 2, 2027 it also warns about `export_pdf`, because the date in
`expires` is the last valid day. Without the plugin installed, `plugins` does
not show `md`. If you repeat the commands, the task number grows, because the
tasks are saved in `tasks.json`.

## What the task manager does when something is missing

- Without `flags.json` in the current folder, or with a `flags.json` that is
  not valid JSON, the task manager does not start. Assuming there are no
  flags would turn on the export to PDF for everyone and turn off `read_only`.
- An unknown key in `taskman.toml`, for example `langage`, also
  keeps it from starting, and the message says which one it is.
- If an enabled plugin is no longer installed, the task manager warns you,
  ignores it and carries on. `python -m taskman disable md` removes it from
  `plugins.json`.
- The PDF exporter writes the characters in cp1252, which includes
  accented letters, the ñ and the euro sign. The others come out as `?`.

## A deliberate limitation

The user comes from `--user`, or from the system user if you do not give it,
and anyone can type `--user nora`. That is enough to try out the gradual
rollout, but the permission flag `export_md` does not protect anything. In a
real program the user comes from authentication, for example from the session
opened on the website, never from something typed by whoever runs the command.

## Tests

```
python -m pytest tests
```
