from flask import render_template
from splent_framework.hooks.template_hooks import register_template_hook


def notes_sidebar_item():
    return render_template("hooks/sidebar_notes.html")


register_template_hook("layout.sidebar.authenticated.items", notes_sidebar_item)
