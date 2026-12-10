# Sprint Simulation Report

Three iterations were simulated during the practical work. Sprint 1 and Sprint 2 last two weeks
each; Sprint 3 is a one-week hardening iteration decided during the Sprint 2 retrospective.

| Sprint | Dates | Goal | Committed | Delivered | Status |
|---|---|---|---|---|---|
| Sprint 1 | 02/11 → 13/11/2026 | Register students, record grades, manage the catalogue | 18 pts | 18 pts | Completed |
| Sprint 2 | 16/11 → 27/11/2026 | Consult results, edit records, search, dashboard | 16 pts | 16 pts | Completed |
| Sprint 3 | 30/11 → 04/12/2026 | User-experience hardening and data export | 5 pts | 5 pts | Completed |

---

## Sprint 1 — "A student can be registered and graded"

**Sprint Goal:** *As an administrator, I can register a student and, as a teacher, I can record the
marks of that student in a course.*

**Selected items:** US01 (5), US03 (8), US05 (5) — 18 points.

**Capacity:** 4 team members × 10 days × ~0.5 point/day = 20 points available; 18 committed (90 %).

### Daily Scrum log

| Day | Member | Done since yesterday | Planned today | Blockers |
|---|---|---|---|---|
| D1 | A. Benali | Project bootstrap, app factory, schema | Student model and validation | — |
| D1 | N. Boudjema | Design tokens, base layout | Form components | — |
| D1 | Y. Khelifi | ClickUp board, statuses, task templates | Sprint board review | ClickUp custom fields limited on the free plan → use tags |
| D1 | S. Merabet | Acceptance criteria for US01/US03 | Backlog refinement | — |
| D2 | A. Benali | Validation rules (email, age, year) | Registration form and list | — |
| D2 | N. Boudjema | Course model and CRUD design | Course screens | — |
| D2 | Y. Khelifi | Burndown data collection | Impediment log | — |
| D2 | S. Merabet | Reviewed the registration wording | Grade rules clarification | University weighting confirmed (40/20/40) |
| D3 | A. Benali | Registration form, automatic number | Duplicate email handling | — |
| D3 | N. Boudjema | Course list and form | Course validation tests | — |
| D3 | Y. Khelifi | Branch protection on `main` | PR template | GitHub protection requires admin rights → resolved |
| D3 | S. Merabet | Tested US01 manually | Demo scenario | — |
| D4 | A. Benali | Student list with filters | Grade service | Scope creep on filters → moved to Sprint 2 |
| D4 | N. Boudjema | Course tests (6) | Seed dataset | — |
| D4 | Y. Khelifi | Reviewed PR #1 | Environment documentation | — |
| D4 | S. Merabet | Accepted US01 | Prioritised grade rules | — |
| D5 | A. Benali | Grade service, 40/20/40 computation | Grade entry screen | Decimal comma parsing issue → fixed in the service |
| D5 | N. Boudjema | Seed data (12 students, 6 courses) | Course CRUD completion | — |
| D5 | Y. Khelifi | CI skeleton | Review PR #2 | — |
| D5 | S. Merabet | Validated the weighting rule | Sprint review preparation | — |
| D6 | A. Benali | Grade form with duplicate detection | Grade correction | — |
| D6 | N. Boudjema | Course screens tested | Documentation | — |
| D6 | Y. Khelifi | Review of PR #3 | Burndown update | — |
| D6 | S. Merabet | Acceptance tests US03 | — | — |
| D7 | A. Benali | Grade filters and tests | Refactor list queries | — |
| D7 | N. Boudjema | Course deletion with cascade | Seed reproducibility | — |
| D7 | Y. Khelifi | 60 % of tests green in CI | Test data fixture | SQLite in-memory vs file → switched to a temporary file |
| D7 | S. Merabet | Prepared the demo script | — | — |
| D8 | A. Benali | Refactor and docstrings | Bug fixing | — |
| D8 | N. Boudjema | Final course polish | Demo data verification | — |
| D8 | Y. Khelifi | CI green on all branches | Review checklist | — |
| D8 | S. Merabet | Reviewed the increment | — | — |
| D9 | A. Benali | Fixed two review comments | PR updates | — |
| D9 | N. Boudjema | Verified merge conflicts | — | Conflict on `routes/__init__.py` → resolved manually |
| D9 | Y. Khelifi | Prepared the review presentation | — | — |
| D9 | S. Merabet | Accepted US05 | — | — |
| D10 | Team | Sprint Review and Retrospective | Next sprint planning | — |

### Sprint Review (13/11/2026)

- **Demonstrated:** registration of a new student, automatic number `STU-2026-013`, duplicate email
  rejection, course creation, grade entry with immediate average.
- **Feedback from the Product Owner / teacher:**
  1. The transcript must be visible from the student file (became US04).
  2. Editing a student is essential (became US02).
  3. Searching by name is too slow with filters only (became US06).
- **Accepted:** US01, US03, US05 — 18/18 points.

### Sprint Retrospective

| What went well | What went wrong | Improvement action |
|---|---|---|
| Small, focused Pull Requests reviewed quickly | Conflicts on `routes/__init__.py` | Register blueprints once per branch and rebase before the PR |
| Business rules covered by unit tests early | Test database shared between tests | Isolate each test with a temporary SQLite file |
| ClickUp board kept up to date | ClickUp custom fields limited | Use tags + the description template for story points |
| Clear acceptance criteria | Decimal comma not handled | Add a parsing helper and a dedicated test |

---

## Sprint 2 — "Consult, correct and find"

**Sprint Goal:** *A student can consult a complete transcript, staff can correct records and find
any student or course in a few seconds.*

**Selected items:** US04 (5), US02 (3), US06 (3), US07 (3), US08 (2) — 16 points. Delivered 16.

### Daily Scrum summary

| Day | Progress | Blockers |
|---|---|---|
| D1 | Transcript query and weighted average designed; dashboard wireframes | — |
| D2 | Student file with per-course marks; edit form pre-filled | — |
| D3 | Edit service with email uniqueness; search SQL drafted | `LIKE` accent sensitivity noted |
| D4 | Global search page and top-bar field; dashboard aggregations | — |
| D5 | KPI cards and distribution chart; JSON API | — |
| D6 | Review of PR #4 and #5; fixes on the average rounding | Rounding rule clarified (2 decimals) |
| D7 | Review of PR #6; search tests | — |
| D8 | Dashboard with ranking and programme split; API tests | — |
| D9 | Final integration, seed data, screenshots | — |
| D10 | Sprint Review and Retrospective | — |

### Sprint Review (27/11/2026)

- **Demonstrated:** transcript with 40/20/40 average and *Admitted* decision, student edition,
  instant search, dashboard with the pass rate and the top five students, JSON API.
- **Feedback:**
  1. The interface is functional but visually plain; the teacher asks for a more modern, animated UI.
  2. Data must be exportable for the administration (Excel).
  3. A printable transcript is needed for the scholarship files.
- **Accepted:** all five stories — 16/16 points.

### Sprint Retrospective

| What went well | What went wrong | Improvement action |
|---|---|---|
| Velocity stable at 16–18 points | UI work always postponed | Reserve a dedicated hardening sprint (Sprint 3) |
| Strong test coverage of services | Screenshots taken manually | Script the screenshots for the report |
| API reused for the dashboard | No dark mode / accessibility review | Add colour-scheme support and focus states |

---

## Sprint 3 — "Experience hardening" (one week)

**Sprint Goal:** *The application looks professional, respects accessibility preferences and the
administration can export and print the data.*

| ID | Item | Points |
|---|---|---|
| US09 | Dark mode, motion design, brand identity, shortcuts, PWA shell, print-friendly transcript | 3 |
| US10 | CSV exports for students, courses and grades | 2 |

### Delivered

- Light/dark colour schemes persisted in `localStorage`, applied before the first paint.
- Motion design: staggered cards, animated counters, chart bars, hover elevation, reduced-motion support.
- Accessible focus rings, keyboard shortcut `/` for search, `Esc` to clear, skip link to the main content.
- Instant search dropdown with grouped results and a `Ctrl`/`Cmd` + `K` command palette.
- Sortable and paginated tables, quick-grade dialog, toast notifications and route progress bar.
- Dashboard completed with a pass-rate gauge, averages per programme and a recent-activity feed.
- Brand identity: SVG logo (mortarboard, open book, tassel) in the sidebar, footer, transcript and favicon.
- Warm brick / terracotta palette with espresso neutrals, covering both the light and dark themes.
- Keyboard shortcuts panel (`?`) and an offline-ready PWA shell (manifest, service worker, offline page).
- Print-optimised A4 transcript with the university header and signature block.
- CSV exports (UTF-8 BOM, `;` separator) with formula-injection protection.

### Sprint Review (04/12/2026)

Demonstration in both themes, PDF generation from the transcript page, and opening of the three CSV
files in Excel. All items accepted, no new backlog item created.

### Retrospective — actions for the next project

1. Automate visual regression (screenshot diff) in CI.
2. Add authentication before any real deployment.
3. Keep the same branch/PR discipline; it produced a readable history.

## Metrics summary

| Indicator | Value |
|---|---|
| Story points delivered | 39 / 39 (100 %) |
| Average velocity | 17 points / sprint |
| Pull Requests merged | 11 |
| Automated tests | 71 (all green) |
| Bugs found in review | 9 (all fixed before merge) |
| Merge conflicts | 1 (resolved) |
