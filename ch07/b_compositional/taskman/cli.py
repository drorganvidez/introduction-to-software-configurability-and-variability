import argparse
import sys

from . import config, features, language, persistence
from .service import TaskService


def build_parser():
    p = argparse.ArgumentParser(prog="taskman")
    p.add_argument("--persistence")
    p.add_argument("--path")
    p.add_argument("--language")
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("add").add_argument("title")
    sub.add_parser("list")
    sub.add_parser("done").add_argument("id", type=int)
    sub.add_parser("delete").add_argument("id", type=int)
    return p


def main(argv=None):
    a = build_parser().parse_args(argv)
    try:
        conf = config.load(args={"persistence": a.persistence,
                                 "path": a.path, "language": a.language})
    except ValueError as e:
        print(f"configuration error. {e}", file=sys.stderr)
        return 2
    t = language.translator(conf["language"])
    repo = persistence.create(conf["persistence"], conf["path"])
    service = TaskService(repo)
    try:
        features.install_all(service, conf)
    except ValueError as e:
        print(f"configuration error. {e}", file=sys.stderr)
        return 2
    try:
        if a.command == "add":
            print(t("created", id=service.create(a.title).id))
        elif a.command == "done":
            print(t("done", id=service.complete(a.id).id))
        elif a.command == "delete":
            print(t("deleted", id=service.delete(a.id).id))
        else:
            tasks = service.list_tasks()
            for x in tasks:
                print(f"[{'x' if x.done else ' '}] {x.id} {x.title}")
            if not tasks:
                print(t("empty"))
    except KeyError as e:
        print(t("missing", id=e.args[0]), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
