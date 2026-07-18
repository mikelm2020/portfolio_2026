import reflex as rx

from portfolio_2026.states.portfolio_state import PortfolioState, Project


def project_card(project: Project, project_index: int) -> rx.Component:
    return rx.el.article(
        rx.el.div(
            rx.el.div(
                rx.icon(project["icon"], class_name="h-5 w-5 text-indigo-600"),
                rx.el.span(
                    project["eyebrow"],
                    class_name="text-xs font-bold uppercase tracking-[0.14em] text-indigo-600",
                ),
                class_name="flex items-center gap-2",
            ),
            rx.el.a(
                rx.icon(
                    "arrow-up-right",
                    class_name="h-5 w-5 text-gray-400 transition-transform group-hover:-translate-y-0.5 group-hover:translate-x-0.5 group-hover:text-indigo-600",
                ),
                href=project["href"],
                target="_blank",
                rel="noopener noreferrer",
                aria_label=f"Abrir {project['title']} repositorio en un nuevo tab",
                title=f"Abrir {project['title']} repositorio",
                class_name="rounded-full p-2 transition-colors hover:bg-indigo-50 focus:outline-hidden focus:ring-2 focus:ring-indigo-500",
            ),
            class_name="flex items-center justify-between",
        ),
        rx.el.h3(
            project["title"],
            class_name="mt-7 text-2xl font-semibold tracking-tight text-gray-950",
        ),
        rx.el.p(
            project["description"],
            class_name="mt-3 max-w-md text-sm leading-6 text-gray-600",
        ),
        rx.el.div(
            rx.icon("sparkles", class_name="h-4 w-4 shrink-0 text-indigo-600"),
            rx.el.span(
                project["outcome"],
                class_name="text-sm font-semibold text-gray-700",
            ),
            class_name="mt-6 flex items-center gap-2 rounded-lg bg-indigo-50 px-3 py-2.5",
        ),
        rx.el.div(
            rx.foreach(
                project["stack"],
                lambda tag: rx.el.span(
                    tag,
                    class_name="rounded-full bg-gray-100 px-2.5 py-1 text-xs font-semibold text-gray-600",
                ),
            ),
            class_name="mt-6 flex flex-wrap gap-2",
        ),
        rx.el.button(
            rx.icon("book-open", class_name="h-4 w-4"),
            "Ver detalles del proyecto",
            on_click=lambda: PortfolioState.open_project(project_index),
            aria_label=f"Ver detalles de {project['title']}",
            class_name="mt-7 flex w-fit items-center gap-2 rounded-full bg-indigo-600 px-4 py-2.5 text-sm font-bold text-white transition-colors hover:bg-indigo-700 focus:outline-hidden focus:ring-2 focus:ring-indigo-500",
        ),
        class_name="group flex min-h-[22rem] flex-col rounded-2xl border border-gray-200 bg-white p-5 transition-all hover:-translate-y-1 hover:border-indigo-200 hover:shadow-lg sm:p-6",
    )
