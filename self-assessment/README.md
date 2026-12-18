# Self-assessment test

Material for Appendix F, the self-assessment test, and Appendix G, its solutions. Take the test before you run anything in this folder, because the outputs contain the answers.

Use the `.venv` environment at the root of the companion material, as the `README.md` at the root explains, and run the commands from this folder.

| File | Question | What it contains |
|---|---|---|
| `with-errors.uvl` | Q9 | A model of the task manager with three errors |
| `coffee-machine.uvl` | Q17 | The model that `prediction.py` analyzes |
| `prediction.py` | Q17 | The script whose output you have to predict |
| `kconfig/Kconfig` | Q22 | Part of the task manager in Kconfig, with an error |
| `kconfig/Kconfig.fixed` | Q22 | The fix |
| `check.py` | all | Recomputes the figures of the solutions with flamapy |

```
python ../ch05/analyze.py with-errors.uvl
python prediction.py
python check.py
```

The two Kconfiglib commands are run from `kconfig`. The first one creates a `.config` with the default values and the second one tries to save to memory with notifications through Telegram.

```
cd kconfig
alldefconfig
setconfig PERSISTENCE_MEMORY=y TELEGRAM=y
```

With the fixed file, the same assignment is rejected.

```
alldefconfig Kconfig.fixed
setconfig --kconfig Kconfig.fixed PERSISTENCE_MEMORY=y TELEGRAM=y
```
