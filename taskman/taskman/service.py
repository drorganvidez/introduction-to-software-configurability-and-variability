from .model import Task


class TaskService:
    def __init__(self, repo):
        self.repo = repo

    def create(self, title):
        task = Task(self.repo.next_id(), title)
        self.repo.save(task)
        return task

    def complete(self, id):
        task = self._find(id)
        task.done = True
        self.repo.save(task)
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
