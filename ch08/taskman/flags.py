"""Feature flags read from a JSON file.

Each flag has a type (release, experiment, ops or
permission), a state and, if it is temporary, an expiry date.
A gradual rollout enables the flag for a stable percentage
of users, computed with a hash of the user.
If the file is missing, the task manager does not start. Assuming
there are no flags would turn on everything queried with default=True
and turn off switches such as read_only.
"""
import json
import zlib
from datetime import date
from pathlib import Path

TYPES = {"release", "experiment", "ops", "permission"}


def bucket(name, user):
    """Number from 0 to 99, always the same for a user."""
    return zlib.crc32(f"{name}:{user}".encode()) % 100


class Flags:
    def __init__(self, filename="flags.json"):
        path = Path(filename)
        if not path.exists():
            raise ValueError(f"{path.resolve()} does not exist. Without "
                             "that file there is no way to know which flags "
                             "are enabled and the task manager does not start")
        try:
            self.flags = json.loads(path.read_text("utf-8"))
        except json.JSONDecodeError as e:
            raise ValueError(f"{path} is not valid JSON ({e})") from None
        for name, f in self.flags.items():
            if f.get("type") not in TYPES:
                raise ValueError(f"invalid type in the flag {name}")

    def enabled(self, name, user=None, default=False):
        f = self.flags.get(name)
        if f is None:
            return default
        if not f.get("enabled", False):
            return False
        if "users" in f:
            return user in f["users"]
        if "percentage" in f and user is None:
            return False
        if "percentage" in f:
            return bucket(name, user) < f["percentage"]
        return True

    def expired(self, today=None):
        today = today or date.today()
        return sorted(n for n, f in self.flags.items()
                      if "expires" in f
                      and date.fromisoformat(f["expires"]) < today)
