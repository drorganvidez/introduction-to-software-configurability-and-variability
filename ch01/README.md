# Chapter 1. Why software varies

## Lab. Count the options of a program you use every day

Choose `git`, VS Code, Firefox or your shell and find out where it documents its options. In `git` all you need is `git help --config`, which lists the names of its configuration variables, in Firefox `about:config`, in VS Code the command `Preferences: Open Default Settings (JSON)` and in Bash `shopt` and `set -o`. Count roughly how many there are and classify them as Boolean, numeric or text. Then look for two options where one depends on the other, that is, where one only has an effect if the other is enabled.

That dependency between two options is a constraint.

## Files

`explosion.py` works out how many configurations a program with n independent Boolean options has and how long it would take to test them at one second each. Exercise E1.3 uses it.

```
python explosion.py 10 20 30
```

It should print this.

```
   10 options                      1,024 configurations  17.1 minutes
   20 options                  1,048,576 configurations  12.1 days
   30 options              1,073,741,824 configurations  34.0 years
```

The solutions to the exercises and the lab are in `../solutions/ch01.md`.
