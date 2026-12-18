# Chapter 7. Implementation mechanisms

## Lab. Implement the notifications in three ways

Start from a copy of the `taskman` folder and add the notifications by email
and by Telegram in three ways.

1. **Annotative.** Mark the code of each channel with
   `# #if Email` ... `# #endif` blocks and derive the four products with
   `preproc.py`.
2. **Compositional.** Add an event mechanism to the core and write
   each channel as a module that registers itself. Derive with
   `compose.py`.
3. **Parameters and dependency injection.** Make the service receive
   the notifiers as a parameter and let the configuration decide which
   ones are created.

All three must respect the constraint `Notifications => !Memory`
of the model. When you finish, measure your versions with `measure.py` and
compare them with the figures in the chapter.

The folders `a_annotative`, `b_compositional` and `c_injection` are the
solutions. In all of them the real delivery has been replaced by `print`.

## How to run it

This chapter has no installation of its own. Use the `.venv` environment at
the root of the companion material, created with
`pip install -r requirements.txt` as the root `README.md` explains. The
following commands start in this folder, `ch07`, and return to it at the end
of each block. The first block works in any terminal.

```
cd a_annotative
python preproc.py taskman product/taskman Telegram
cd product
python -m taskman add "water the plants"
cd ../..

cd b_compositional
python compose.py product Email
cd product
python -m taskman add "water"
cd ../..
```

The version with parameters reads the channels from an environment variable,
which is set differently in each terminal. In Bash, Git Bash, Linux or macOS:

```
cd c_injection
TASKMAN_NOTIFICATIONS=email,telegram python -m taskman add "water"
cd ..
```

In PowerShell:

```
cd c_injection
$env:TASKMAN_NOTIFICATIONS = "email,telegram"
python -m taskman add "water"
Remove-Item Env:TASKMAN_NOTIFICATIONS
cd ..
```

To finish, in any terminal:

```
python measure.py
```

`preproc.py` and `compose.py` check the names against
`../models/task-manager.uvl` and refuse to derive if any of them is not a
feature of the model, for example `telegram` in lowercase. In
`c_injection` the channels can also be set in a `taskman.toml`, as a
list (`notifications = ["email", "telegram"]`) or as comma-separated
text (`notifications = "email,telegram"`).

### Expected output

```
[telegram] New task 1. water the plants
Task 1 created
[email] New task 1. water
Task 1 created
[email] New task 1. water
[telegram] New task 1. water
Task 1 created
```

and then the `measure.py` table that appears in the chapter. If you repeat
the commands, the task number grows, because each product saves its tasks in
a `tasks.json` in its folder.

## Tests

```
python -m pytest tests
```

The tests derive the four products of each version, check which
channels notify, and verify that the three versions reject in-memory
persistence with the same message and that misspelled names are rejected.
