# Test Strategy and Results

## 1. Approach

The project follows the test pyramid: most checks are fast unit tests on the service layer, completed
by integration tests that exercise the HTTP routes through the Flask test client.

| Level | Scope | Tool |
|---|---|---|
| Unit | Validation rules, weighted average, academic number | `pytest` |
| Integration | Routes, forms, redirects, flash messages, CSV responses | Flask `test_client` |
| Manual | UI, dark mode, print layout, Excel opening of the CSV | Chrome, Excel |

## 2. Test suite

| File | Feature | Tests |
|---|---|---|
| `tests/test_students.py` | US01 registration, validation, listing, sorting | 12 |
| `tests/test_students_edit.py` | US02 edition and email uniqueness | 4 |
| `tests/test_courses.py` | US05 catalogue | 7 |
| `tests/test_grades.py` | US03 capture, weighting, correction, pagination, redirect safety | 13 |
| `tests/test_transcript.py` | US04 transcript and decisions | 4 |
| `tests/test_search.py` | US06 search and filters | 8 |
| `tests/test_dashboard.py` | US07 indicators, gauges and activity feed | 6 |
| `tests/test_api.py` | US08 JSON API, health, instant search, favicon | 10 |
| `tests/test_ui.py` | US09 printable transcript and accessibility hooks | 3 |
| `tests/test_export.py` | US10 CSV exports | 4 |
| **Total** | | **71** |

Each test runs against an isolated SQLite file created in a temporary directory, so the developer
database is never modified and tests can run in any order.

## 3. Execution

```bash
pip install -r requirements-dev.txt
pytest
```

Result on the final increment:

```
......................................................................  [100%]
71 passed in 20.6s
```

## 4. What is covered

- Required fields, email format and uniqueness, age and enrollment-year bounds.
- Course code format (`CS101`), credits range, semester values, duplicate code.
- Score range 0–20, decimal comma, duplicate assessment, unknown student/course.
- Weighted average 40/20/40, re-normalisation when a component is missing, pass/resit decision.
- Case-insensitive search on names, emails, academic numbers and course codes.
- Dashboard aggregations consistent with the raw marks (pass rate, programme averages, activity feed).
- Sorting and pagination of the student and grade tables, including rejection of unknown sort keys.
- Instant-search JSON endpoint and open-redirect protection of the quick-grade dialog.
- CSV header, encoding, content and formula-injection neutralisation.
- HTTP 404 for unknown student, grade or transcript.

## 5. Not covered (and why)

| Area | Reason | Planned action |
|---|---|---|
| Authentication | Out of scope of the practical work | Sprint 4 |
| JavaScript behaviour | No browser automation in the student environment | Manual checklist |
| Visual regression | Time-boxed TP | Screenshot diff in CI (future) |
| Performance | Dataset limited to a few hundred rows | Load test with 10 000 students |

## 6. Continuous Integration

`.github/workflows/ci.yml` runs the suite on every push and every Pull Request:

```yaml
- uses: actions/checkout@v4
- uses: actions/setup-python@v5
  with: { python-version: "3.12" }
- run: pip install -r requirements-dev.txt
- run: pytest -q
```

A Pull Request cannot be merged while the workflow fails.
