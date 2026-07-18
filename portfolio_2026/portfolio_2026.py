import reflex as rx

from portfolio_2026.components.portfolio_sections import (
    about_section,
    hero_section,
    portfolio_footer,
    portfolio_header,
    work_section,
)


def index() -> rx.Component:
    return rx.el.main(
        portfolio_header(),
        hero_section(),
        work_section(),
        about_section(),
        portfolio_footer(),
        class_name="min-h-screen bg-gray-50 font-['Inter'] text-gray-900",
    )


app = rx.App(
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(
            rel="preconnect",
            href="https://fonts.gstatic.com",
            cross_origin="",
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")
