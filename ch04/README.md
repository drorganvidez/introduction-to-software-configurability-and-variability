# Chapter 4. Feature models

## Lab. Your first model in flamapy IDE

Open https://ide.flamapy.org and paste the model of the task manager, which is in `../models/task-manager.uvl`. Check that the editor accepts it, that it draws the tree and that it counts 288 products. Then make only authentication mandatory. To do that, cut the `Authentication` line together with the three lines that hang from it and paste them after the `Language` block, with the same indentation, so that they end up inside the `mandatory` group. The model goes down to 216 products, because the 72 that have no authentication disappear. If instead you change the word `optional` to `mandatory`, the change affects the whole group, including Notifications and Export, and you get 108. Then add the attribute `{Cost 10}` to OAuth and `{Cost 2}` to UserPassword. The count stays at 216, because no constraint uses those attributes. Finally, download a model from UVLHub and find in it an or group, an alternative group and a cross-tree constraint.

## Models of the chapter

They are all in `../models`.

- `watch.uvl` is the smartwatch in Figure 4.1.
- `plan-cardinality.uvl` is the plan with cardinality `[1..2]`.
- `shop-cardinality.uvl` is the shop with warehouses in Listing 4.3. flamapy 2.9.0 cannot count it, as `../models/README.md` explains.
- `smartwatch-arithmetic.uvl` is the watch with power attributes. Read in `../models/README.md` what happens when you count its products.
- `smartwatch-bounded.uvl` is the same watch with the constraint `Watt <= 12`.
- `task-manager.uvl` is the complete task manager.

The solutions to the exercises, with their models, are in `../solutions/ch04.md` and `../solutions/models`.
