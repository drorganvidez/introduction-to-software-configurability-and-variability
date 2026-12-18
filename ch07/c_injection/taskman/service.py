from .model import Task


class TaskService:
    def __init__(self, repo, notifiers=()):
        self.repo = repo
        self.notifiers = list(notifiers)

    def create(self, title):
        task = Task(self.repo.next_id(), title)
        self.repo.save(task)
        self._notify(f"New task {task.id}. {title}")
        return task

    def complete(self, id):
        task = self._find(id)
        task.done = True
        self.repo.save(task)
        self._notify(f"Task {id} done")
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

    def _notify(self, text):
        for notifier in self.notifiers:
            notifier.send(text)
