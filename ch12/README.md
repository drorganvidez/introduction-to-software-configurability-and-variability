# Chapter 12. Getting started in variability research

| File | What it is for |
|---|---|
| `reading-template.md` | Template for reading a paper in three passes and classifying it |
| `replication-checklist.md` | Checklist for replicating a result |
| `analyze_folder.py` | Counts features and configurations of every `.uvl` in a folder, with a time limit |

Copy the template and the checklist for each paper you read and fill them in as you go.

The script takes the folder and, optionally, the time limit in seconds per model, 60 by default. It needs flamapy 2.9.0, installed as explained in the `README.md` at the root.

```bash
python analyze_folder.py folder-with-models 60 > results.csv
```

On the models of Chapter 11, with `python analyze_folder.py ../ch11`, it prints this.

```
model,features,configurations,exact
task-manager-v1.uvl,20,288,yes
task-manager-v2-no-memory.uvl,20,384,yes
task-manager-v2-postgresql.uvl,21,416,yes
task-manager-v2-refactor.uvl,20,288,yes
task-manager-v2-telegram-web.uvl,20,224,yes
```

flamapy counts the root and the intermediate features as features, not only the leaves.

The last column is `no` when flamapy warns that its count leaves out some constraint that is not Boolean. With `python analyze_folder.py ../models` this happens with the two watches that add up power values and with the shop with the warehouses.

```
model,features,configurations,exact
burger-cover.uvl,15,88,yes
plan-cardinality.uvl,4,6,yes
shop-cardinality.uvl,6,7,no
smartwatch-arithmetic.uvl,9,32,no
smartwatch-bounded.uvl,9,32,no
task-manager-dead.uvl,20,96,yes
task-manager-void.uvl,20,0,yes
task-manager.uvl,20,288,yes
watch.uvl,10,48,yes
```

Those 32 configurations of the watches are the ones of the tree and the logical constraints, without the constraint `sum(Power) <= Watt`. They are not the valid configurations. With an unbounded `Integer Watt` they cannot be counted, and with `Watt <= 12` Z3 counts 31. The 7 of the shop treat `Warehouse` as a normal mandatory feature, without its copies. The `README.md` in `models` explains both cases.
