import os

from flask import redirect, render_template, request, url_for
from flask_login import current_user
from splent_io.splent_feature_auth.decorators import login_required
from splent_io.splent_feature_notes import notes_bp
from splent_framework.services.service_locator import service_proxy

notes_service = service_proxy("NotesService")

# The form's own fields. The rest arrive through the extension point
# notes.create.form_extra and go to the service without inspection.
FORM_BASE_FIELDS = {"csrf_token", "title", "body"}


@notes_bp.route("/notes/", methods=["GET"])
@login_required
def index():
    size = int(os.getenv("NOTES_PAGE_SIZE", "20"))
    notes = notes_service.of_user(current_user.id)[:size]
    return render_template("notes/index.html", notes=notes)


@notes_bp.route("/notes/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        extra = {k: v for k, v in request.form.items() if k not in FORM_BASE_FIELDS}
        notes_service.create_note(current_user.id, request.form["title"], request.form.get("body", ""), **extra)
        return redirect(url_for("notes.index"))
    return render_template("notes/create.html")
