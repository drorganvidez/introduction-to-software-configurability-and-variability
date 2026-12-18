"""How long it takes to test every configuration.

Usage: python explosion.py 10 20 30
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

SECONDS_PER_TEST = 1


def en(number, decimals=0):
    """Write the number as in the book, 1,024 and 17.1."""
    text = f"{number:,.{decimals}f}"
    return text


def duration(seconds):
    units = [("years", 365 * 24 * 3600), ("days", 24 * 3600),
             ("hours", 3600), ("minutes", 60)]
    for name, size in units:
        if seconds >= size:
            return f"{en(seconds / size, 1)} {name}"
    return f"{en(seconds)} seconds"


def main(values):
    for n in values:
        total = 2 ** n
        time = duration(total * SECONDS_PER_TEST)
        print(f"{n:>5} options  {en(total):>25} configurations"
              f"  {time}")


if __name__ == "__main__":
    main([int(v) for v in sys.argv[1:]] or [10, 20, 30, 64])
