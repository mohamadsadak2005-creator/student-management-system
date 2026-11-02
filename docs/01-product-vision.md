# Product Vision — Student Management System

## 1. Vision statement

> **For** the administrative staff and teachers of the Computer Science Department
> **who** need to manage student records, courses and academic results,
> **the** Student Management System **is** a lightweight web application
> **that** centralises registrations, the course catalogue and grade management in a single interface,
> **unlike** scattered spreadsheets and paper registers,
> **our product** guarantees data consistency, instant search and reliable academic averages.

## 2. Elevator pitch (30 seconds)

University staff currently maintain student lists, course catalogues and marks in separate
spreadsheets. Copies diverge, emails are duplicated and averages are recomputed by hand at the end
of each semester. The Student Management System replaces this with one small web application:
a student is registered once, grades are attached to a student **and** a course, and the weighted
average is computed automatically according to the official 40 % / 20 % / 40 % rule.

## 3. Target users (personas)

| Persona | Role | Main needs | Pain points today |
|---|---|---|---|
| **Hania, 38** | Department administrator | Register students, update records, manage the course catalogue | Duplicate registrations, outdated files |
| **Dr. Ouaar, 45** | Teacher | Enter CC, TP and exam marks quickly | Manual spreadsheets, calculation mistakes |
| **Amine, 21** | Student | Check marks and the semester average | Marks communicated late, no visibility |

## 4. Scope

### In scope (Sprint 1 and Sprint 2)

- Student registration with automatic academic number (`STU-YYYY-NNN`).
- Update and deletion of student records.
- Course catalogue (code, title, teacher, semester, credits).
- Grade entry per assessment type (CC 40 %, TP 20 %, final exam 40 %).
- Student transcript with weighted average and pass/resit decision.
- Global search across students and courses.
- Dashboard with key indicators (counts, average, pass rate, distribution).

### Out of scope (future releases)

- Authentication and role-based access control.
- Teacher self-service portal.
- PDF/Excel export and official transcripts.
- Email or SMS notifications.
- Multi-department / multi-university tenancy.

## 5. Success metrics

| Metric | Target | How it is measured |
|---|---|---|
| Time to register a student | < 60 seconds | Manual stopwatch during sprint review |
| Time to find a student | < 5 seconds | Global search demonstration |
| Calculation errors on averages | 0 | Unit tests on the averaging service |
| Automated test coverage of business rules | ≥ 80 % of services | `pytest` suite (40 tests) |
| Sprint commitment predictability | ≥ 90 % of points delivered | Sprint review comparison |

## 6. Constraints and assumptions

- The application runs locally (Flask development server) and in a single SQLite file: no external
  database server is required for the practical work.
- Academic rules: marks are out of 20, the pass mark is 10/20, weights are CC 40 %, TP 20 %, Exam 40 %.
- All team members have Python 3.10+ and Git installed.
- ClickUp hosts the backlog, the sprint board and the burndown; GitHub hosts the code and the reviews.

## 7. Definition of Done (summary)

A backlog item is *Done* when: the code is merged into `main` through a reviewed Pull Request,
the automated tests pass in CI, the acceptance criteria are demonstrated during the sprint review,
and the corresponding ClickUp task is moved to **Done**.
