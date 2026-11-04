"""Student screens: registration (US01), edition (US02) and details (US04)."""

from __future__ import annotations

from math import ceil

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from ..services import courses as course_service
from ..services import grades as grade_service
from ..services import students as service
from ..services.validation import ValidationError

bp = Blueprint("students", __name__, url_prefix="/students")

PER_PAGE = 10


@bp.route("/")
def index():
    query = request.args.get("q", "")
    program = request.args.get("program") or None
    status = request.args.get("status") or None
    sort = request.args.get("sort", "name")
    direction = request.args.get("direction", "asc")

    if sort not in service.SORT_OPTIONS:
        sort = "name"
    if direction not in ("asc", "desc"):
        direction = "asc"

    items = service.list_students(
        query=query, program=program, status=status, sort=sort, direction=direction
    )
    total = len(items)
    pages = max(1, ceil(total / PER_PAGE))
    page = max(1, min(request.args.get("page", 1, type=int) or 1, pages))
    start = (page - 1) * PER_PAGE

    def page_url(number: int) -> str:
        args = {key: value for key, value in request.args.items() if key != "page" and value}
        if number > 1:
            args["page"] = number
        return url_for("students.index", **args)

    def sort_url(field: str) -> str:
        args = {
            key: value
            for key, value in request.args.items()
            if key not in ("page", "sort", "direction") and value
        }
        args["sort"] = field
        args["direction"] = "desc" if (sort == field and direction == "asc") else "asc"
        return url_for("students.index", **args)

    return render_template(
        "students/list.html",
        students=items[start : start + PER_PAGE],
        total=total,
        page=page,
        pages=pages,
        first_row=start + 1 if total else 0,
        last_row=min(start + PER_PAGE, total),
        sort=sort,
        direction=direction,
        page_url=page_url,
        sort_url=sort_url,
        q=query,
        program=program or "",
        status=status or "",
        programs=service.PROGRAMS,
        statuses=service.STATUSES,
        active="students",
    )


@bp.route("/new", methods=("GET", "POST"))
def create():
    form = {
        "first_name": "",
        "last_name": "",
        "email": "",
        "program": service.PROGRAMS[0],
        "enrollment_year": 2026,
        "date_of_birth": "",
        "phone": "",
        "status": "Active",
    }
    errors: dict[str, str] = {}

    if request.method == "POST":
        form.update(request.form.to_dict())
        try:
            student_id = service.create_student(request.form.to_dict())
            flash("Student registered successfully.", "success")
            return redirect(url_for("students.detail", student_id=student_id))
        except ValidationError as exc:
            errors = exc.errors
            flash("Please correct the highlighted fields.", "error")

    return render_template(
        "students/form.html",
        title="Register a student",
        action=url_for("students.create"),
        form=form,
        errors=errors,
        programs=service.PROGRAMS,
        statuses=service.STATUSES,
        active="students",
    )


@bp.route("/<int:student_id>")
def detail(student_id: int):
    try:
        report = grade_service.student_report(student_id)
    except LookupError:
        abort(404)
    return render_template(
        "students/detail.html",
        report=report,
        courses=course_service.list_courses(),
        exam_types=grade_service.EXAM_TYPES,
        exam_labels=grade_service.EXAM_LABELS,
        weights=grade_service.WEIGHTS,
        active="students",
    )


@bp.route("/<int:student_id>/print")
def print_transcript(student_id: int):
    """Print-friendly transcript, opened in a new tab (US09)."""
    try:
        report = grade_service.student_report(student_id)
    except LookupError:
        abort(404)
    return render_template("students/print.html", report=report)


@bp.route("/<int:student_id>/edit", methods=("GET", "POST"))
def edit(student_id: int):
    student = service.get_student(student_id)
    if student is None:
        abort(404)

    form = dict(student)
    errors: dict[str, str] = {}

    if request.method == "POST":
        form.update(request.form.to_dict())
        try:
            service.update_student(student_id, request.form.to_dict())
            flash("Student information updated.", "success")
            return redirect(url_for("students.detail", student_id=student_id))
        except ValidationError as exc:
            errors = exc.errors
            flash("Please correct the highlighted fields.", "error")

    return render_template(
        "students/form.html",
        title="Edit student",
        action=url_for("students.edit", student_id=student_id),
        form=form,
        errors=errors,
        programs=service.PROGRAMS,
        statuses=service.STATUSES,
        active="students",
        student=student,
    )


@bp.route("/<int:student_id>/delete", methods=("POST",))
def delete(student_id: int):
    if service.delete_student(student_id):
        flash("Student deleted.", "success")
    else:
        flash("Student not found.", "error")
    return redirect(url_for("students.index"))
