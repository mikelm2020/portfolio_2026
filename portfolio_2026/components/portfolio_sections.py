import reflex as rx

from portfolio_2026.components.project_card import project_card
from portfolio_2026.components.social_links import social_links
from portfolio_2026.states.portfolio_state import PortfolioState


def portfolio_header() -> rx.Component:
    return rx.el.header(
        rx.el.a(
            rx.el.div(
                rx.el.div(
                    rx.icon("terminal", class_name="h-4 w-4 text-white"),
                    class_name="flex h-8 w-8 items-center justify-center rounded-lg bg-indigo-600",
                ),
                rx.el.span(
                    "MALM",
                    class_name="text-sm font-bold tracking-tight text-gray-950",
                ),
                class_name="flex items-center gap-2.5",
            ),
            href="#top",
            aria_label="Miguel Angel Lopez home",
        ),
        rx.el.nav(
            rx.el.a(
                "Trabajo",
                href="#work",
                aria_label="Ver trabajos seleccionados",
                class_name="text-sm font-semibold text-gray-600 transition-colors hover:text-indigo-600",
            ),
            rx.el.a(
                "Acerca de",
                href="#about",
                aria_label="Aprender mas acerca de Miguel Angel Lopez",
                class_name="text-sm font-semibold text-gray-600 transition-colors hover:text-indigo-600",
            ),
            rx.el.a(
                rx.icon("mail", class_name="h-4 w-4"),
                "Contacto",
                href="mailto:miguel.lopezm.dev@gmail.com",
                aria_label="Email Miguel Angel Lopez Monroy",
                class_name="flex items-center gap-2 rounded-full bg-gray-950 px-4 py-2 text-sm font-semibold text-white transition-colors hover:bg-indigo-600",
            ),
            class_name="flex flex-wrap items-center justify-end gap-3 sm:gap-5",
        ),
        class_name="mx-auto flex w-full max-w-6xl flex-wrap items-center justify-between gap-4 px-5 py-5 sm:py-6 lg:px-8",
    )


def hero_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(class_name="h-2 w-2 rounded-full bg-emerald-500"),
                    PortfolioState.availability,
                    class_name="flex w-fit items-center gap-2 rounded-full border border-emerald-200 bg-emerald-50 px-3 py-1.5 text-xs font-bold text-emerald-700",
                ),
                rx.el.h1(
                    "Desarrollador Python que crea cosas útiles para personas reales.",
                    class_name="mt-7 max-w-3xl text-5xl font-semibold leading-[1.05] tracking-[-0.045em] text-gray-950 sm:text-6xl lg:text-7xl",
                ),
                rx.el.p(
                    PortfolioState.intro,
                    class_name="mt-7 max-w-2xl text-lg leading-8 text-gray-600 sm:text-xl",
                ),
                rx.el.div(
                    rx.el.a(
                        "Ver trabajos seleccionados",
                        rx.icon("arrow-down", class_name="h-4 w-4"),
                        href="#work",
                        aria_label="Scroll to selected work",
                        class_name="flex w-full items-center justify-center gap-2 rounded-full bg-indigo-600 px-5 py-3 text-sm font-bold text-white transition-colors hover:bg-indigo-700 sm:w-fit",
                    ),
                    rx.el.a(
                        "Hablemos",
                        rx.icon("mail", class_name="h-4 w-4"),
                        href="mailto:hello@alexmorgan.dev",
                        aria_label="Inicia una conversación por correo electrónico",
                        class_name="flex w-full items-center justify-center gap-2 rounded-full border border-gray-300 bg-white px-5 py-3 text-sm font-bold text-gray-800 transition-colors hover:border-indigo-300 hover:bg-indigo-50 hover:text-indigo-600 sm:w-fit",
                    ),
                    class_name="mt-8 flex flex-wrap gap-3",
                ),
                class_name="lg:col-span-7",
            ),
            rx.el.aside(
                rx.el.div(
                    rx.el.div(
                        rx.el.span(
                            "Actualmente",
                            class_name="text-xs font-bold uppercase tracking-[0.16em] text-gray-500",
                        ),
                        rx.el.span(
                            "Abierto a la colaboración",
                            class_name="mt-2 block text-lg font-semibold text-gray-950",
                        ),
                        class_name="border-b border-gray-200 pb-5",
                    ),
                    rx.el.div(
                        rx.el.span(
                            "Áreas de enfoque",
                            class_name="text-xs font-bold uppercase tracking-[0.16em] text-gray-500",
                        ),
                        rx.el.p(
                            "APIs · automatización · herramientas internas · agentes de IA",
                            class_name="mt-2 text-sm leading-6 text-gray-600",
                        ),
                        class_name="border-b border-gray-200 py-5",
                    ),
                    rx.el.div(
                        rx.el.span(
                            "Ubicación",
                            class_name="text-xs font-bold uppercase tracking-[0.16em] text-gray-500",
                        ),
                        rx.el.p(
                            PortfolioState.location,
                            class_name="mt-2 text-sm leading-6 text-gray-600",
                        ),
                        class_name="pt-5",
                    ),
                    class_name="rounded-2xl border border-gray-200 bg-white p-6",
                ),
                class_name="self-end lg:col-span-4 lg:col-start-9",
            ),
            class_name="grid items-end gap-12 lg:grid-cols-12 lg:gap-8",
        ),
        id="top",
        class_name="mx-auto w-full max-w-6xl px-5 pb-24 pt-16 lg:px-8 lg:pb-32 lg:pt-28",
    )


def project_detail_dialog() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 z-40 bg-gray-950/45 backdrop-blur-xs",
            ),
            rx.radix.primitives.dialog.content(
                rx.el.div(
                    rx.radix.primitives.dialog.title(
                        PortfolioState.selected_project["title"],
                        class_name="text-3xl font-semibold tracking-tight text-gray-950",
                    ),
                    rx.radix.primitives.dialog.close(
                        rx.el.button(
                            rx.icon("x", class_name="h-5 w-5"),
                            aria_label="Cerrar detalles del proyecto",
                            class_name="rounded-full p-2 text-gray-500 transition-colors hover:bg-indigo-50 hover:text-indigo-600",
                        ),
                    ),
                    class_name="flex items-start justify-between gap-4",
                ),
                rx.el.p(
                    PortfolioState.selected_project["eyebrow"],
                    class_name="mt-2 text-xs font-bold uppercase tracking-[0.18em] text-indigo-600",
                ),
                rx.el.div(
                    rx.foreach(
                        PortfolioState.selected_project["details"],
                        lambda detail: rx.el.p(
                            detail,
                            class_name="text-base leading-7 text-gray-600",
                        ),
                    ),
                    class_name="mt-7 flex flex-col gap-4",
                ),
                rx.el.div(
                    rx.icon("target", class_name="h-5 w-5 shrink-0 text-indigo-600"),
                    rx.el.div(
                        rx.el.p(
                            "Resultado",
                            class_name="text-xs font-bold uppercase tracking-[0.16em] text-gray-500",
                        ),
                        rx.el.p(
                            PortfolioState.selected_project["outcome"],
                            class_name="mt-1 text-base font-semibold text-gray-900",
                        ),
                    ),
                    class_name="mt-7 flex items-start gap-3 rounded-xl bg-indigo-50 px-4 py-4",
                ),
                rx.el.div(
                    rx.el.p(
                        "Tecnologías",
                        class_name="text-xs font-bold uppercase tracking-[0.16em] text-gray-500",
                    ),
                    rx.el.div(
                        rx.foreach(
                            PortfolioState.selected_project["stack"],
                            lambda tag: rx.el.span(
                                tag,
                                class_name="rounded-full border border-gray-200 bg-gray-50 px-3 py-1.5 text-xs font-semibold text-gray-700",
                            ),
                        ),
                        class_name="mt-3 flex flex-wrap gap-2",
                    ),
                    class_name="mt-7",
                ),
                rx.el.div(
                    rx.el.a(
                        rx.icon("git_fork", class_name="h-4 w-4"),
                        "Ver repositorio",
                        href=PortfolioState.selected_project["href"],
                        target="_blank",
                        rel="noreferrer",
                        class_name="flex w-fit items-center gap-2 rounded-full bg-gray-950 px-5 py-3 text-sm font-bold text-white transition-colors hover:bg-indigo-600",
                    ),
                    class_name="mt-8 border-t border-gray-200 pt-6",
                ),
                class_name="fixed left-1/2 top-1/2 z-50 max-h-[85vh] w-[calc(100%-2rem)] max-w-2xl -translate-x-1/2 -translate-y-1/2 overflow-y-auto rounded-2xl border border-gray-200 bg-white p-6 sm:p-8",
            ),
        ),
        open=PortfolioState.show_project_dialog,
        on_open_change=PortfolioState.set_project_dialog_open,
    )


def work_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Proyectos seleccionados",
                    class_name="text-xs font-bold uppercase tracking-[0.18em] text-indigo-600",
                ),
                rx.el.h2(
                    "Algunos proyectos que he desarrollado",
                    class_name="mt-3 text-3xl font-semibold tracking-tight text-gray-950 sm:text-4xl",
                ),
                rx.el.p(
                    "Una muestra de productos, sistemas y experimentos creados con esmero.",
                    class_name="mt-3 text-base text-gray-600",
                ),
                class_name="max-w-xl",
            ),
            rx.el.a(
                "Ver GitHub",
                rx.icon("arrow-up-right", class_name="h-4 w-4"),
                href="https://github.com/mikelm2020",
                target="_blank",
                rel="noreferrer",
                class_name="flex w-fit items-center gap-2 text-sm font-bold text-gray-700 transition-colors hover:text-indigo-600",
            ),
            class_name="flex flex-col justify-between gap-5 sm:flex-row sm:items-end",
        ),
        rx.el.div(
            rx.foreach(
                PortfolioState.projects,
                lambda project, index: project_card(project, index),
            ),
            class_name="mt-10 grid gap-5 md:grid-cols-2 lg:grid-cols-3",
        ),
        project_detail_dialog(),
        id="work",
        class_name="mx-auto w-full max-w-6xl border-t border-gray-200 px-5 py-20 lg:px-8 lg:py-24",
    )


def about_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Un poco sobre mí",
                    class_name="text-xs font-bold uppercase tracking-[0.18em] text-indigo-600",
                ),
                rx.el.h2(
                    "Ingeniería práctica, con un enfoque humano.",
                    class_name="mt-3 text-3xl font-semibold tracking-tight text-gray-950 sm:text-4xl",
                ),
            ),
            rx.el.p(
                "Soy Miguel Angel, un desarrollador Python de nivel intermedio al que le gusta trabajar en la intersección entre la claridad del producto y la fiabilidad de los sistemas. Me importan las API limpias, una experiencia de desarrollo agradable y lanzar mejoras que la gente pueda percibir en su trabajo diario.",
                class_name="max-w-2xl text-base leading-7 text-gray-600",
            ),
            class_name="grid gap-8 md:grid-cols-2 md:items-start",
        ),
        id="about",
        class_name="mx-auto w-full max-w-6xl border-t border-gray-200 px-5 py-20 lg:px-8",
    )


def portfolio_footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "¿Tienes algún problema complejo que resolver?",
                    class_name="text-2xl font-semibold tracking-tight text-gray-950 sm:text-3xl",
                ),
                rx.el.p(
                    "Me encantaría saber qué estás construyendo.",
                    class_name="mt-2 max-w-md text-sm leading-6 text-gray-600",
                ),
            ),
            rx.el.div(
                rx.el.a(
                    rx.icon("mail", class_name="h-4 w-4"),
                    "Envíame un correo electrónico.",
                    href="mailto:miguel.lopezm.dev@gmail.com",
                    aria_label="Email Miguel Angel Lopez en miguel.lopezm.dev@gmail.com",
                    class_name="flex w-full items-center justify-center gap-2 rounded-full bg-indigo-600 px-5 py-3 text-sm font-bold text-white transition-colors hover:bg-indigo-700 sm:w-fit",
                ),
                social_links(),
                class_name="flex flex-col gap-3 sm:flex-row sm:items-center",
            ),
            class_name="flex flex-col gap-7 md:flex-row md:items-center md:justify-between",
        ),
        rx.el.div(
            rx.el.span("© 2026 Miguel Angel López Monroy"),
            rx.el.span("Creado con Python, curiosidad y buen café."),
            class_name="mt-14 flex flex-col gap-2 border-t border-gray-200 pt-6 text-xs font-medium text-gray-500 sm:flex-row sm:justify-between",
        ),
        class_name="mx-auto w-full max-w-6xl border-t border-gray-200 px-5 pb-10 pt-16 lg:px-8",
    )
