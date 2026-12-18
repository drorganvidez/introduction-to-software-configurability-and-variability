# Chapter 11. Variability evolution

| File | Change with respect to `task-manager-v1.uvl` | Edit |
|---|---|---|
| `task-manager-v1.uvl` | Original model of the task manager, 288 products | |
| `task-manager-v2-postgresql.uvl` | Adds `PostgreSQL` as a fourth persistence option | generalization |
| `task-manager-v2-telegram-web.uvl` | Adds the constraint `Telegram => Web` | specialization |
| `task-manager-v2-refactor.uvl` | The `or` group of notifications becomes `optional` with a constraint | refactoring |
| `task-manager-v2-no-memory.uvl` | Replaces `Memory` with `PostgreSQL` and removes its constraint | arbitrary |
| `compare.py` | Classifies the edit between two models by comparing their products | |

## Setting up the environment

This chapter has no installation of its own. It uses the `.venv` environment created at the root of the companion material by following the `README.md` at the root, with `pip install -r requirements.txt`, which already installs flamapy 2.9.0. Activate it and enter this folder with `cd ch11`.

## Lab

```bash
python compare.py task-manager-v1.uvl task-manager-v2-telegram-web.uvl
```

Results with flamapy 2.9.0.

| Proposal | Products | Lost | New | Edit |
|---|---|---|---|---|
| postgresql | 416 | 0 | 128 | generalization |
| telegram-web | 224 | 64 | 0 | specialization |
| refactor | 288 | 0 | 0 | refactoring |
| no-memory | 384 | 32 | 128 | arbitrary |

`compare.py` enumerates every configuration. It works for models with a few hundred or a few thousand products, not for large models.
