"""Tests for the dashboard indicators (US07)."""

from __future__ import annotations


def test_dashboard_is_available(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Academic dashboard" in response.data


def test_dashboard_empty_state(client):
    response = client.get("/")
    assert b"No student yet" in response.data


def test_dashboard_shows_indicators(client, seeded):
    response = client.get("/")
    assert b"Registered students" in response.data
    assert b"Top students" in response.data
    assert b"Grade distribution" in response.data


def test_dashboard_analytics_are_consistent(seeded):
    with seeded.app_context():
        from app.services import analytics

        stats = analytics.dashboard()
        assert stats["students"] == 12
        assert stats["courses"] == 6
        assert stats["grades"] == 65
        assert 0 <= stats["pass_rate"] <= 100
        assert sum(band["count"] for band in stats["distribution"]) == 65
        assert len(stats["top"]) <= 5
        assert stats["top"] == sorted(stats["top"], key=lambda item: item["average"], reverse=True)


def test_global_average_matches_marks(seeded):
    with seeded.app_context():
        from app.services import analytics, grades

        scores = [row["score"] for row in grades.list_grades()]
        expected = round(sum(scores) / len(scores), 2)
        assert analytics.global_average() == expected


def test_dashboard_pass_statistics_and_activity(seeded):
    with seeded.app_context():
        from app.services import analytics

        stats = analytics.dashboard()
        assert stats["pass_stats"]["total"] == 65
        assert stats["pass_stats"]["passed"] + stats["pass_stats"]["failed"] == 65
        assert 0 <= stats["pass_stats"]["rate"] <= 100

        assert len(stats["recent_grades"]) == 6
        assert len(stats["program_averages"]) == 5
        assert all(row["average"] is not None for row in stats["program_averages"])
        assert all(row["pass_rate"] is not None for row in stats["program_averages"])
        assert sum(row["total"] for row in stats["assessment_mix"]) == 65
        assert 0 <= stats["at_risk"]["count"] <= 12
