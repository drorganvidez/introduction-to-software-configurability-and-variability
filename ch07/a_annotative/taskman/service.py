from .model import Task
# #if Email
from .notifications import notify_email
# #endif
# #if Telegram
from .notifications import notify_telegram
# #endif


class TaskService:
    def __init__(self, repo):
        self.repo = repo

    def create(self, title):
        task = Task(self.repo.next_id(), title)
        self.repo.save(task)
        # #if Email
        notify_email(f"New task {task.id}. {title}")
        # #endif
        # #if Telegram
        notify_telegram(f"New task {task.id}. {title}")
        # #endif
        return task

    def complete(self, id):
        task = self._find(id)
        task.done = True
        self.repo.save(task)
        # #if Email
        notify_email(f"Task {id} done")
        # #endif
        # #if Telegram
        notify_telegram(f"Task {id} done")
        # #endif
        return task

    def delete(self, id):
        task = self._find(id)
        self.repo.delete(id)
        return task

    def list_tasks(self):
        return self.repo.all()

    def _find(self, id):
        for task in self.repo.all():
            if task.id == id:
                return task
        raise KeyError(id)
