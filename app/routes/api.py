"""Read-only JSON API, used to demonstrate the integration with other tools."""

from __future__ import annotations

from flask import Blueprint, jsonify, request, url_for

from ..services import analytics
from ..services import courses as course_service
from ..services import grades as grade_service
from ..services import students as student_service
from ..services.validation import clean_text

bp = Blueprint("api", __name__, url_prefix="/api")


@bp.route("/students")
def students():
    query = request.args.get("q", "")
    limit = request.args.get("limit", type=int)
    rows = student_service.list_students(query=query, limit=limit)
    return jsonify(count=len(rows), items=[dict(row) for row in rows])


@bp.route("/students/<int:student_id>")
def student(student_id: int):
    row = student_service.get_student(student_id)
    if row is None:
        return jsonify(error="Student not found"), 404
    report = grade_service.student_report(student_id)
    payload = dict(row)
    payload["average"] = report["average"]
    payload["decision"] = report["decision"]
    payload["courses"] = [
        {
            "code": course["code"],
            "title": course["title"],
            "scores": course["scores"],
            "average": course["average"],
        }
        for course in report["courses"]
    ]
    return jsonify(payload)


@bp.route("/courses")
def courses():
    rows = course_service.list_courses(query=request.args.get("q", ""))
    return jsonify(count=len(rows), items=[dict(row) for row in rows])


@bp.route("/search")
def search():
    """Lightweight grouped search used by the instant search dropdown (US06)."""
    query = clean_text(request.args.get("q", ""))
    if len(query) < 2:
        return jsonify(query=query, total=0, students=[], courses=[])

    student_rows = student_service.list_students(query=query, limit=5)
    course_rows = course_service.list_courses(query=query)[:4]

    students_payload = [
        {
            "id": row["id"],
            "name": f"{row['first_name']} {row['last_name']}",
            "number": row["student_number"],
            "program": row["program"],
            "initials": (row["first_name"][:1] + row["last_name"][:1]).upper(),
            "url": url_for("students.detail", student_id=row["id"]),
        }
        for row in student_rows
    ]
    courses_payload = [
        {
            "id": row["id"],
            "code": row["code"],
            "title": row["title"],
            "teacher": row["teacher"],
            "semester": row["semester"],
            "url": url_for("courses.index"),
        }
        for row in course_rows
    ]

    return jsonify(
        query=query,
        total=len(students_payload) + len(courses_payload),
        students=students_payload,
        courses=courses_payload,
    )


@bp.route("/stats")
def stats():
    return jsonify(
        students=student_service.count_students(),
        courses=course_service.count_courses(),
        grades=grade_service.count_grades(),
        average=analytics.global_average(),
        pass_rate=analytics.pass_rate(),
        distribution=analytics.score_distribution(),
    )
