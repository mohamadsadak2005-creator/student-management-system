"""Grade capture (US03) and grade consultation (US04)."""

from __future__ import annotations

from math import ceil

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from ..services import courses as course_service
from ..services import grades as service
from ..services import students as student_service
from ..services.validation import ValidationError

bp = Blueprint("grades", __name__, url_prefix="/grades")

PER_PAGE = 20


def _safe_next(value: str | None) -> str | None:
    """Only allow local, absolute-path redirects (no scheme, no host)."""
    if not value:
        return None
    if not value.startswith("/") or value.startswith("//") or ":" in value or "\\" in value:
        return None
    return value


def _form_context(**extra):
    context = {
        "students": student_service.list_students(),
        "courses": course_service.list_courses(),
        "exam_types": service.EXAM_TYPES,
        "exam_labels": service.EXAM_LABELS,
        "weights": service.WEIGHTS,
        "active": "grades",
    }
    context.update(extra)
    return context


@bp.route("/")
def index():
    student_id = request.args.get("student_id", type=int)
    course_id = request.args.get("course_id", type=int)
    exam_type = request.args.get("exam_type") or None
    query = request.args.get("q", "")
    rows = service.list_grades(
        student_id=student_id, course_id=course_id, exam_type=exam_type, query=query
    )
    scores = [row["score"] for row in rows]
    summary = {
        "count": len(scores),
        "average": round(sum(scores) / len(scores), 2) if scores else None,
        "passed": sum(1 for score in scores if score >= service.PASS_MARK),
        "failed": sum(1 for score in scores if score < service.PASS_MARK),
    }

    total = len(rows)
    pages = max(1, ceil(total / PER_PAGE))
    page = max(1, min(request.args.get("page", 1, type=int) or 1, pages))
    start = (page - 1) * PER_PAGE

    def page_url(number: int) -> str:
        args = {key: value for key, value in request.args.items() if key != "page" and value}
        if number > 1:
            args["page"] = number
        return url_for("grades.index", **args)

    return render_template(
        "grades/list.html",
        grades=rows[start : start + PER_PAGE],
        summary=summary,
        total=total,
        page=page,
        pages=pages,
        first_row=start + 1 if total else 0,
        last_row=min(start + PER_PAGE, total),
        page_url=page_url,
        q=query,
        student_id=student_id or "",
        course_id=course_id or "",
        exam_type=exam_type or "",
        **_form_context(),
    )


@bp.route("/new", methods=("GET", "POST"))
def create():
    form = {
        "student_id": request.args.get("student_id", ""),
        "course_id": request.args.get("course_id", ""),
        "exam_type": "CC",
        "score": "",
    }
    errors: dict[str, str] = {}

    if request.method == "POST":
        form.update(request.form.to_dict())
        try:
            service.create_grade(request.form.to_dict())
            flash("Grade recorded successfully.", "success")
            destination = _safe_next(request.form.get("next") or request.args.get("next"))
            if destination:
                return redirect(destination)
            return redirect(url_for("grades.index", student_id=form.get("student_id")))
        except ValidationError as exc:
            errors = exc.errors
            flash("Please correct the highlighted fields.", "error")

    return render_template(
        "grades/form.html",
        title="Record a grade",
        action=url_for("grades.create"),
        form=form,
        errors=errors,
        **_form_context(),
    )


@bp.route("/<int:grade_id>/edit", methods=("GET", "POST"))
def edit(grade_id: int):
    grade = service.get_grade(grade_id)
    if grade is None:
        abort(404)

    student_row = student_service.get_student(grade["student_id"])
    course_row = course_service.get_course(grade["course_id"])
    if student_row is None or course_row is None:
        abort(404)

    form = dict(grade)
    errors: dict[str, str] = {}

    if request.method == "POST":
        form.update(request.form.to_dict())
        try:
            service.update_grade(grade_id, request.form.get("score"))
            flash("Grade updated.", "success")
            return redirect(url_for("grades.index", student_id=grade["student_id"]))
        except ValidationError as exc:
            errors = exc.errors
            flash("Please correct the highlighted fields.", "error")

    return render_template(
        "grades/edit.html",
        title="Edit grade",
        action=url_for("grades.edit", grade_id=grade_id),
        form=form,
        errors=errors,
        grade=grade,
        student_row=student_row,
        course_row=course_row,
        **_form_context(),
    )


@bp.route("/<int:grade_id>/delete", methods=("POST",))
def delete(grade_id: int):
    if service.delete_grade(grade_id):
        flash("Grade deleted.", "success")
    else:
        flash("Grade not found.", "error")
    return redirect(url_for("grades.index"))
