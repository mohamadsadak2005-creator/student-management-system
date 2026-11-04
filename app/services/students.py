"""Student registration, update, deletion and search (US01, US02, US06)."""

from __future__ import annotations

import sqlite3
from datetime import date

from ..database import get_db
from .validation import (
    EMAIL_RE,
    NAME_RE,
    ValidationError,
    clean_text,
    parse_iso_date,
    to_int,
)


PROGRAMS = (
    "Software Engineering",
    "Computer Science",
    "Information Systems",
    "Artificial Intelligence",
    "Networks & Security",
)

STATUSES = ("Active", "Suspended", "Graduated")

MIN_AGE = 15
MAX_ENROLLMENT_AGE = 80

#: Whitelisted sort keys exposed to the user interface (never interpolate raw input).
SORT_OPTIONS = {
    "name": "last_name",
    "number": "student_number",
    "program": "program",
    "year": "enrollment_year",
    "status": "status",
    "created": "datetime(created_at)",
}


def _validate(payload: dict, student_id: int | None = None) -> dict:
    """Validate the payload and return a clean dictionary for persistence."""
    errors: dict[str, str] = {}

    first_name = clean_text(payload.get("first_name"))
    last_name = clean_text(payload.get("last_name"))
    email = clean_text(payload.get("email")).lower()
    program = clean_text(payload.get("program"))
    status = clean_text(payload.get("status")) or "Active"
    phone = clean_text(payload.get("phone"))

    if not first_name:
        errors["first_name"] = "First name is required"
    elif not NAME_RE.match(first_name):
        errors["first_name"] = "2 to 60 letters, spaces, hyphens or apostrophes"

    if not last_name:
        errors["last_name"] = "Last name is required"
    elif not NAME_RE.match(last_name):
        errors["last_name"] = "2 to 60 letters, spaces, hyphens or apostrophes"

    if not email:
        errors["email"] = "Email is required"
    elif not EMAIL_RE.match(email):
        errors["email"] = "Invalid email address"

    if program not in PROGRAMS:
        errors["program"] = "Select a valid programme"

    if status not in STATUSES:
        errors["status"] = "Select a valid status"

    enrollment_year = to_int(payload.get("enrollment_year"))
    current_year = date.today().year
    if enrollment_year is None:
        errors["enrollment_year"] = "Enrollment year is required"
    elif not 2000 <= enrollment_year <= current_year:
        errors["enrollment_year"] = f"Year must be between 2000 and {current_year}"

    birth_date = None
    try:
        birth_date = parse_iso_date(payload.get("date_of_birth"))
    except ValueError as exc:
        errors["date_of_birth"] = str(exc)

    if birth_date is not None:
        today = date.today()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        if birth_date > today:
            errors["date_of_birth"] = "Date of birth cannot be in the future"
        elif age < MIN_AGE:
            errors["date_of_birth"] = f"The student must be at least {MIN_AGE} years old"
        elif age > MAX_ENROLLMENT_AGE:
            errors["date_of_birth"] = "Please check the date of birth"

    if phone and not phone.replace(" ", "").replace("+", "").replace("-", "").isdigit():
        errors["phone"] = "Digits, spaces, '-' and '+' only"

    if errors:
        raise ValidationError(errors)

    db = get_db()
    duplicate = db.execute(
        "SELECT id FROM students WHERE email = ? AND id IS NOT ?", (email, student_id)
    ).fetchone()
    if duplicate:
        raise ValidationError({"email": "This email is already registered"})

    return {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "program": program,
        "status": status,
        "phone": phone or None,
        "enrollment_year": enrollment_year,
        "date_of_birth": birth_date.isoformat() if birth_date else None,
    }


def next_student_number() -> str:
    """Generate the next academic identifier, e.g. ``STU-2026-007``."""
    db = get_db()
    year = date.today().year
    prefix = f"STU-{year}-"
    row = db.execute(
        "SELECT student_number FROM students WHERE student_number LIKE ? ORDER BY student_number DESC LIMIT 1",
        (f"{prefix}%",),
    ).fetchone()
    sequence = 1
    if row:
        try:
            sequence = int(row["student_number"].rsplit("-", 1)[1]) + 1
        except (IndexError, ValueError):
            sequence = 1
    return f"{prefix}{sequence:03d}"


def create_student(payload: dict) -> int:
    """Register a new student and return its identifier."""
    data = _validate(payload)
    db = get_db()
    try:
        cursor = db.execute(
            """INSERT INTO students
                   (student_number, first_name, last_name, email, program,
                    enrollment_year, date_of_birth, phone, status)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                next_student_number(),
                data["first_name"],
                data["last_name"],
                data["email"],
                data["program"],
                data["enrollment_year"],
                data["date_of_birth"],
                data["phone"],
                data["status"],
            ),
        )
        db.commit()
    except sqlite3.IntegrityError as exc:  # pragma: no cover - defensive guard
        db.rollback()
        raise ValidationError({"email": "This email is already registered"}) from exc
    return cursor.lastrowid


def update_student(student_id: int, payload: dict) -> None:
    """Update an existing student record (US02)."""
    if get_student(student_id) is None:
        raise LookupError("Student not found")
    data = _validate(payload, student_id=student_id)
    db = get_db()
    db.execute(
        """UPDATE students
              SET first_name = ?, last_name = ?, email = ?, program = ?,
                  enrollment_year = ?, date_of_birth = ?, phone = ?, status = ?,
                  updated_at = datetime('now')
            WHERE id = ?""",
        (
            data["first_name"],
            data["last_name"],
            data["email"],
            data["program"],
            data["enrollment_year"],
            data["date_of_birth"],
            data["phone"],
            data["status"],
            student_id,
        ),
    )
    db.commit()


def delete_student(student_id: int) -> bool:
    """Delete a student and its dependent grades (ON DELETE CASCADE)."""
    db = get_db()
    cursor = db.execute("DELETE FROM students WHERE id = ?", (student_id,))
    db.commit()
    return cursor.rowcount > 0


def get_student(student_id: int) -> sqlite3.Row | None:
    db = get_db()
    return db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()


def list_students(
    query: str = "",
    program: str | None = None,
    status: str | None = None,
    limit: int | None = None,
    sort: str = "name",
    direction: str = "asc",
) -> list[sqlite3.Row]:
    """List students with optional full-text filter, sorting and limit (US06)."""
    sql = "SELECT * FROM students WHERE 1 = 1"
    params: list = []
    text = clean_text(query)
    if text:
        like = f"%{text}%"
        sql += """ AND (first_name LIKE ? COLLATE NOCASE
                     OR last_name   LIKE ? COLLATE NOCASE
                     OR email       LIKE ? COLLATE NOCASE
                     OR student_number LIKE ? COLLATE NOCASE
                     OR program     LIKE ? COLLATE NOCASE)"""
        params += [like, like, like, like, like]
    if program:
        sql += " AND program = ?"
        params.append(program)
    if status:
        sql += " AND status = ?"
        params.append(status)

    order = "DESC" if str(direction).lower() == "desc" else "ASC"
    if sort == "name":
        sql += f" ORDER BY last_name COLLATE NOCASE {order}, first_name COLLATE NOCASE {order}"
    else:
        column = SORT_OPTIONS.get(sort, "last_name")
        sql += f" ORDER BY {column} {order}, id {order}"
    if limit:
        sql += " LIMIT ?"
        params.append(int(limit))
    return get_db().execute(sql, params).fetchall()


def recent_students(limit: int = 5) -> list[sqlite3.Row]:
    return get_db().execute(
        "SELECT * FROM students ORDER BY datetime(created_at) DESC, id DESC LIMIT ?", (limit,)
    ).fetchall()


def count_students() -> int:
    row = get_db().execute("SELECT COUNT(*) AS total FROM students").fetchone()
    return row["total"]


def count_by_program() -> list[dict]:
    rows = get_db().execute(
        """SELECT program, COUNT(*) AS total
             FROM students GROUP BY program ORDER BY total DESC"""
    ).fetchall()
    return [dict(row) for row in rows]
