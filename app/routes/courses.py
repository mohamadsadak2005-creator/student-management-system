"""Course catalogue screens (US05)."""

from __future__ import annotations

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from ..services import courses as service
from ..services.validation import ValidationError

bp = Blueprint("courses", __name__, url_prefix="/courses")


@bp.route("/")
def index():
    query = request.args.get("q", "")
    semester = request.args.get("semester") or None
    items = service.list_courses(query=query, semester=semester)
    return render_template(
        "courses/list.html",
        courses=items,
        q=query,
        semester=semester or "",
        semesters=service.SEMESTERS,
        active="courses",
    )


@bp.route("/new", methods=("GET", "POST"))
def create():
    form = {"code": "", "title": "", "teacher": "", "semester": "S1", "credits": 3}
    errors: dict[str, str] = {}

    if request.method == "POST":
        form.update(request.form.to_dict())
        try:
            service.create_course(request.form.to_dict())
            flash("Course created successfully.", "success")
            return redirect(url_for("courses.index"))
        except ValidationError as exc:
            errors = exc.errors
            flash("Please correct the highlighted fields.", "error")

    return render_template(
        "courses/form.html",
        title="Create a course",
        action=url_for("courses.create"),
        form=form,
        errors=errors,
        semesters=service.SEMESTERS,
        active="courses",
    )


@bp.route("/<int:course_id>/edit", methods=("GET", "POST"))
def edit(course_id: int):
    course = service.get_course(course_id)
    if course is None:
        abort(404)

    form = dict(course)
    errors: dict[str, str] = {}

    if request.method == "POST":
        form.update(request.form.to_dict())
        try:
            service.update_course(course_id, request.form.to_dict())
            flash("Course updated successfully.", "success")
            return redirect(url_for("courses.index"))
        except ValidationError as exc:
            errors = exc.errors
            flash("Please correct the highlighted fields.", "error")

    return render_template(
        "courses/form.html",
        title="Edit course",
        action=url_for("courses.edit", course_id=course_id),
        form=form,
        errors=errors,
        semesters=service.SEMESTERS,
        active="courses",
    )


@bp.route("/<int:course_id>/delete", methods=("POST",))
def delete(course_id: int):
    if service.delete_course(course_id):
        flash("Course deleted.", "success")
    else:
        flash("Course not found.", "error")
    return redirect(url_for("courses.index"))
