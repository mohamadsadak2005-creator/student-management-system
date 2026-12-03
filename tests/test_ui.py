"""Tests for the printable transcript (US09)."""

from __future__ import annotations


def test_print_transcript(client, seeded):
    response = client.get("/students/1/print")
    assert response.status_code == 200
    assert b"Academic transcript" in response.data
    assert b"Amine" in response.data
    assert b"Print / Save as PDF" in response.data


def test_print_transcript_contains_every_course(client, sample_ids, app):
    student_id, course_id = sample_ids
    with app.app_context():
        from app.services import grades

        grades.create_grade({"student_id": student_id, "course_id": course_id, "exam_type": "Exam", "score": 15})

    response = client.get(f"/students/{student_id}/print")
    assert b"Algorithms and Data Structures" in response.data
    assert b"Weighted general average" in response.data


def test_print_unknown_student_returns_404(client):
    assert client.get("/students/4242/print").status_code == 404
