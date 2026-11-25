"""Read-only indicators used by the dashboard and the JSON API."""

from __future__ import annotations

from ..database import get_db
from . import courses, grades, students

BANDS = (
    ("0 - 9.99", 0.0, 10.0),
    ("10 - 11.99", 10.0, 12.0),
    ("12 - 13.99", 12.0, 14.0),
    ("14 - 15.99", 14.0, 16.0),
    ("16 - 20", 16.0, 20.01),
)


def global_average() -> float | None:
    row = get_db().execute("SELECT AVG(score) AS avg_score FROM grades").fetchone()
    value = row["avg_score"]
    return round(value, 2) if value is not None else None


def pass_rate() -> float | None:
    row = get_db().execute(
        "SELECT SUM(CASE WHEN score >= 10 THEN 1 ELSE 0 END) AS passed, COUNT(*) AS total FROM grades"
    ).fetchone()
    if not row["total"]:
        return None
    return round(100 * row["passed"] / row["total"], 1)


def score_distribution() -> list[dict]:
    rows = get_db().execute("SELECT score FROM grades").fetchall()
    result = []
    for label, low, high in BANDS:
        count = sum(1 for row in rows if low <= row["score"] < high)
        result.append({"label": label, "count": count})
    return result


def pass_statistics() -> dict:
    """Counts of passed / failed marks, used by the pass-rate gauge."""
    row = get_db().execute(
        """SELECT SUM(CASE WHEN score >= 10 THEN 1 ELSE 0 END) AS passed,
                  COUNT(*) AS total
             FROM grades"""
    ).fetchone()
    total = row["total"] or 0
    passed = row["passed"] or 0
    return {
        "passed": passed,
        "failed": total - passed,
        "total": total,
        "rate": round(100 * passed / total, 1) if total else None,
    }


def recent_grades(limit: int = 6) -> list[dict]:
    """Last marks recorded, for the activity feed of the dashboard."""
    rows = get_db().execute(
        """SELECT g.id, g.score, g.exam_type, g.created_at,
                  s.id AS student_id, s.first_name, s.last_name, s.student_number,
                  c.code AS course_code, c.title AS course_title
             FROM grades g
             JOIN students s ON s.id = g.student_id
             JOIN courses  c ON c.id = g.course_id
            ORDER BY datetime(g.created_at) DESC, g.id DESC
            LIMIT ?""",
        (limit,),
    ).fetchall()
    return [dict(row) for row in rows]


def program_averages() -> list[dict]:
    """Average mark, head-count and pass rate for every programme."""
    rows = get_db().execute(
        """SELECT s.program,
                  COUNT(DISTINCT s.id) AS total,
                  COUNT(g.id) AS grades,
                  AVG(g.score) AS average,
                  SUM(CASE WHEN g.score >= 10 THEN 1 ELSE 0 END) AS passed
             FROM students s
             LEFT JOIN grades g ON g.student_id = s.id
            GROUP BY s.program
            ORDER BY average IS NULL, average DESC, s.program"""
    ).fetchall()
    return [
        {
            "program": row["program"],
            "total": row["total"],
            "grades": row["grades"],
            "average": round(row["average"], 2) if row["average"] is not None else None,
            "pass_rate": round(100 * row["passed"] / row["grades"], 1) if row["grades"] else None,
        }
        for row in rows
    ]


def course_pass_rates() -> list[dict]:
    """Pass rate for every course, strongest first (courses without marks last)."""
    rows = get_db().execute(
        """SELECT c.id, c.code, c.title,
                  COUNT(g.id) AS total,
                  SUM(CASE WHEN g.score >= 10 THEN 1 ELSE 0 END) AS passed
             FROM courses c
             LEFT JOIN grades g ON g.course_id = c.id
            GROUP BY c.id, c.code, c.title"""
    ).fetchall()
    items = []
    for row in rows:
        total = row["total"] or 0
        passed = row["passed"] or 0
        items.append(
            {
                "id": row["id"],
                "code": row["code"],
                "title": row["title"],
                "total": total,
                "passed": passed,
                "rate": round(100 * passed / total, 1) if total else None,
            }
        )
    items.sort(key=lambda item: (item["rate"] is None, -(item["rate"] or 0), item["code"]))
    return items


def assessment_type_averages() -> list[dict]:
    """Average mark and volume for CC, TP and the final exam."""
    order = {name: index for index, name in enumerate(grades.EXAM_TYPES)}
    rows = get_db().execute(
        """SELECT exam_type,
                  COUNT(*) AS total,
                  AVG(score) AS average,
                  SUM(CASE WHEN score >= 10 THEN 1 ELSE 0 END) AS passed
             FROM grades
            GROUP BY exam_type"""
    ).fetchall()
    items = [dict(row) for row in rows]
    items.sort(key=lambda item: (order.get(item["exam_type"], 99), item["exam_type"]))
    for item in items:
        item["average"] = round(item["average"], 2) if item["average"] is not None else None
    return items


def assessment_mix() -> list[dict]:
    """Share of the recorded marks per assessment type, for the dashboard ring."""
    order = {name: index for index, name in enumerate(grades.EXAM_TYPES)}
    rows = get_db().execute(
        """SELECT exam_type, COUNT(*) AS total
             FROM grades
            GROUP BY exam_type"""
    ).fetchall()
    items = [dict(row) for row in rows]
    items.sort(key=lambda item: (order.get(item["exam_type"], 99), item["exam_type"]))
    total = sum(item["total"] for item in items)
    for item in items:
        item["share"] = round(100 * item["total"] / total, 1) if total else 0.0
    return items


def students_at_risk(pass_mark: float = 10.0, limit: int = 3) -> dict:
    """Students whose weighted average is below the pass mark."""
    flagged = []
    for student in students.list_students():
        report = grades.student_report(student["id"])
        if report["average"] is not None and report["average"] < pass_mark:
            flagged.append(
                {
                    "id": student["id"],
                    "name": f"{student['first_name']} {student['last_name']}",
                    "student_number": student["student_number"],
                    "average": report["average"],
                }
            )
    flagged.sort(key=lambda item: item["average"])
    return {"count": len(flagged), "students": flagged[:limit]}


def top_students(limit: int = 5) -> list[dict]:
    ranked = []
    for student in students.list_students():
        report = grades.student_report(student["id"])
        if report["average"] is not None:
            ranked.append(
                {
                    "id": student["id"],
                    "name": f"{student['first_name']} {student['last_name']}",
                    "student_number": student["student_number"],
                    "average": report["average"],
                    "credits_earned": report["credits_earned"],
                }
            )
    ranked.sort(key=lambda item: item["average"], reverse=True)
    return ranked[:limit]


def dashboard() -> dict:
    return {
        "students": students.count_students(),
        "courses": courses.count_courses(),
        "grades": grades.count_grades(),
        "average": global_average(),
        "pass_rate": pass_rate(),
        "distribution": score_distribution(),
        "recent": students.recent_students(5),
        "top": top_students(5),
        "programs": students.count_by_program(),
        "pass_stats": pass_statistics(),
        "recent_grades": recent_grades(6),
        "program_averages": program_averages(),
        "course_rates": course_pass_rates(),
        "type_averages": assessment_type_averages(),
        "assessment_mix": assessment_mix(),
        "at_risk": students_at_risk(),
    }
