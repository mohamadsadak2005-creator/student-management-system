<p align="center">
  <img src="docs/logo.svg" width="96" height="96" alt="Student Management System logo">
</p>

# Student Management System

> Practical Work No. 8 — **Integrated Agile Project Management with Git, GitHub, Scrum and ClickUp**  
> Mohamed Khider University of Biskra — Computer Science Department — Agile Management Methods

![CI](https://github.com/tp8-agile/student-management-system/actions/workflows/ci.yml/badge.svg)
![tests](https://img.shields.io/badge/tests-71%20passing-brightgreen)
![python](https://img.shields.io/badge/python-3.10%2B-blue)
![flask](https://img.shields.io/badge/flask-3.1-black)
![license](https://img.shields.io/badge/license-MIT-green)

A small, complete **Student Management System** built with Flask and SQLite to demonstrate the
integration of the three Agile pillars of the module:

| Pillar | Usage in this project |
|---|---|
| **Scrum** | 3 sprints, roles, ceremonies, story points, burndown, retrospective |
| **ClickUp** | Product backlog, sprint board, custom fields, imports (`docs/clickup-import.csv`) |
| **Git / GitHub** | 11 feature branches, 11 reviewed Pull Requests, tags, CI pipeline |

![Dashboard](docs/screenshots/dashboard.png)

## Features

- **Students** — registration with automatic number `STU-YYYY-NNN`, validation, edition, deletion, search, CSV export.
- **Courses** — catalogue (code, title, teacher, semester, credits) with CRUD, filters and CSV export.
- **Grades** — CC 40 % / TP 20 % / Exam 40 %, duplicate control, correction, filters and CSV export.
- **Transcript** — per-course marks, weighted average, credits earned, *Admitted* / *Resit required* decision, A4 print layout.
- **Dashboard** — pass-rate gauge, KPI cards with animated counters, mark distribution, average per programme, pass rate per course, average by assessment type, top five students, recent activity and latest registrations.
- **API** — read-only JSON endpoints (`/api/students`, `/api/students/<id>`, `/api/courses`, `/api/search`, `/api/stats`).
- **Productivity** — instant search dropdown, `Ctrl`/`Cmd` + `K` command palette, `?` shortcuts panel, sortable and paginated tables, quick-grade modal, toast notifications.
- **UX** — light/dark theme (persisted), motion design with `prefers-reduced-motion` support,
  keyboard shortcut `/`, accessible focus states, skip link, responsive layout, installable PWA shell
  with a branded offline fallback.

| Light theme | Dark theme |
|---|---|
| ![Light](docs/screenshots/dashboard.png) | ![Dark](docs/screenshots/dashboard-dark.png) |

| Student file | Printable transcript |
|---|---|
| ![Student](docs/screenshots/student-detail.png) | ![Transcript](docs/screenshots/transcript.png) |

| Command palette | Quick grade dialog |
|---|---|
| ![Palette](docs/screenshots/command-palette.png) | ![Quick grade](docs/screenshots/quick-grade.png) |

## Architecture

```
student-management-system/
├── app/
│   ├── __init__.py          # application factory, filters, error handlers
│   ├── database.py          # SQLite connection lifecycle
│   ├── schema.sql           # tables, constraints, indexes
│   ├── cli.py               # init-db / reset-db / seed / stats
│   ├── seed_data.py         # deterministic demo dataset
│   ├── services/            # business rules (validation, students, courses, grades, analytics)
│   ├── routes/              # blueprints (main, students, courses, grades, search, api, export)
│   ├── templates/           # Jinja2 views
│   └── static/              # design system (CSS), progressive JS, icons
├── tests/                   # 71 pytest tests
├── docs/                    # Agile artefacts, sprint report, ClickUp guide
├── .github/                 # CI workflow, PR and issue templates
├── config.py                # development / testing / production configuration
├── run.py                   # development server + Flask CLI entry point
└── seed.py                  # convenience script to load the demo data
```

### Data model

```mermaid
erDiagram
    STUDENTS ||--o{ GRADES : receives
    COURSES  ||--o{ GRADES : contains
    STUDENTS { int id PK, text student_number UK, text first_name, text last_name,
               text email UK, text program, int enrollment_year, text status }
    COURSES  { int id PK, text code UK, text title, text teacher, text semester, int credits }
    GRADES   { int id PK, int student_id FK, int course_id FK, text exam_type, real score }
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows
pip install -r requirements.txt

python seed.py                    # 12 students, 6 courses, 65 grades
python run.py                     # http://127.0.0.1:5000
```

Flask CLI:

```bash
flask --app run:app init-db
flask --app run:app seed
flask --app run:app stats
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

```
71 passed in 20s
```

The suite covers validation, weighted averages, search, dashboard aggregations, JSON API and CSV
exports. Each test runs on an isolated temporary database (see `tests/conftest.py`).

## JSON API

| Endpoint | Description |
|---|---|
| `GET /health` | Liveness probe with the application version |
| `GET /api/students?q=&limit=` | Search students |
| `GET /api/students/<id>` | Profile, average, decision and per-course marks |
| `GET /api/courses?q=` | Course catalogue |
| `GET /api/search?q=` | Grouped instant-search results (students + courses) |
| `GET /api/stats` | Dashboard indicators |
| `GET /export/students.csv` | CSV export (UTF-8 BOM, `;`) |
| `GET /export/courses.csv` | Course catalogue export |
| `GET /export/grades.csv` | All marks export |

## Agile artefacts

| Document | Content |
|---|---|
| [`docs/01-product-vision.md`](docs/01-product-vision.md) | Vision, personas, scope, success metrics |
| [`docs/02-user-stories.md`](docs/02-user-stories.md) | 10 user stories with acceptance criteria |
| [`docs/03-product-backlog.md`](docs/03-product-backlog.md) | Prioritised backlog, estimates, burndown |
| [`docs/04-scrum-roles.md`](docs/04-scrum-roles.md) | Roles, ceremonies, working agreements |
| [`docs/05-sprint-report.md`](docs/05-sprint-report.md) | Sprint simulations, reviews, retrospectives |
| [`docs/06-git-workflow.md`](docs/06-git-workflow.md) | Branching model, commit convention, PR log |
| [`docs/07-tools-integration.md`](docs/07-tools-integration.md) | Scrum ↔ ClickUp ↔ Git ↔ GitHub traceability |
| [`docs/08-testing.md`](docs/08-testing.md) | Test strategy and results |
| [`docs/clickup-setup-guide.md`](docs/clickup-setup-guide.md) | Reproduce the ClickUp workspace |
| [`docs/clickup-import.csv`](docs/clickup-import.csv) | Import file for the 10 backlog tasks |

## Git history

```bash
git log --graph --oneline --decorate --all
git tag
```

| Tag | Increment |
|---|---|
| `v0.1.0-sprint1` | Registration, grade capture, course catalogue |
| `v0.2.0-sprint2` | Transcript, edition, search, dashboard, API |
| `v1.0.0` | UI hardening, exports, documentation, CI |

## Team

| Role | Member |
|---|---|
| Product Owner | Sara Merabet |
| Scrum Master | Yacine Khelifi |
| Developer | Amine Benali |
| Developer | Nour Boudjema |

> Names and e-mail addresses are placeholders to be replaced by the members of the group.

## License

MIT — see [LICENSE](LICENSE).
