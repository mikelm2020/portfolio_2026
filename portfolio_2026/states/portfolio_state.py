from typing import TypedDict

import reflex as rx


class SocialLink(TypedDict):
    label: str
    handle: str
    href: str
    icon: str


class Project(TypedDict):
    title: str
    eyebrow: str
    description: str
    details: list[str]
    outcome: str
    stack: list[str]
    href: str
    accent: str
    icon: str


class PortfolioState(rx.State):
    profile_name: str = "Miguel Angel Lopez"
    selected_project: Project = {
        "title": "API el Buen Conejo (DRF)",
        "eyebrow": "Api",
        "description": "API para la próxima Plataforma de control de granjas de conejos en México.",
        "details": [
            "SignalDesk brings customer conversations, operational alerts, and ownership rules into one focused workspace.",
            "The system uses configurable routing logic to send each signal to the right team while preserving a searchable history for follow-through.",
            "I designed the workflow around fast scanning: clear priority cues, useful context at a glance, and small actions that keep queues moving.",
        ],
        "outcome": "Reduced manual triage time by 40%",
        "stack": ["Python", "FastAPI", "PostgreSQL", "Redis"],
        "href": "https://github.com/your-username/signald​​esk",
        "accent": "indigo",
        "icon": "activity",
    }
    show_project_dialog: bool = False
    profile_role: str = "Python Developer · API Builder · Automation Thinker"
    location: str = "Based in Austin, TX · Open to remote"
    intro: str = "I build thoughtful Python products that turn complex workflows into clear, dependable experiences."
    availability: str = "Available for select projects"
    socials: list[SocialLink] = [
        {
            "label": "GitHub",
            "handle": "@alexmorgan",
            "href": "https://github.com/your-username",
            "icon": "github",
        },
        {
            "label": "LinkedIn",
            "handle": "/in/alexmorgan",
            "href": "https://www.linkedin.com/in/your-username",
            "icon": "linkedin",
        },
        {
            "label": "X",
            "handle": "@alexbuilds",
            "href": "https://x.com/your-username",
            "icon": "twitter",
        },
        {
            "label": "Email",
            "handle": "hello@alexmorgan.dev",
            "href": "mailto:hello@alexmorgan.dev",
            "icon": "mail",
        },
    ]
    projects: list[Project] = [
        {
            "title": "API el Buen Conejo (DRF)",
            "eyebrow": "Api",
            "description": "API para la próxima Plataforma de control de granjas de conejos en México.",
            "details": [
                "Diseño de endpoint RESTful siguiendo los estándares de la industria.",
                "Sistema de permisos y autenticación basado en tokens.",
                "Validación integral de datos y manejo de errores.",
                "Activación de la cuenta de usuario mediante envío de correo.",
                "Documentación API detallada usando Swagger/OpenAPI",
            ],
            "outcome": "Plataforma sencilla para granjeros",
            "stack": ["Python", "DRF", "PostgreSQL", "Docker"],
            "href": "https://github.com/el-buen-conejo/elbuenconejo-backend",
            "accent": "indigo",
            "icon": "activity",
        },
        {
            "title": "Atlas ETL",
            "eyebrow": "Data automation",
            "description": "A resilient ingestion toolkit that turns messy partner exports into trustworthy, observable datasets for decision makers.",
            "details": [
                "Atlas ETL standardizes inconsistent partner files through typed transforms, validation checkpoints, and repeatable loading jobs.",
                "Each pipeline emits useful run metadata so a failed import is easy to diagnose instead of becoming a manual spreadsheet investigation.",
                "The toolkit gives analysts clean, documented tables without hiding the source data or the decisions made during transformation.",
            ],
            "outcome": "Saved 12+ hours of weekly reporting work",
            "stack": ["Python", "Pandas", "Docker", "GitHub Actions"],
            "href": "https://github.com/your-username/atlas-etl",
            "accent": "violet",
            "icon": "database-zap",
        },
        {
            "title": "PocketOps",
            "eyebrow": "Internal tooling",
            "description": "A lightweight deployment companion that gives small engineering teams safer releases and a clearer view of service health.",
            "details": [
                "PocketOps gives small teams a shared release checklist, environment overview, and a lightweight record of what changed.",
                "Health checks and rollback notes live beside deployment context, helping engineers make safer decisions during high-pressure releases.",
                "The interface stays deliberately small so it complements existing cloud tooling instead of requiring a second operations platform.",
            ],
            "outcome": "Cut release coordination from days to hours",
            "stack": ["Django", "HTMX", "AWS", "Pytest"],
            "href": "https://github.com/your-username/pocketops",
            "accent": "sky",
            "icon": "rocket",
        },
    ]

    @rx.event
    def open_project(self, project_index: int):
        if 0 <= project_index < len(self.projects):
            self.selected_project = self.projects[project_index]
            self.show_project_dialog = True

    @rx.event
    def close_project(self):
        self.show_project_dialog = False

    @rx.event
    def set_project_dialog_open(self, is_open: bool):
        self.show_project_dialog = is_open
