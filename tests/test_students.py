"""Tests for the student registry (US01)."""

from __future__ import annotations


VALID_STUDENT = {
    "first_name": "Amine",
    "last_name": "Benali",
    "email": "amine.benali@univ-biskra.dz",
    "program": "Software Engineering",
    "enrollment_year": "2024",
    "date_of_birth": "2002-04-18",
    "phone": "0550 11 22 33",
    "status": "Active",
}


def test_list_is_empty_at_start(client):
    response = client.get("/students/")
    assert response.status_code == 200
    assert b"No student found" in response.data


def test_register_student(client, app):
    response = client.post("/students/new", data=VALID_STUDENT, follow_redirects=True)
    assert response.status_code == 200
    assert b"Student registered successfully" in response.data

    with app.app_context():
        from app.services import students

        assert students.count_students() == 1
        student = students.list_students()[0]
        assert student["email"] == "amine.benali@univ-biskra.dz"
        assert student["student_number"].startswith("STU-")


def test_student_numbers_are_sequential(client, app):
    client.post("/students/new", data=VALID_STUDENT)
    second = dict(VALID_STUDENT, email="sara.merabet@univ-biskra.dz")
    client.post("/students/new", data=second)

    with app.app_context():
        from app.services import students

        numbers = [row["student_number"] for row in students.list_students()]
        assert numbers[0].endswith("001")
        assert numbers[1].endswith("002")


def test_invalid_email_is_rejected(client, app):
    payload = dict(VALID_STUDENT, email="not-an-email")
    response = client.post("/students/new", data=payload)
    assert response.status_code == 200
    assert b"Invalid email address" in response.data

    with app.app_context():
        from app.services import students

        assert students.count_students() == 0


def test_duplicate_email_is_rejected(client):
    client.post("/students/new", data=VALID_STUDENT)
    response = client.post("/students/new", data=VALID_STUDENT)
    assert b"already registered" in response.data


def test_underage_student_is_rejected(client):
    payload = dict(VALID_STUDENT, date_of_birth="2020-01-01")
    response = client.post("/students/new", data=payload)
    assert b"at least 15 years old" in response.data


def test_enrollment_year_cannot_be_in_the_future(client):
    payload = dict(VALID_STUDENT, enrollment_year="2099")
    response = client.post("/students/new", data=payload)
    assert b"Year must be between" in response.data


def test_delete_student(client, app):
    client.post("/students/new", data=VALID_STUDENT)
    with app.app_context():
        from app.services import students

        student_id = students.list_students()[0]["id"]

    client.post(f"/students/{student_id}/delete", follow_redirects=True)

    with app.app_context():
        from app.services import students

        assert students.count_students() == 0


def test_unknown_student_returns_404(client):
    assert client.get("/students/9999").status_code == 404


def test_student_list_is_paginated(client, seeded):
    first_page = client.get("/students/")
    assert b"Showing 1" in first_page.data
    assert b"of 12" in first_page.data

    second_page = client.get("/students/?page=2")
    assert b"Showing 11" in second_page.data


def test_student_list_sorting(seeded):
    with seeded.app_context():
        from app.services import students

        years = [row["enrollment_year"] for row in students.list_students(sort="year", direction="desc")]
        assert years == sorted(years, reverse=True)

        names = [row["last_name"].lower() for row in students.list_students(sort="name")]
        assert names == sorted(names)


def test_student_list_rejects_unknown_sort_field(client, seeded):
    response = client.get("/students/?sort=;DROP+TABLE+students")
    assert response.status_code == 200
