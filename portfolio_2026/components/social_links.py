import reflex as rx

from portfolio_2026.states.portfolio_state import PortfolioState, SocialLink


def social_link(item: SocialLink) -> rx.Component:
    return rx.el.a(
        rx.icon(item["icon"], class_name="h-4 w-4 text-indigo-600"),
        rx.el.span(item["label"], class_name="text-sm font-semibold text-gray-800"),
        rx.el.span(
            item["handle"],
            class_name="hidden text-xs font-medium text-gray-500 sm:inline",
        ),
        href=item["href"],
        target="_blank",
        rel="noopener noreferrer",
        aria_label=f"Abrir {item['label']} perfil {item['handle']} en un nuevo tab",
        title=f"Abrir {item['label']} {item['handle']}",
        class_name="group flex items-center gap-2 rounded-full border border-gray-200 bg-white px-3.5 py-2.5 transition-colors hover:border-indigo-300 hover:bg-indigo-50 focus:outline-hidden focus:ring-2 focus:ring-indigo-500 sm:px-4",
    )


def social_links() -> rx.Component:
    return rx.el.div(
        rx.foreach(PortfolioState.socials, social_link),
        class_name="flex flex-wrap items-center gap-2.5",
    )
