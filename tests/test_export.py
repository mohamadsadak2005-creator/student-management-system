"""Tests for the CSV exports (US10)."""

from __future__ import annotations


def test_students_csv_export(client, seeded):
    response = client.get("/export/students.csv")
    assert response.status_code == 200
    assert response.mimetype == "text/csv"
    assert "attachment" in response.headers["Content-Disposition"]

    body = response.data.decode("utf-8-sig")
    assert body.startswith("Student number;Last name;First name")
    assert "Benali" in body
    assert body.count("\r\n") >= 13


def test_courses_csv_export(client, seeded):
    body = client.get("/export/courses.csv").data.decode("utf-8-sig")
    assert body.startswith("Code;Title;Teacher")
    assert "CS101" in body


def test_grades_csv_export(client, seeded):
    body = client.get("/export/grades.csv").data.decode("utf-8-sig")
    assert body.startswith("Student number;Last name;First name;Course code")
    assert "CS101" in body


def test_export_neutralises_formulas(client, app):
    """A legacy value starting with '=' must be escaped, not executed by Excel."""
    with app.app_context():
        from app.database import get_db

        db = get_db()
        db.execute(
            """INSERT INTO students
                   (student_number, first_name, last_name, email, program, enrollment_year, status)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (
                "STU-2026-999",
                "Legacy",
                '=HYPERLINK("http://malicious.example")',
                "legacy@univ-biskra.dz",
                "Software Engineering",
                2024,
                "Active",
            ),
        )
        db.commit()

    body = client.get("/export/students.csv").data.decode("utf-8-sig")
    assert "'=HYPERLINK" in body
    assert "\n=HYPERLINK" not in body
