"""Blueprint registration."""

from flask import Flask

from . import api, courses, export, grades, main, search, students

BLUEPRINTS = (main.bp, students.bp, courses.bp, grades.bp, search.bp, api.bp, export.bp)


def register_blueprints(app: Flask) -> None:
    for blueprint in BLUEPRINTS:
        app.register_blueprint(blueprint)
