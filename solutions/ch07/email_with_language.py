"""Exercise E7.3. Email feature that respects the language.

It replaces features/email.py. In features/__init__.py
the call becomes module.install(service, conf).
"""

TEXTS = {
    "es": {"created": "Nueva tarea {id}. {title}",
           "completed": "Tarea {id} completada"},
    "en": {"created": "New task {id}. {title}",
           "completed": "Task {id} done"},
}


def install(service, conf):
    texts = TEXTS[conf["language"]]

    def notify(event, task):
        if event in texts:
            text = texts[event].format(**task.__dict__)
            print(f"[email] {text}")

    service.listeners.append(notify)
