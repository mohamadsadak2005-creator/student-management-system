"""Tests for grade capture and academic computation (US03)."""

from __future__ import annotations

import pytest


def _post_grade(client, student_id, course_id, exam_type, score):
    return client.post(
        "/grades/new",
        data={
            "student_id": student_id,
            "course_id": course_id,
            "exam_type": exam_type,
            "score": score,
        },
        follow_redirects=True,
    )


def test_record_grade(client, sample_ids, app):
    student_id, course_id = sample_ids
    response = _post_grade(client, student_id, course_id, "CC", "14.5")
    assert response.status_code == 200
    assert b"Grade recorded successfully" in response.data

    with app.app_context():
        from app.services import grades

        assert grades.count_grades() == 1


def test_score_out_of_range_is_rejected(client, sample_ids):
    student_id, course_id = sample_ids
    response = _post_grade(client, student_id, course_id, "Exam", "25")
    assert b"between 0 and 20" in response.data


def test_score_accepts_comma_decimal_separator(client, sample_ids, app):
    student_id, course_id = sample_ids
    _post_grade(client, student_id, course_id, "TP", "12,5")

    with app.app_context():
        from app.services import grades

        assert grades.list_grades()[0]["score"] == 12.5


def test_duplicate_component_is_rejected(client, sample_ids):
    student_id, course_id = sample_ids
    _post_grade(client, student_id, course_id, "CC", "11")
    response = _post_grade(client, student_id, course_id, "CC", "12")
    assert b"already exists" in response.data


def test_weighted_course_average(app, sample_ids):
    """CC 40% + TP 20% + Exam 40% => 11.6 for 10 / 10 / 14."""
    student_id, course_id = sample_ids
    with app.app_context():
        from app.services import grades

        grades.create_grade({"student_id": student_id, "course_id": course_id, "exam_type": "CC", "score": 10})
        grades.create_grade({"student_id": student_id, "course_id": course_id, "exam_type": "TP", "score": 10})
        grades.create_grade({"student_id": student_id, "course_id": course_id, "exam_type": "Exam", "score": 14})

        report = grades.student_report(student_id)
        assert report["average"] == 11.6
        assert report["decision"] == "Admitted"


def test_partial_weights_are_normalised(app, sample_ids):
    student_id, course_id = sample_ids
    with app.app_context():
        from app.services import grades

        grades.create_grade({"student_id": student_id, "course_id": course_id, "exam_type": "Exam", "score": 9})
        report = grades.student_report(student_id)
        assert report["average"] == 9.0
        assert report["decision"] == "Resit required"


def test_update_and_delete_grade(client, sample_ids, app):
    student_id, course_id = sample_ids
    _post_grade(client, student_id, course_id, "CC", "08")

    with app.app_context():
        from app.services import grades

        grade_id = grades.list_grades()[0]["id"]

    client.post(f"/grades/{grade_id}/edit", data={"score": "16.5"}, follow_redirects=True)

    with app.app_context():
        from app.services import grades

        assert grades.get_grade(grade_id)["score"] == 16.5

    client.post(f"/grades/{grade_id}/delete", follow_redirects=True)

    with app.app_context():
        from app.services import grades

        assert grades.count_grades() == 0


def test_grade_filters(client, sample_ids):
    student_id, course_id = sample_ids
    _post_grade(client, student_id, course_id, "CC", "12")
    response = client.get(f"/grades/?student_id={student_id}&exam_type=CC")
    assert response.status_code == 200
    assert b"Test" in response.data


def test_unknown_grade_returns_404(client):
    assert client.get("/grades/424242/edit").status_code == 404


def test_grade_list_is_paginated(client, seeded):
    response = client.get("/grades/")
    assert response.status_code == 200
    assert b"of 65" in response.data


def test_quick_grade_redirects_back_to_the_student(client, sample_ids, app):
    student_id, course_id = sample_ids
    response = client.post(
        "/grades/new",
        data={
            "student_id": student_id,
            "course_id": course_id,
            "exam_type": "CC",
            "score": "13",
            "next": f"/students/{student_id}",
        },
    )
    assert response.status_code == 302
    assert response.headers["Location"].endswith(f"/students/{student_id}")


def test_external_next_url_is_ignored(client, sample_ids):
    student_id, course_id = sample_ids
    response = client.post(
        "/grades/new",
        data={
            "student_id": student_id,
            "course_id": course_id,
            "exam_type": "TP",
            "score": "15",
            "next": "//evil.example/phishing",
        },
    )
    assert response.status_code == 302
    assert "evil.example" not in response.headers["Location"]


def test_invalid_exam_type_is_rejected(app, sample_ids):
    student_id, course_id = sample_ids
    with app.app_context():
        from app.services import grades
        from app.services.validation import ValidationError

        with pytest.raises(ValidationError):
            grades.create_grade(
                {"student_id": student_id, "course_id": course_id, "exam_type": "Oral", "score": 12}
            )
