"""Tests for the search feature (US06)."""

from __future__ import annotations


def test_search_by_last_name(client, seeded):
    response = client.get("/search?q=Benali")
    assert response.status_code == 200
    assert b"Benali" in response.data
    assert b"1 found" in response.data


def test_search_is_case_insensitive(client, seeded):
    response = client.get("/search?q=benali")
    assert b"Benali" in response.data


def test_search_by_email(client, seeded):
    response = client.get("/search?q=merabet@univ")
    assert b"Merabet" in response.data


def test_search_by_student_number(client, seeded):
    response = client.get("/search?q=STU-")
    assert b"Student" in response.data


def test_search_finds_courses(client, seeded):
    response = client.get("/search?q=CS101")
    assert b"Algorithms and Data Structures" in response.data


def test_search_without_query_shows_hint(client):
    response = client.get("/search")
    assert b"Start typing to search" in response.data


def test_filter_students_by_program(client, seeded):
    response = client.get("/students/?program=Software+Engineering")
    assert response.status_code == 200
    assert b"Software Engineering" in response.data


def test_search_returns_no_result_message(client, seeded):
    response = client.get("/search?q=zzzzz")
    assert b"No student matches" in response.data
    assert b"No course matches" in response.data
