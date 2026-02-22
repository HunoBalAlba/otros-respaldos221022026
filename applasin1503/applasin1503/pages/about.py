"""The about page of the app."""

from .. import styles
from ..templates import template

import reflex as rx


from ..views.navbar_user import navbar_lasin
@template(route="/about", title="About")
def about() -> rx.Component:
    """The about page.

    Returns:
        The UI for the about page.
    """
    with open("README.md", encoding="utf-8") as readme:
        content = readme.read()
    return rx.vstack(
        navbar_lasin(),
        rx.markdown(content, component_map=styles.markdown_style)
    )
