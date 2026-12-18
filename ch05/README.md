# Chapter 5. Automated reasoning

The scripts use flamapy 2.9.0 with Python 3.12, as the root README explains. Run them from this folder.

| Script | What it does |
|---|---|
| `analyze.py` | Satisfiability, number of configurations, core, dead and false optional features of a model |
| `explain.py` | Explains why each dead feature of a model is dead |
| `diagnose.py` | Gives a minimal conflict and the diagnoses of a model that does not allow any product |
| `dead.py` | Walks a directory and lists the models with dead features (exercise E5.4). It also accepts a single `.uvl` file |
| `cli-oauth.csvconf` | Partial configuration with CLI and OAuth for `flamapy satisfiable_configuration` |
| `telegram.csvconf` | Partial configuration with Telegram for `flamapy commonality` |

```
python analyze.py ../models/task-manager.uvl
python explain.py ../models/task-manager-dead.uvl
python diagnose.py ../models/task-manager-void.uvl
python dead.py ..
```

## Lab. Cause a dead feature

Open the model of the task manager in https://ide.flamapy.org and run the dead feature analysis. It should come out empty. Now add the constraint `Notifications`, alone on its line, which makes notifications always present, and the constraint `CLI`. Run the analysis again. Which features have died and why? Then ask flamapy, from Python, for an explanation with `fm.explain_dead_feature("Web")` and compare it with your reasoning. Finish by counting the configurations before and after the change.

The modified model is in `../models/task-manager-dead.uvl`, in case you want to compare it with yours. The solution is in `../solutions/ch05.md`.

## The flamapy command

From the root of the repository, with the environment activated.

```
flamapy configurations_number models/task-manager.uvl
flamapy satisfiable_configuration models/task-manager.uvl ch05/cli-oauth.csvconf
flamapy commonality models/task-manager.uvl ch05/telegram.csvconf
flamapy plan configurations_number models/task-manager.uvl
flamapy configurations_number models/task-manager.uvl --backend sat -v
flamapy configurations_number models/smartwatch-bounded.uvl --backend z3
```

The `--backend` and `-v` options are written after the name of the subcommand, and the most convenient thing is to put them at the end. Written before the subcommand, flamapy answers with an error. Each command fits on a single line, so you can paste them the same way in Bash and in PowerShell.

The official flamapy documentation is at https://docs.flamapy.org.
