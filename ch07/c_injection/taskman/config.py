"""Reads the configuration in layers.

Each layer overrides the previous one. Default values, the
taskman.toml file, TASKMAN_* environment variables and arguments.
"""
import os
import tomllib
from pathlib import Path

DEFAULTS = {"persistence": "json", "path": None, "language": "en",
            "notifications": []}
VALID = {"persistence": {"memory", "json", "sqlite"},
         "language": {"es", "en"}}


def load(filename="taskman.toml", env=None, args=None):
    conf = dict(DEFAULTS)
    path = Path(filename)
    if path.exists():
        data = tomllib.loads(path.read_text("utf-8"))
        unknown = sorted(set(data) - set(DEFAULTS))
        if unknown:
            raise ValueError(f"{path} does not accept the key "
                             f"{unknown[0]!r} "
                             f"({', '.join(sorted(DEFAULTS))})")
        conf.update(data)
    env = os.environ if env is None else env
    for key in DEFAULTS:
        value = env.get("TASKMAN_" + key.upper())
        if value:
            conf[key] = value
    for key, value in (args or {}).items():
        if value is not None:
            conf[key] = value
    for key, allowed in VALID.items():
        if conf[key] not in allowed:
            options = ", ".join(sorted(allowed))
            raise ValueError(f"{key} does not accept {conf[key]!r} "
                             f"({options})")
    conf["notifications"] = channels(conf["notifications"])
    for channel in conf["notifications"]:
        if channel not in {"email", "telegram"}:
            raise ValueError(f"notifications does not accept {channel!r} "
                             "(email, telegram)")
    if conf["notifications"] and conf["persistence"] == "memory":
        raise ValueError("notifications need to be saved to disk")
    return conf


def channels(value):
    """Accepts ["email", "telegram"] or "email,telegram"."""
    if isinstance(value, str):
        value = value.split(",")
    if not isinstance(value, list) or not all(
            isinstance(c, str) for c in value):
        raise ValueError("notifications must be a list of channels, "
                         'such as ["email", "telegram"]')
    return [c.strip() for c in value if c.strip()]
