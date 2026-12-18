import argparse
import os
import sys

from . import config, language, persistence
from .flags import Flags
from .plugins import Plugins, available
from .service import TaskService


def build_parser():
    p = argparse.ArgumentParser(prog="taskman")
    p.add_argument("--persistence")
    p.add_argument("--path")
    p.add_argument("--language")
    # The user is given by whoever runs the command, so anyone can
    # pretend to be someone else. That is enough to try the flags, but
    # a real permission flag needs the authenticated user.
    p.add_argument("--user", default=os.environ.get("USER")
                   or os.environ.get("USERNAME"))
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("add").add_argument("title")
    sub.add_parser("list")
    sub.add_parser("done").add_argument("id", type=int)
    sub.add_parser("delete").add_argument("id", type=int)
    sub.add_parser("plugins")
    sub.add_parser("enable").add_argument("name")
    sub.add_parser("disable").add_argument("name")
    e = sub.add_parser("export")
    e.add_argument("name")
    e.add_argument("target")
    sub.add_parser("flags")
    return p


def main(argv=None):
    a = build_parser().parse_args(argv)
    try:
        conf = config.load(args={"persistence": a.persistence,
                                 "path": a.path, "language": a.language})
        flags = Flags()
    except ValueError as e:
        print(f"configuration error. {e}", file=sys.stderr)
        return 2
    t = language.translator(conf["language"])
    if flags.enabled("read_only") and a.command in (
            "add", "done", "delete"):
        print("read-only mode is on", file=sys.stderr)
        return 2
    repo = persistence.create(conf["persistence"], conf["path"])
    service = TaskService(repo)
    plugins = Plugins()
    for name in plugins.missing:
        print(f"warning. the plugin {name} is listed as enabled but is not "
              "installed and is ignored. Remove it with "
              f"python -m taskman disable {name}", file=sys.stderr)
    try:
        if a.command == "add":
            print(t("created", id=service.create(a.title).id))
        elif a.command == "done":
            print(t("done", id=service.complete(a.id).id))
        elif a.command == "delete":
            print(t("deleted", id=service.delete(a.id).id))
        elif a.command == "plugins":
            for name in sorted(available()):
                mark = "*" if name in plugins.enabled else " "
                print(f"{mark} {name}")
        elif a.command == "enable":
            plugins.enable(a.name)
        elif a.command == "disable":
            plugins.disable(a.name)
        elif a.command == "export":
            flag = f"export_{a.name}"
            if not flags.enabled(flag, a.user, default=True):
                print(f"{a.name} is not yet available to "
                      f"{a.user}", file=sys.stderr)
                return 2
            plugins.export(a.name, service.list_tasks(), a.target)
        elif a.command == "flags":
            for name in flags.expired():
                day = flags.flags[name]["expires"]
                print(f"{name} expired on {day}, delete it")
        else:
            tasks = service.list_tasks()
            if flags.enabled("sort_by_title", a.user):
                tasks.sort(key=lambda x: x.title)
            for x in tasks:
                print(f"[{'x' if x.done else ' '}] {x.id} {x.title}")
            if not tasks:
                print(t("empty"))
    except KeyError as e:
        print(t("missing", id=e.args[0]), file=sys.stderr)
        return 1
    except LookupError as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
