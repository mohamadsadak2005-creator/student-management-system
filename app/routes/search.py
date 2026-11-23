"""Global search across students and courses (US06)."""

from __future__ import annotations

from flask import Blueprint, render_template, request

from ..services import courses as course_service
from ..services import students as student_service

bp = Blueprint("search", __name__)


@bp.route("/search")
def results():
    query = request.args.get("q", "").strip()
    students = student_service.list_students(query=query) if query else []
    courses = course_service.list_courses(query=query) if query else []
    return render_template(
        "search/results.html",
        q=query,
        students=students,
        courses=courses,
        active="search",
    )
