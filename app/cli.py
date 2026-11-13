"""Custom Flask CLI commands (``flask --app run init-db`` ...)."""

from __future__ import annotations

import click

from .database import init_db, reset_db


def register_commands(app) -> None:
    @app.cli.command("init-db")
    def init_db_command() -> None:
        """Create the database tables if they do not exist."""
        init_db()
        click.echo("Database initialised.")

    @app.cli.command("reset-db")
    def reset_db_command() -> None:
        """Drop everything and recreate an empty database."""
        reset_db()
        click.echo("Database reset.")

    @app.cli.command("seed")
    def seed_command() -> None:
        """Load the demonstration dataset (Sprint 1 + Sprint 2 deliverables)."""
        from .seed_data import seed_database

        inserted = seed_database()
        click.echo(
            f"Seed complete: {inserted['students']} students, "
            f"{inserted['courses']} courses, {inserted['grades']} grades."
        )

    @app.cli.command("stats")
    def stats_command() -> None:
        """Print the main indicators of the application."""
        from .services import analytics, courses, grades, students

        click.echo(f"Students : {students.count_students()}")
        click.echo(f"Courses  : {courses.count_courses()}")
        click.echo(f"Grades   : {grades.count_grades()}")
        click.echo(f"Average  : {analytics.global_average()}")
        click.echo(f"Pass rate: {analytics.pass_rate()} %")
