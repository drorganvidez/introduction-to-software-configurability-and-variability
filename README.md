# Introduction to Software Configurability and Variability

Companion material for the readers of *Introduction to Software Configurability and Variability*, by David Romero Organvídez (Universidad de Sevilla, Diverso Lab research group).

Here you will find the UVL models, the scripts, the starting files for the labs and the solutions to the exercises. The text of the book is not part of this repository.

## How it is organized

Each chapter has its own folder, from `ch01` to `ch13`, with a `README.md` that repeats the instructions of the lab and explains what each file does. The `appA` folder goes with the appendix on logic, and the `taskman` folder contains the code of the task manager, the example that runs through the whole book.

The `models` folder gathers all the UVL models that appear in the book. The scripts of the chapters read them with relative paths such as `../models/task-manager.uvl`, so they are run from the folder of their chapter.

The `solutions` folder has one file per chapter with the complete solutions to the exercises and the labs, and a `models` subfolder with the models that appear in them. Appendix E of the book only includes a selection, from Chapters 1 to 6, 10, 11 and 13.

The `self-assessment` folder has the models and the scripts of the self-assessment test in Appendices F and G, with its own `README.md`.

The `figures` folder has all the figures in the book, each one in PDF and SVG, with an index in its `README.md`. You can use them in classes, presentations and your own material, even modified, as long as you cite the book.

## Installation

The scripts use Python 3.12. flamapy 2.9.0 needs Python 3.11 or later, but one of its dependencies, `python-sat`, only publishes precompiled packages for 3.11 and 3.12. With later versions pip tries to compile it and fails if you do not have a C compiler.

Install Python 3.12 from https://www.python.org/downloads/. On Windows leave the box for the `py` launcher checked in the installer, install Git from https://git-scm.com and work in Git Bash or PowerShell. Do not use `python3` on Windows, because if there is no Python registered under that name it opens a message to install it from the Microsoft Store.

Clone the repository and create a single virtual environment, `.venv`, at its root. It works for every chapter.

```
git clone https://github.com/drorganvidez/introduction-to-software-configurability-and-variability.git
cd introduction-to-software-configurability-and-variability
```

| System | Create the environment | Activate it |
|---|---|---|
| Linux and macOS | `python3.12 -m venv .venv` | `source .venv/bin/activate` |
| Windows, Git Bash | `py -3.12 -m venv .venv` | `source .venv/Scripts/activate` |
| Windows, PowerShell | `py -3.12 -m venv .venv` | `.venv\Scripts\Activate.ps1` |

With the environment active, the terminal shows `(.venv)` at the beginning of the line. You have to activate it again in every terminal you open. Then, from the root of the companion material, install the packages.

```
pip install -r requirements.txt
```

`requirements.txt` pins four packages. flamapy analyzes feature models from Chapter 5 on, kconfiglib reads Kconfig files (Chapter 9), numpy fits the performance model (Chapter 10) and pytest runs the tests of `ch07`, `ch08` and `taskman`. The Markdown exporter of Chapter 8 is a separate package that the lab installs from `ch08` with `pip install ./plugin-markdown`.

pip also installs the dependencies of those four packages, about twenty more, in the latest version it finds. `requirements-lock.txt` is the lock file of Chapter 11. It pins the 26 packages to the versions used to check the companion material in December 2026, with Python 3.12. If something stops working with `requirements.txt` after a while, create a new environment and install from the lock file.

```
pip install -r requirements-lock.txt
```

To check that everything works, analyze the model of the task manager.

```
cd ch05
python analyze.py ../models/task-manager.uvl
```

It should say that the model is satisfiable and that it has 288 configurations. The warning about the `namespace` that appears before is normal.

### If something goes wrong

- `Failed building wheel for python-sat`. The environment was created with a Python later than 3.12. Delete `.venv` and create it again with 3.12.
- `No suitable Python runtime found` when running `py -3.12`. `py -0` lists the versions that the launcher knows. If 3.12 is not there, reinstall it from python.org with the launcher box checked.
- `ModuleNotFoundError: No module named 'flamapy'`. The environment is not active.
- `No such file or directory` when opening a model. The scripts are run from the folder of their chapter, because they read the models with paths such as `../models/task-manager.uvl`.
- Broken accented letters in the terminal. Run `export PYTHONUTF8=1` in Bash or `$env:PYTHONUTF8 = "1"` in PowerShell before the script.

Chapter 13 uses SPLENT, which needs Docker and works on Linux, macOS or WSL. Its installation is in the chapter itself and at https://docs.splent.io.

## Resources to keep learning

- [UVL](https://uvl-ecosystem.org), the official website of the language, with the grammar and the catalog of tools.
- [SPLENT Marketplace](https://marketplace.splent.io), with reusable features and product lines and a configurator in the browser.
- [Software variability and computational thinking](https://diversolab.us.es/rea-variabilidad/), an open educational resource by Diverso Lab.
- [Variability Thinking Test](https://diversolab.us.es/tvt/), ten questions to measure how you reason about variability.

## License

The code and the models in this repository are distributed under the MIT license, whose text is in `LICENSE`. The text of the book and the figures in the `figures` folder are published under the Creative Commons Attribution 4.0 International license (CC BY 4.0).
