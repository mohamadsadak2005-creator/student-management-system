# Product Backlog

The backlog is maintained in ClickUp (list **Product Backlog**) and mirrored here for the report.
Estimates are in story points (Fibonacci scale).

## 1. Prioritised backlog

| Order | ID | Product backlog item | Priority | Points | Sprint | Owner | Status |
|---|---|---|---|---|---|---|---|
| 1 | US01 | Add a student (registration + automatic number) | High | 5 | Sprint 1 | Amine Benali | Done |
| 2 | US03 | Add grades (CC / TP / Exam) | High | 8 | Sprint 1 | Amine Benali | Done |
| 3 | US05 | Manage courses (CRUD catalogue) | Medium | 5 | Sprint 1 | Nour Boudjema | Done |
| 4 | US04 | View grades and transcript | High | 5 | Sprint 2 | Nour Boudjema | Done |
| 5 | US02 | Modify student information | Medium | 3 | Sprint 2 | Nour Boudjema | Done |
| 6 | US06 | Search students and courses | Low | 3 | Sprint 2 | Yacine Khelifi | Done |
| 7 | US07 | Dashboard indicators | Medium | 3 | Sprint 2 | Sara Merabet | Done |
| 8 | US08 | Read-only JSON API | Low | 2 | Sprint 2 | Yacine Khelifi | Done |
| 9 | US09 | UI hardening, brand identity, shortcuts, PWA shell, printable transcript | Medium | 3 | Sprint 3 | Amine Benali | Done |
| 10 | US10 | CSV exports | Medium | 2 | Sprint 3 | Nour Boudjema | Done |

**Total:** 39 story points over three sprints (18 + 16 + 5).

## 2. Task breakdown (ClickUp subtasks)

| Story | Technical tasks | Points |
|---|---|---|
| US01 | Database schema · validation service · registration form · student list · tests | 5 |
| US03 | Grade model · service with weights · entry form · duplicate check · tests | 8 |
| US05 | Course model · CRUD service · list/form screens · tests | 5 |
| US04 | Transcript query · weighted average · student page · decision badge · tests | 5 |
| US02 | Edit form pre-filled · update service · uniqueness check · tests | 3 |
| US06 | Search query (students + courses) · global search bar · results page · tests | 3 |
| US07 | Aggregation service · KPI cards · distribution chart · ranking | 3 |
| US08 | API blueprint · JSON serialisation · 404 handling · tests | 2 |
| US09 | Design tokens (light/dark) · motion design · brand identity · keyboard shortcuts · PWA shell · print layout · accessibility · tests | 3 |
| US10 | CSV writers · export routes · Excel encoding · injection guard · tests | 2 |

## 3. Backlog refinement notes

- **US01** was split from "manage students": modification (US02) was postponed to Sprint 2 to keep
  Sprint 1 focused on the registration path.
- **US03** is the largest item (8 points). It was kept whole because the computation rule
  (40/20/40) must be delivered together with the capture form.
- **US06** was estimated at 3 points because SQL `LIKE` queries are sufficient for the expected
  volume (a few hundred students).
- Deferred items (not scheduled): authentication, PDF transcript, email notifications, Excel import.

## 4. Burndown data (Sprint 1)

| Day | Remaining points (ideal) | Remaining points (real) |
|---|---|---|
| D0 | 18 | 18 |
| D1 | 16.2 | 18 |
| D2 | 14.4 | 15 |
| D3 | 12.6 | 13 |
| D4 | 10.8 | 13 |
| D5 | 9.0 | 10 |
| D6 | 7.2 | 7 |
| D7 | 5.4 | 5 |
| D8 | 3.6 | 5 |
| D9 | 1.8 | 2 |
| D10 | 0 | 0 |

## 5. Velocity

| Sprint | Committed | Delivered | Velocity |
|---|---|---|---|
| Sprint 1 | 18 | 18 | 18 points |
| Sprint 2 | 16 | 16 | 16 points |
| Sprint 3 | 5 | 5 | 5 points (one-week sprint) |

Average velocity: **17 points per two-week sprint**. The team will commit to 16–18 points for the
next iteration.
