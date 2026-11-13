"""Course catalogue management (US05)."""

from __future__ import annotations

import re
import sqlite3

from ..database import get_db
from .validation import ValidationError, clean_text, to_int


SEMESTERS = ("S1", "S2", "S3", "S4", "S5", "S6")
CODE_RE = re.compile(r"^[A-Z]{2,4}[0-9]{3}$")


def _validate(payload: dict, course_id: int | None = None) -> dict:
    errors: dict[str, str] = {}
    code = clean_text(payload.get("code")).upper()
    title = clean_text(payload.get("title"))
    teacher = clean_text(payload.get("teacher"))
    semester = clean_text(payload.get("semester")).upper()
    credits = to_int(payload.get("credits"))

    if not code:
        errors["code"] = "Course code is required"
    elif not CODE_RE.match(code):
        errors["code"] = "Format: 2-4 letters followed by 3 digits (e.g. CS101)"

    if not title:
        errors["title"] = "Title is required"
    elif len(title) < 3 or len(title) > 90:
        errors["title"] = "Title must contain 3 to 90 characters"

    if not teacher:
        errors["teacher"] = "Teacher name is required"
    elif len(teacher) < 3 or len(teacher) > 60:
        errors["teacher"] = "Teacher name must contain 3 to 60 characters"

    if semester not in SEMESTERS:
        errors["semester"] = "Select a valid semester"

    if credits is None:
        errors["credits"] = "Credits are required"
    elif not 1 <= credits <= 10:
        errors["credits"] = "Credits must be between 1 and 10"

    if errors:
        raise ValidationError(errors)

    db = get_db()
    duplicate = db.execute(
        "SELECT id FROM courses WHERE code = ? AND id IS NOT ?", (code, course_id)
    ).fetchone()
    if duplicate:
        raise ValidationError({"code": "This course code already exists"})

    return {
        "code": code,
        "title": title,
        "teacher": teacher,
        "semester": semester,
        "credits": credits,
    }


def create_course(payload: dict) -> int:
    data = _validate(payload)
    db = get_db()
    cursor = db.execute(
        "INSERT INTO courses (code, title, teacher, semester, credits) VALUES (?, ?, ?, ?, ?)",
        (data["code"], data["title"], data["teacher"], data["semester"], data["credits"]),
    )
    db.commit()
    return cursor.lastrowid


def update_course(course_id: int, payload: dict) -> None:
    if get_course(course_id) is None:
        raise LookupError("Course not found")
    data = _validate(payload, course_id=course_id)
    db = get_db()
    db.execute(
        """UPDATE courses SET code = ?, title = ?, teacher = ?, semester = ?, credits = ?
            WHERE id = ?""",
        (data["code"], data["title"], data["teacher"], data["semester"], data["credits"], course_id),
    )
    db.commit()


def delete_course(course_id: int) -> bool:
    db = get_db()
    cursor = db.execute("DELETE FROM courses WHERE id = ?", (course_id,))
    db.commit()
    return cursor.rowcount > 0


def get_course(course_id: int) -> sqlite3.Row | None:
    return get_db().execute("SELECT * FROM courses WHERE id = ?", (course_id,)).fetchone()


def list_courses(query: str = "", semester: str | None = None) -> list[sqlite3.Row]:
    sql = """SELECT c.*, COUNT(g.id) AS grade_count
               FROM courses c LEFT JOIN grades g ON g.course_id = c.id
              WHERE 1 = 1"""
    params: list = []
    text = clean_text(query)
    if text:
        like = f"%{text}%"
        sql += """ AND (c.code LIKE ? COLLATE NOCASE
                     OR c.title LIKE ? COLLATE NOCASE
                     OR c.teacher LIKE ? COLLATE NOCASE)"""
        params += [like, like, like]
    if semester:
        sql += " AND c.semester = ?"
        params.append(semester)
    sql += " GROUP BY c.id ORDER BY c.semester, c.code"
    return get_db().execute(sql, params).fetchall()


def count_courses() -> int:
    return get_db().execute("SELECT COUNT(*) AS total FROM courses").fetchone()["total"]
