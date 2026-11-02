"""Application factory for the Student Management System."""

from __future__ import annotations

import os
import re
from datetime import date, datetime

from flask import Flask, render_template, request, url_for
from markupsafe import Markup, escape

from .database import close_db, ensure_schema
from .routes import register_blueprints


def create_app(config_object: str = "development", overrides: dict | None = None) -> Flask:
    """Build and configure a Flask application instance."""
    app = Flask(__name__, instance_relative_config=True)

    from config import get_config

    app.config.from_object(get_config(config_object))
    if overrides:
        app.config.update(overrides)
    os.makedirs(app.instance_path, exist_ok=True)

    register_blueprints(app)
    register_cli(app)
    register_template_helpers(app)
    register_error_handlers(app)
    register_security_headers(app)

    app.teardown_appcontext(close_db)

    with app.app_context():
        ensure_schema()

    return app


def register_cli(app: Flask) -> None:
    from .cli import register_commands

    register_commands(app)


def register_template_helpers(app: Flask) -> None:
    @app.template_filter("score_class")
    def score_class(score):
        if score is None:
            return "muted"
        if score >= 16:
            return "excellent"
        if score >= 14:
            return "good"
        if score >= 10:
            return "pass"
        return "fail"

    @app.template_filter("fr_date")
    def fr_date(value):
        if not value:
            return "—"
        if isinstance(value, (date, datetime)):
            return value.strftime("%d/%m/%Y")
        text = str(value)[:10]
        try:
            return datetime.strptime(text, "%Y-%m-%d").strftime("%d/%m/%Y")
        except ValueError:
            return value

    @app.template_filter("score")
    def format_score(value):
        if value is None:
            return "—"
        return f"{value:.2f}".rstrip("0").rstrip(".")

    @app.template_filter("initials")
    def initials(row):
        first = row["first_name"][:1] if row["first_name"] else ""
        last = row["last_name"][:1] if row["last_name"] else ""
        return (first + last).upper() or "?"

    @app.template_filter("highlight")
    def highlight(text, query):
        """Wrap the searched fragment in <mark> (input is escaped first)."""
        if not text or not query:
            return text
        haystack = str(escape(text))
        needle = re.escape(str(escape(query)))
        return Markup(re.sub(f"({needle})", r"<mark>\1</mark>", haystack, flags=re.IGNORECASE))

    @app.context_processor
    def inject_globals():
        return {
            "app_name": app.config["APP_NAME"],
            "app_version": app.config["APP_VERSION"],
            "university": app.config["UNIVERSITY"],
            "module": app.config["MODULE"],
            "current_year": date.today().year,
            # Progressively registered endpoints: templates can hide links to
            # features that are not delivered yet (used by the sprint previews).
            "view_endpoints": set(app.view_functions),
            "palette_commands": _palette_commands(app),
        }


def _palette_commands(app: Flask) -> list[dict]:
    """Navigation commands exposed to the Ctrl+K palette (only live endpoints)."""
    commands: list[dict] = []

    def add(label, endpoint, hint, icon, keywords, **values):
        if endpoint in app.view_functions:
            commands.append(
                {
                    "label": label,
                    "hint": hint,
                    "icon": icon,
                    "href": url_for(endpoint, **values),
                    "keywords": keywords,
                }
            )

    add("Dashboard", "main.dashboard", "Overview and indicators", "home", "home kpi stats")
    add("Students", "students.index", "Student registry", "users", "students registry list")
    add("Courses", "courses.index", "Course catalogue", "book", "courses catalogue")
    add("Grades", "grades.index", "All recorded marks", "award", "grades marks results")
    add("Global search", "search.results", "Search students and courses", "search", "find lookup")
    add("Register a student", "students.create", "Open the registration form", "user-plus", "new add student")
    add("Record a grade", "grades.create", "Open the grade form", "plus", "new add grade mark")
    add("New course", "courses.create", "Add a course to the catalogue", "book-plus", "new add course")
    add("Statistics API", "api.stats", "Open the JSON statistics endpoint", "code", "api json stats")
    return commands


def register_error_handlers(app: Flask) -> None:
    @app.errorhandler(404)
    def not_found(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(error):  # pragma: no cover - safety net
        return render_template("errors/500.html"), 500


def register_security_headers(app: Flask) -> None:
    @app.after_request
    def set_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("Referrer-Policy", "same-origin")
        if request.path == "/static/sw.js":
            # The offline shell lives under /static but must control the whole app.
            response.headers["Service-Worker-Allowed"] = "/"
        return response
