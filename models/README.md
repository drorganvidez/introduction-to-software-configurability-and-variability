# UVL models of the book

| File | Chapter | Contents |
|---|---|---|
| `task-manager.uvl` | 4 onwards | The complete task manager, with 288 configurations |
| `watch.uvl` | 4 and 5 | The smartwatch in Figure 4.1, with 48 configurations |
| `smartwatch-arithmetic.uvl` | 4 | The watch from the EGC course at the Universidad de Sevilla, with power attributes and an integer feature |
| `smartwatch-bounded.uvl` | 5 | The same watch with the constraint `Watt <= 12`, which Z3 counts in less than a second |
| `plan-cardinality.uvl` | 4 | A group with cardinality `[1..2]`, with 6 configurations |
| `shop-cardinality.uvl` | 4 | The shop in Listing 4.3, with a feature cardinality and a group cardinality. flamapy 2.9.0 cannot count it (explained below) |
| `task-manager-dead.uvl` | 5 | The task manager from the lab in Chapter 5, with three dead features |
| `task-manager-void.uvl` | 5 | The task manager with the constraints `Notifications` and `Memory`, which does not allow any product |
| `burger-cover.uvl` | cover | The burger on the cover, with 88 configurations |

All of them can be read with flamapy 2.9.0. The features that the book presents as abstract carry the `{abstract}` mark. The mark does not change any figure, and the task manager still has 288 configurations.

The models with an `include` block make flamapy print `Includes are not yet supported in flama`. It is a warning, not an error. flamapy 2.9.0 does not read that block and infers the language level from what the model uses.

## The arithmetic model

The arithmetic model needs the Z3 solver for the constraint `sum(Power) <= Watt` to be taken into account.

```python
fm = FLAMAFeatureModel("smartwatch-arithmetic.uvl")
print(fm.satisfiable(backend="z3"))   # True
```

Counting its configurations makes no sense, because `Watt` is an integer with no limit and each value gives a different configuration. This is what happens with flamapy 2.9.0.

- `fm.configurations_number()` uses a BDD by default, which leaves out the arithmetic constraint. It warns that the result is not exact and gives 32, the combinations of the tree without the constraint. With `backend="sat"` it gives the same.
- With `backend="z3"`, or with `backend="auto"`, which chooses Z3, it does not finish. From the terminal, `flamapy configurations_number smartwatch-arithmetic.uvl --backend z3 --timeout 60` gives up after a minute.
- With the constraint `Watt <= 12`, which is `smartwatch-bounded.uvl`, Z3 counts 31 configurations. Each one is a combination of features together with a value of `Watt`, between 7 and 12, and they come from only 10 different combinations of features. `Watt` is in all 31, even though the tree declares it as optional, because without it Z3 does not consider the power constraint satisfied.

```
flamapy configurations_number smartwatch-bounded.uvl --backend z3
```

Any count of a model with attributes that was not done by Z3 ignores the arithmetic constraints, even if the number looks normal.

## The shop with warehouses

`shop-cardinality.uvl` uses a feature cardinality, `Warehouse cardinality [1..3]`. No solver in flamapy 2.9.0 takes it into account. With `--backend auto` it refuses to analyze the model (`No installed backend can run 'configurations_number' on this model`). With the default backend, and with `sat`, `bdd` or `z3`, it warns that the result is not exact and gives 7, which are the configurations of the tree if `Warehouse` were a normal mandatory feature, without copies.
