from splent_io.splent_feature_notes.repositories import NotesRepository
from splent_io.splent_feature_notes.signals import note_created
from splent_framework.services.BaseService import BaseService


class NotesService(BaseService):
    def __init__(self):
        super().__init__(NotesRepository())

    def create_note(self, user_id, title, body):
        note = self.create(user_id=user_id, title=title, body=body)
        note_created.send(self, note=note)
        return note

    def of_user(self, user_id):
        return self.repository.model.query.filter_by(user_id=user_id).all()
