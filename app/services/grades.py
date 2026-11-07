"""Grade capture, consultation and academic averaging (US03, US04)."""

from __future__ import annotations

import sqlite3

from ..database import get_db
from .validation import ValidationError, clean_text, parse_number


EXAM_TYPES = ("CC", "TP", "Exam")
EXAM_LABELS = {
    "CC": "Continuous assessment",
    "TP": "Practical work",
    "Exam": "Final exam",
}
#: Official weighting used by the university for a course mark.
WEIGHTS = {"CC": 0.4, "TP": 0.2, "Exam": 0.4}

PASS_MARK = 10.0


def course_average(scores: dict[str, float | None]) -> float | None:
    """Weighted course mark, re-normalised on the components that exist."""
    total = 0.0
    weight_sum = 0.0
    for exam_type, weight in WEIGHTS.items():
        score = scores.get(exam_type)
        if score is not None:
            total += score * weight
            weight_sum += weight
    if weight_sum == 0:
        return None
    return round(total / weight_sum, 2)


def _validate(payload: dict, grade_id: int | None = None) -> dict:
    errors: dict[str, str] = {}
    raw_type = clean_text(payload.get("exam_type"))
    exam_type = next((item for item in EXAM_TYPES if item.lower() == raw_type.lower()), "")
    if not exam_type:
        errors["exam_type"] = "Select CC, TP or Exam"

    try:
        score = parse_number(payload.get("score"))
        if not 0 <= score <= 20:
            errors["score"] = "The score must be between 0 and 20"
    except ValueError as exc:
        errors["score"] = str(exc)
        score = None

    student_id = payload.get("student_id")
    course_id = payload.get("course_id")

    if grade_id is None:
        if not student_id:
            errors["student_id"] = "Select a student"
        elif not get_db().execute("SELECT 1 FROM students WHERE id = ?", (student_id,)).fetchone():
            errors["student_id"] = "Unknown student"
        if not course_id:
            errors["course_id"] = "Select a course"
        elif not get_db().execute("SELECT 1 FROM courses WHERE id = ?", (course_id,)).fetchone():
            errors["course_id"] = "Unknown course"

        if not errors:
            duplicate = get_db().execute(
                """SELECT 1 FROM grades
                    WHERE student_id = ? AND course_id = ? AND exam_type = ?""",
                (student_id, course_id, exam_type),
            ).fetchone()
            if duplicate:
                errors["exam_type"] = f"A {exam_type} mark already exists for this student and course"

    if errors:
        raise ValidationError(errors)

    return {
        "student_id": int(student_id) if student_id else None,
        "course_id": int(course_id) if course_id else None,
        "exam_type": exam_type,
        "score": round(float(score), 2),
    }


def create_grade(payload: dict) -> int:
    """Record a new mark (US03)."""
    data = _validate(payload)
    db = get_db()
    cursor = db.execute(
        "INSERT INTO grades (student_id, course_id, exam_type, score) VALUES (?, ?, ?, ?)",
        (data["student_id"], data["course_id"], data["exam_type"], data["score"]),
    )
    db.commit()
    return cursor.lastrowid


def update_grade(grade_id: int, score) -> None:
    """Correct an existing mark."""
    try:
        value = parse_number(score)
    except ValueError as exc:
        raise ValidationError({"score": str(exc)}) from exc
    if not 0 <= value <= 20:
        raise ValidationError({"score": "The score must be between 0 and 20"})
    db = get_db()
    cursor = db.execute(
        "UPDATE grades SET score = ? WHERE id = ?", (round(value, 2), grade_id)
    )
    db.commit()
    if cursor.rowcount == 0:
        raise LookupError("Grade not found")


def delete_grade(grade_id: int) -> bool:
    db = get_db()
    cursor = db.execute("DELETE FROM grades WHERE id = ?", (grade_id,))
    db.commit()
    return cursor.rowcount > 0


def get_grade(grade_id: int) -> sqlite3.Row | None:
    return get_db().execute("SELECT * FROM grades WHERE id = ?", (grade_id,)).fetchone()


def list_grades(
    student_id: int | None = None,
    course_id: int | None = None,
    exam_type: str | None = None,
    query: str = "",
) -> list[sqlite3.Row]:
    sql = """SELECT g.*, s.student_number, s.first_name, s.last_name,
                    c.code AS course_code, c.title AS course_title, c.credits
               FROM grades g
               JOIN students s ON s.id = g.student_id
               JOIN courses  c ON c.id = g.course_id
              WHERE 1 = 1"""
    params: list = []
    if student_id:
        sql += " AND g.student_id = ?"
        params.append(student_id)
    if course_id:
        sql += " AND g.course_id = ?"
        params.append(course_id)
    if exam_type:
        sql += " AND g.exam_type = ?"
        params.append(exam_type)
    text = clean_text(query)
    if text:
        like = f"%{text}%"
        sql += " AND (s.last_name LIKE ? COLLATE NOCASE OR s.first_name LIKE ? COLLATE NOCASE OR c.code LIKE ? COLLATE NOCASE)"
        params += [like, like, like]
    sql += " ORDER BY s.last_name COLLATE NOCASE, c.code, g.exam_type"
    return get_db().execute(sql, params).fetchall()


def student_report(student_id: int) -> dict:
    """Build the complete academic report used by the student page (US04)."""
    from .students import get_student

    student = get_student(student_id)
    if student is None:
        raise LookupError("Student not found")

    rows = get_db().execute(
        """SELECT g.exam_type, g.score, c.id AS course_id, c.code, c.title,
                  c.credits, c.teacher, c.semester
             FROM grades g JOIN courses c ON c.id = g.course_id
            WHERE g.student_id = ?
            ORDER BY c.semester, c.code""",
        (student_id,),
    ).fetchall()

    courses: dict[int, dict] = {}
    for row in rows:
        entry = courses.setdefault(
            row["course_id"],
            {
                "course_id": row["course_id"],
                "code": row["code"],
                "title": row["title"],
                "credits": row["credits"],
                "teacher": row["teacher"],
                "semester": row["semester"],
                "scores": {exam: None for exam in EXAM_TYPES},
            },
        )
        entry["scores"][row["exam_type"]] = row["score"]

    total = 0.0
    credits = 0
    credits_earned = 0
    for entry in courses.values():
        average = course_average(entry["scores"])
        entry["average"] = average
        if average is not None:
            total += average * entry["credits"]
            credits += entry["credits"]
            if average >= PASS_MARK:
                credits_earned += entry["credits"]

    overall = round(total / credits, 2) if credits else None
    return {
        "student": student,
        "courses": sorted(courses.values(), key=lambda item: (item["semester"], item["code"])),
        "average": overall,
        "credits": credits,
        "credits_earned": credits_earned,
        "grade_count": len(rows),
        "decision": _decision(overall),
    }


def _decision(average: float | None) -> str:
    if average is None:
        return "No marks yet"
    return "Admitted" if average >= PASS_MARK else "Resit required"


def count_grades() -> int:
    return get_db().execute("SELECT COUNT(*) AS total FROM grades").fetchone()["total"]
