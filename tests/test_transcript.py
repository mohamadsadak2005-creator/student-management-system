"""Tests for the student transcript and the weighted average (US04)."""

from __future__ import annotations


def test_transcript_page_displays_average(client, sample_ids, app):
    student_id, course_id = sample_ids
    with app.app_context():
        from app.services import grades

        grades.create_grade({"student_id": student_id, "course_id": course_id, "exam_type": "Exam", "score": 17})

    response = client.get(f"/students/{student_id}")
    assert response.status_code == 200
    assert b"Academic summary" in response.data
    assert b"Admitted" in response.data
    assert b"Database" not in response.data


def test_report_groups_marks_per_course(app, sample_ids):
    student_id, course_id = sample_ids
    with app.app_context():
        from app.services import grades

        grades.create_grade({"student_id": student_id, "course_id": course_id, "exam_type": "CC", "score": 11})
        grades.create_grade({"student_id": student_id, "course_id": course_id, "exam_type": "TP", "score": 13})

        report = grades.student_report(student_id)
        assert len(report["courses"]) == 1
        course = report["courses"][0]
        assert course["code"] == "CS101"
        assert course["scores"]["CC"] == 11
        assert course["scores"]["Exam"] is None
        assert course["average"] == 11.67
        assert report["credits"] == 6


def test_report_without_marks_has_no_average(app, sample_ids):
    student_id, _ = sample_ids
    with app.app_context():
        from app.services import grades

        report = grades.student_report(student_id)
        assert report["average"] is None
        assert report["decision"] == "No marks yet"
        assert report["courses"] == []


def test_report_of_unknown_student(app):
    import pytest

    with app.app_context():
        from app.services import grades

        with pytest.raises(LookupError):
            grades.student_report(99999)
