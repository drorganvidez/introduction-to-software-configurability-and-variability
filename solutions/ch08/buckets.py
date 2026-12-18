"""Exercise E8.2. Distribution of a thousand users among buckets."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

sys.path.insert(0, str(Path(__file__).parents[2] / "ch08"))
from taskman.flags import bucket  # noqa: E402

USERS = [f"user{i}" for i in range(1000)]


def with_flag(percentage, name="export_pdf"):
    return {u for u in USERS if bucket(name, u) < percentage}


if __name__ == "__main__":
    a, b = with_flag(20), with_flag(50)
    print(f"20%: {len(a)} users, 50%: {len(b)} users")
    print("everyone in the 20% is still in the 50%:", a <= b)
