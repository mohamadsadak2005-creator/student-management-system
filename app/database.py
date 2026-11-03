"""Thin SQLite access layer built on top of ``flask.g``.

The application deliberately uses the standard library ``sqlite3`` driver
instead of a heavy ORM: the data model is small, the SQL stays explicit and
the deployment footprint is a single file.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

from flask import current_app, g


def get_db() -> sqlite3.Connection:
    """Return the connection attached to the current application context."""
    if "db" not in g:
        path = current_app.config["DATABASE"]
        if path != ":memory:":
            Path(path).parent.mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(path)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(exception: BaseException | None = None) -> None:
    """Close the connection at the end of the request."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db() -> None:
    """Create the schema from ``app/schema.sql`` (idempotent)."""
    db = get_db()
    with current_app.open_resource("schema.sql") as handle:
        db.executescript(handle.read().decode("utf-8"))
    db.commit()


def ensure_schema() -> None:
    """Create the tables only when the database is empty."""
    db = get_db()
    row = db.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'students'"
    ).fetchone()
    if row is None:
        init_db()


def reset_db() -> None:
    """Drop every table and rebuild the schema (used by the ``reset-db`` CLI)."""
    db = get_db()
    db.executescript(
        "DROP TABLE IF EXISTS grades;"
        "DROP TABLE IF EXISTS courses;"
        "DROP TABLE IF EXISTS students;"
    )
    db.commit()
    init_db()
