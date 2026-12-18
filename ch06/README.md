# Chapter 6. Counting, sampling and exploring configurations

Companion material for Chapter 6. All the scripts use the model `task-manager.uvl` in this folder and are run from here.

## Setting up the environment

This chapter has no installation of its own. It uses the `.venv` environment that you create at the root of the companion material by following the root `README.md`, with `pip install -r requirements.txt`, which already installs flamapy 2.9.0. Activate it and enter this folder with `cd ch06`.

## Scripts

| Script | What it does |
|---|---|
| `count.py [model.uvl]` | Counts the products with SAT and with a BDD, and gives the estimate without constraints and the distribution by number of features |
| `replicate.py k` | Builds a family with k copies of the task manager and compares the time to count by enumerating and by compiling into a BDD |
| `bias.py` | Generates 10,000 products by walking down the tree at random and shows the bias against the real frequencies |
| `sample.py` | Compares the pair coverage of uniform samples with that of a 2-wise sample |
| `configurator.py [+Feature -Feature ...]` | Minimal configurator that propagates decisions and explains conflicts. With no arguments it asks for the decisions one by one. A name with no sign is taken as `+` |
| `common.py` | Functions shared by the scripts above |

## Lab. Count the configurations of the task manager and of a large model from UVLHub

1. Run `python count.py`. You should get 288 with both backends and an estimate of 576.
2. Run `python replicate.py k` with k equal to 1, 2, 5 and 20 and write down the BDD times on your machine.
3. Go to https://www.uvlhub.io, download a model with more than a hundred features, and count its products with `python count.py path/to/model.uvl`. If the SAT backend takes more than a minute, interrupt it.
4. Generate a 2-wise sample and a random sample of the same size for that model and compare their coverage with `fm.coverage(sample, 2)`.
5. Write a paragraph that explains which technique you would use to test that line if each product took ten minutes to compile.

The solutions to the exercises are in `../solutions/ch06.md`.
