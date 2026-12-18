# Chapter 10. Testing and measuring configurable systems

Companion material for Chapter 10. It contains a minimal, self-contained version of the task manager, `taskman.py`, which builds any of its 288 products from a list of features. **The code has an interaction bug on purpose.** Try to find it with the tests before you read the solution.

## Setting up the environment

This chapter has no installation of its own. It uses the `.venv` environment that you create at the root of the companion material by following the root `README.md`, with `pip install -r requirements.txt`, which already installs flamapy 2.9.0 and numpy. Activate it and enter this folder with `cd ch10`. All the scripts are run from here.

## Files

| File | What it does |
|---|---|
| `taskman.py` | The configurable task manager. Persistences, notifications, export, language and authentication |
| `common.py` | Loads the model and defines `check(conf)`, a smoke test that creates two tasks and exports them |
| `check.py all` | Tests the 288 products |
| `check.py 2wise` | Tests a 2-wise sample, shows the features common to the failures, and counts the healthy products that have each one |
| `check.py random N [seed]` | Tests N products chosen uniformly |
| `detection.py` | Measures how often a random sample contains some faulty product |
| `performance.py [n]` | Measures the time of a sample of 2n products (80 by default), five times each, and learns a linear performance-influence model with an interval for each coefficient |

## Lab. Find a faulty interaction in the task manager with 2-wise sampling

1. Run `python check.py 2wise`. Write down which products fail and which features they have in common.
2. Without looking at `taskman.py`, write your hypothesis about the interaction responsible and explain what the last line of the output, which counts the healthy products that contain each suspicious feature, tells you about it.
3. Open `taskman.py`, locate the bug and fix it in the piece that breaks what the others expect from it.
4. Run `python check.py all` and check that no product fails.
5. Run `python performance.py` and check that none is skipped anymore.

`performance.py` takes from one to three minutes, depending on the computer and on whether the products with the bug are skipped or not. Its times depend on your machine and change a little on each run. What matters is which terms weigh the most and which ones stay below the noise. The expected output after fixing the bug is in the solutions.

The solutions to the exercises are in `../solutions/ch10.md`.
