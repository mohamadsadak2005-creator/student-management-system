"""Tests for the student edition feature (US02)."""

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


def test_edit_student(client, app):
    client.post("/students/new", data=VALID_STUDENT)
    with app.app_context():
        from app.services import students

        student_id = students.list_students()[0]["id"]

    response = client.post(
        f"/students/{student_id}/edit",
        data=dict(VALID_STUDENT, last_name="Benali-Test", program="Computer Science"),
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Student information updated" in response.data

    with app.app_context():
        from app.services import students

        student = students.get_student(student_id)
        assert student["last_name"] == "Benali-Test"
        assert student["program"] == "Computer Science"


def test_edit_form_is_prefilled(client):
    client.post("/students/new", data=VALID_STUDENT)
    from app.services import students

    with client.application.app_context():
        student_id = students.list_students()[0]["id"]

    response = client.get(f"/students/{student_id}/edit")
    assert b"amine.benali@univ-biskra.dz" in response.data


def test_edit_rejects_email_of_another_student(client, app):
    client.post("/students/new", data=VALID_STUDENT)
    client.post("/students/new", data=dict(VALID_STUDENT, email="sara@univ-biskra.dz"))

    with app.app_context():
        from app.services import students

        rows = students.list_students()
        first = next(row for row in rows if row["email"] == "amine.benali@univ-biskra.dz")

    response = client.post(
        f"/students/{first['id']}/edit",
        data=dict(VALID_STUDENT, email="sara@univ-biskra.dz"),
    )
    assert b"already registered" in response.data


def test_edit_unknown_student_returns_404(client):
    assert client.get("/students/4242/edit").status_code == 404
