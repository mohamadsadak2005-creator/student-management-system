"""Shared pytest fixtures.

The suite runs against a throw-away SQLite file created for every test so the
developer database (``instance/sms.sqlite3``) is never modified.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app import create_app  # noqa: E402


@pytest.fixture()
def app(tmp_path, monkeypatch):
    monkeypatch.setenv("TEST_DATABASE_PATH", str(tmp_path / "test.sqlite3"))
    application = create_app(
        "testing", overrides={"DATABASE": str(tmp_path / "test.sqlite3"), "SECRET_KEY": "test-secret"}
    )
    yield application


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def seeded(app):
    """Application with the demonstration dataset loaded."""
    from app.seed_data import seed_database

    with app.app_context():
        seed_database()
    return app


@pytest.fixture()
def sample_ids(app):
    """One student and one course available for grade tests."""
    from app.services import courses, students

    with app.app_context():
        student_id = students.create_student(
            {
                "first_name": "Test",
                "last_name": "Student",
                "email": "test.student@univ-biskra.dz",
                "program": "Software Engineering",
                "enrollment_year": 2024,
                "date_of_birth": "2002-05-10",
                "phone": "0550000000",
                "status": "Active",
            }
        )
        course_id = courses.create_course(
            {
                "code": "CS101",
                "title": "Algorithms and Data Structures",
                "teacher": "Dr. H. Ouaar",
                "semester": "S1",
                "credits": 6,
            }
        )
    return student_id, course_id
