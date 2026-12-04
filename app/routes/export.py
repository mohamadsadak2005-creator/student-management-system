"""CSV exports for the master data (students, courses, grades).

The files are UTF-8 with a BOM and a semicolon separator so that Microsoft
Excel opens them directly with the correct accents and columns.
"""

from __future__ import annotations

import csv
import io
from datetime import date

from flask import Blueprint, Response

from ..services import courses as course_service
from ..services import grades as grade_service
from ..services import students as student_service

bp = Blueprint("export", __name__, url_prefix="/export")


def _safe(value) -> str:
    """Neutralise spreadsheet formulas (CSV injection protection)."""
    if value is None:
        return ""
    text = str(value)
    if text[:1] in ("=", "+", "-", "@"):
        return "'" + text
    return text


def _csv_response(rows: list[list], prefix: str) -> Response:
    buffer = io.StringIO()
    buffer.write("\ufeff")  # UTF-8 BOM for Excel
    writer = csv.writer(buffer, delimiter=";", lineterminator="\r\n")
    writer.writerows(rows)
    filename = f"{prefix}-{date.today().isoformat()}.csv"
    return Response(
        buffer.getvalue(),
        mimetype="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@bp.route("/students.csv")
def students_csv():
    rows = [
        [
            "Student number",
            "Last name",
            "First name",
            "Email",
            "Phone",
            "Programme",
            "Enrollment year",
            "Date of birth",
            "Status",
        ]
    ]
    for student in student_service.list_students():
        rows.append(
            [
                _safe(student["student_number"]),
                _safe(student["last_name"]),
                _safe(student["first_name"]),
                _safe(student["email"]),
                _safe(student["phone"]),
                _safe(student["program"]),
                student["enrollment_year"],
                _safe(student["date_of_birth"]),
                _safe(student["status"]),
            ]
        )
    return _csv_response(rows, "students")


@bp.route("/courses.csv")
def courses_csv():
    rows = [["Code", "Title", "Teacher", "Semester", "Credits", "Grades recorded"]]
    for course in course_service.list_courses():
        rows.append(
            [
                _safe(course["code"]),
                _safe(course["title"]),
                _safe(course["teacher"]),
                _safe(course["semester"]),
                course["credits"],
                course["grade_count"],
            ]
        )
    return _csv_response(rows, "courses")


@bp.route("/grades.csv")
def grades_csv():
    rows = [
        [
            "Student number",
            "Last name",
            "First name",
            "Course code",
            "Course title",
            "Credits",
            "Assessment",
            "Score /20",
            "Recorded on",
        ]
    ]
    for grade in grade_service.list_grades():
        rows.append(
            [
                _safe(grade["student_number"]),
                _safe(grade["last_name"]),
                _safe(grade["first_name"]),
                _safe(grade["course_code"]),
                _safe(grade["course_title"]),
                grade["credits"],
                _safe(grade["exam_type"]),
                grade["score"],
                _safe(grade["created_at"]),
            ]
        )
    return _csv_response(rows, "grades")
