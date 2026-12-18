from splent_io.splent_feature_notes.models import Notes
from splent_framework.repositories.BaseRepository import BaseRepository


class NotesRepository(BaseRepository):
    def __init__(self):
        super().__init__(Notes)
