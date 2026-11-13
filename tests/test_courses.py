"""Tests for the course catalogue (US05)."""

from __future__ import annotations

import pytest

VALID_COURSE = {
    "code": "CS101",
    "title": "Algorithms and Data Structures",
    "teacher": "Dr. H. Ouaar",
    "semester": "S1",
    "credits": "6",
}


def test_create_course(client, app):
    response = client.post("/courses/new", data=VALID_COURSE, follow_redirects=True)
    assert response.status_code == 200
    assert b"Course created successfully" in response.data

    with app.app_context():
        from app.services import courses

        course = courses.list_courses()[0]
        assert course["code"] == "CS101"
        assert course["credits"] == 6


def test_course_code_format_is_validated(client):
    response = client.post("/courses/new", data=dict(VALID_COURSE, code="abc"))
    assert b"2-4 letters followed by 3 digits" in response.data


def test_duplicate_course_code_is_rejected(client):
    client.post("/courses/new", data=VALID_COURSE)
    response = client.post("/courses/new", data=VALID_COURSE)
    assert b"already exists" in response.data


def test_invalid_semester_is_rejected(client):
    response = client.post("/courses/new", data=dict(VALID_COURSE, semester="S9"))
    assert b"Select a valid semester" in response.data


def test_update_course(client, app):
    client.post("/courses/new", data=VALID_COURSE)

    with app.app_context():
        from app.services import courses

        course_id = courses.list_courses()[0]["id"]

    response = client.post(
        f"/courses/{course_id}/edit",
        data=dict(VALID_COURSE, title="Advanced Algorithms", credits="5"),
        follow_redirects=True,
    )
    assert b"Course updated successfully" in response.data

    with app.app_context():
        from app.services import courses

        course = courses.get_course(course_id)
        assert course["title"] == "Advanced Algorithms"
        assert course["credits"] == 5


def test_delete_course(client, app):
    client.post("/courses/new", data=VALID_COURSE)

    with app.app_context():
        from app.services import courses

        course_id = courses.list_courses()[0]["id"]

    client.post(f"/courses/{course_id}/delete", follow_redirects=True)

    with app.app_context():
        from app.services import courses

        assert courses.count_courses() == 0


def test_service_raises_on_bad_credits(app):
    with app.app_context():
        from app.services import courses
        from app.services.validation import ValidationError

        with pytest.raises(ValidationError):
            courses.create_course(dict(VALID_COURSE, credits=25))
