"""Telegram feature. The real delivery is replaced by print."""

TEXTS = {"created": "New task {id}. {title}",
         "completed": "Task {id} done"}


def notify(event, task):
    if event in TEXTS:
        text = TEXTS[event].format(**task.__dict__)
        print(f"[telegram] {text}")


def install(service):
    service.listeners.append(notify)
