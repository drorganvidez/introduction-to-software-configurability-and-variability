"""Minimal interactive configurator on top of flamapy.

After each decision it propagates the consequences. A feature is
forced if it cannot be left out and forbidden if it cannot be in.

Interactive use:  python configurator.py
Scripted use:     python configurator.py +Web -OAuth +Telegram

+Feature selects a feature and -Feature rejects it. A name with
no sign is taken as +Feature.
"""
import sys

from common import load

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

fm = load()
names = sorted(fm.feature_inclusion_probability())


def possible(partial, f, value):
    trial = dict(partial, **{f: value})
    return fm.satisfiable_configuration(trial, full_configuration=False)


def propagate(decisions):
    """Return the features deduced by the solver."""
    deduced = {}
    for f in names:
        if f in decisions:
            continue
        can_be_in = possible(decisions, f, True)
        can_be_out = possible(decisions, f, False)
        if not can_be_out:
            deduced[f] = True
        elif not can_be_in:
            deduced[f] = False
    return deduced


def report(decisions):
    ded = propagate(decisions)
    remaining = len(fm.filter(dict(decisions)))
    print(f"  compatible products {remaining}")
    print("  forced   ", ", ".join(f for f, v in ded.items() if v))
    print("  forbidden", ", ".join(f for f, v in ded.items()
                                   if not v))


def apply(decisions, command):
    value = not command.startswith("-")
    f = command.lstrip("+-")
    if f not in names:
        print(f"  {f} is not in the model. Type +Feature or -Feature"
              " with the exact name, for example +Web")
    elif not possible(decisions, f, value):
        conflict = fm.configuration_conflict(
            dict(decisions, **{f: value}))
        print(f"  impossible, it conflicts with {conflict}")
    else:
        decisions[f] = value


decisions = {}
commands = sys.argv[1:]
print("no decisions")
report(decisions)
while True:
    if commands:
        command = commands.pop(0)
    elif len(sys.argv) > 1:
        break
    else:
        try:
            command = input("+Feature, -Feature or end > ").strip()
        except EOFError:
            print()
            break
    if command in ("", "end"):
        break
    print(command)
    apply(decisions, command)
    report(decisions)
