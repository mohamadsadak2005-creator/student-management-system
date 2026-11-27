"""Tests for the JSON API and the health endpoint (US08)."""

from __future__ import annotations


def test_api_students(client, seeded):
    response = client.get("/api/students?q=Benali")
    payload = response.get_json()
    assert response.status_code == 200
    assert payload["count"] == 1
    assert payload["items"][0]["last_name"] == "Benali"


def test_api_students_limit(client, seeded):
    payload = client.get("/api/students?limit=3").get_json()
    assert payload["count"] == 3


def test_api_student_details(client, seeded):
    from app.services import students as student_service

    with seeded.app_context():
        student_id = student_service.list_students()[0]["id"]

    response = client.get(f"/api/students/{student_id}")
    payload = response.get_json()
    assert response.status_code == 200
    assert "average" in payload
    assert payload["decision"] in {"Admitted", "Resit required", "No marks yet"}
    assert isinstance(payload["courses"], list)


def test_api_courses(client, seeded):
    payload = client.get("/api/courses").get_json()
    assert payload["count"] == 6
    assert payload["items"][0]["code"]


def test_api_unknown_student_returns_404(client):
    assert client.get("/api/students/9999").status_code == 404


def test_api_stats(client, seeded):
    payload = client.get("/api/stats").get_json()
    assert payload["students"] == 12
    assert payload["courses"] == 6
    assert payload["grades"] == 65
    assert len(payload["distribution"]) == 5


def test_health_endpoint(client):
    payload = client.get("/health").get_json()
    assert payload["status"] == "ok"
    assert payload["version"] == "1.0.0"


def test_api_search_groups_students_and_courses(client, seeded):
    payload = client.get("/api/search?q=Benali").get_json()
    assert payload["total"] >= 1
    assert payload["students"][0]["name"].endswith("Benali")
    assert payload["students"][0]["url"].startswith("/students/")


def test_api_search_requires_two_characters(client, seeded):
    payload = client.get("/api/search?q=b").get_json()
    assert payload["total"] == 0
    assert payload["students"] == [] and payload["courses"] == []


def test_favicon_redirects_to_svg(client):
    response = client.get("/favicon.ico")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/static/img/favicon.svg")
