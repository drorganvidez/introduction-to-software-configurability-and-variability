from splent_framework.hooks.template_hooks import register_template_hook


def tags_form_field():
    return '<input name="tags" placeholder="tags">'


register_template_hook("notes.create.form_extra", tags_form_field)
