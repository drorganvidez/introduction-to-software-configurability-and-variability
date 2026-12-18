"""ES and EN variants of Language."""

TEXTS = {
    "es": {
        "created": "Tarea {id} creada",
        "done": "Tarea {id} completada",
        "deleted": "Tarea {id} borrada",
        "empty": "No hay tareas",
        "missing": "No existe la tarea {id}",
    },
    "en": {
        "created": "Task {id} created",
        "done": "Task {id} done",
        "deleted": "Task {id} deleted",
        "empty": "No tasks",
        "missing": "Task {id} does not exist",
    },
}


def translator(language):
    texts = TEXTS[language]
    return lambda key, **data: texts[key].format(**data)
