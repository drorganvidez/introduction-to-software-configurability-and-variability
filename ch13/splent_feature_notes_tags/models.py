from splent_framework.db import db


class NotesTagsMixin:
    tags = db.Column(db.String(500), nullable=True, default="")

    def tag_list(self):
        return [t.strip() for t in (self.tags or "").split(",") if t.strip()]
