class NotesServiceWithTags:
    def create_note(self, user_id, title, body, tags=""):
        note = super().create_note(user_id, title, body)
        note.tags = tags
        self.repository.session.commit()
        return note
