# User Stories

Format: **As a** *[user]*, **I want** *[functionality]*, **so that** *[benefit]*.

Priorities follow MoSCoW. Estimation uses Planning Poker with the Fibonacci scale
(1, 2, 3, 5, 8, 13).

## 1. Story map (summary table)

| ID | User story | Priority | Points | Sprint | Status |
|---|---|---|---|---|---|
| US01 | As an administrator, I want to add a student so that student information is recorded. | Must (High) | 5 | Sprint 1 | Done |
| US02 | As an administrator, I want to modify student information so that records remain up to date. | Should (Medium) | 3 | Sprint 2 | Done |
| US03 | As a teacher, I want to add grades so that student results can be managed. | Must (High) | 8 | Sprint 1 | Done |
| US04 | As a student, I want to view my grades so that I can monitor my results. | Must (High) | 5 | Sprint 2 | Done |
| US05 | As an administrator, I want to manage courses so that courses remain organised. | Should (Medium) | 5 | Sprint 1 | Done |
| US06 | As a user, I want to search for a student so that I can quickly find information. | Could (Low) | 3 | Sprint 2 | Done |
| US07 | As a head of department, I want a dashboard of key indicators so that I can monitor the semester at a glance. | Should (Medium) | 3 | Sprint 2 | Done |
| US08 | As a developer, I want a read-only JSON API so that results can be reused by other tools. | Could (Low) | 2 | Sprint 2 | Done |
| US09 | As a user, I want a professional and accessible interface (dark mode, motion, printable transcript) so that the application is comfortable and usable in real conditions. | Should (Medium) | 3 | Sprint 3 | Done |
| US10 | As an administrator, I want to export the data to CSV so that it can be reused in Excel. | Should (Medium) | 2 | Sprint 3 | Done |

**Sprint 1 commitment:** 18 points. **Sprint 2 commitment:** 16 points. **Sprint 3 commitment:** 5 points.
**Total:** 39 points.

## 2. Acceptance criteria

### US01 — Add a student (5 points)

> As an administrator, I want to add a student so that student information is recorded.

- **Given** I am on the registration form,
  **when** I submit first name, last name, a unique valid email, a programme and an enrollment year,
  **then** the student is created and I am redirected to the student file.
- The academic number is generated automatically in the form `STU-YYYY-NNN`.
- **Given** an invalid email or a duplicate email,
  **then** the form is displayed again with an explicit error message and the data is preserved.
- **Given** a date of birth younger than 15 years,
  **then** the registration is refused.

### US02 — Modify a student (3 points)

> As an administrator, I want to modify student information so that records remain up to date.

- The edit form is pre-filled with the current values.
- Only the modified fields are changed; `updated_at` is refreshed.
- A duplicate email belonging to another student is rejected.
- A confirmation message is displayed after saving.

### US03 — Add grades (8 points)

> As a teacher, I want to add grades so that student results can be managed.

- I select a student, a course, an assessment type (CC, TP, Exam) and a score.
- The score must be between 0 and 20 (comma separator accepted: `12,5`).
- One mark per (student, course, assessment type) is allowed; duplicates are rejected.
- The course average is recomputed immediately (40 % CC, 20 % TP, 40 % Exam).

### US04 — View grades (5 points)

> As a student, I want to view my grades so that I can monitor my results.

- The student file lists every course with the CC, TP and exam marks.
- The weighted course average and the general weighted average are displayed.
- The decision (*Admitted* / *Resit required*) is shown as a badge.
- A course without any mark is displayed as *Pending* instead of zero.

### US05 — Manage courses (5 points)

> As an administrator, I want to manage courses so that courses remain organised.

- Create, update and delete a course (code, title, teacher, semester, credits).
- The course code is unique and follows the `CS101` pattern.
- Deleting a course deletes its grades (confirmed by a dialog).
- Credits must be between 1 and 10.

### US06 — Search a student (3 points)

> As a user, I want to search for a student so that I can quickly find information.

- Search is case-insensitive and covers first name, last name, email, academic number and programme.
- Results are displayed in less than one second on the demonstration dataset.
- The same search box is available in the top bar of every page.
- Courses are searched by code, title and teacher.

### US07 — Dashboard indicators (3 points)

> As a head of department, I want a dashboard of key indicators so that I can monitor the semester.

- Four indicators: number of students, courses, grades and general average with pass rate.
- Distribution of marks in five bands.
- Top five students by weighted average.
- Latest registrations and number of students per programme.

### US08 — JSON API (2 points)

> As a developer, I want a read-only JSON API so that results can be reused by other tools.

- `GET /api/students?q=` returns the matching students.
- `GET /api/students/<id>` returns the profile, the average and the decision.
- `GET /api/stats` returns the dashboard indicators.
- Unknown resources return HTTP 404 with a JSON body.

### US09 — Professional and accessible interface (3 points)

> As a user, I want a professional and accessible interface so that the application is comfortable
> to use in real conditions.

- Light and dark colour schemes, persisted between sessions and applied before the first paint.
- A professional SVG brand identity (logo, favicon, app icons, social card) used in the sidebar, footer and transcript.
- Animated entrances, counters and distribution bars; the animations are disabled when the operating
  system requests reduced motion.
- Visible focus rings, a skip link, semantic labels and a `/` keyboard shortcut to focus the search field.
- Instant search dropdown (grouped students/courses) and a `Ctrl`/`Cmd` + `K` command palette.
- A keyboard shortcuts panel (`?`) documenting every power-user shortcut.
- Sortable, paginated tables and a quick-grade modal that returns to the student file after saving.
- The student transcript is printable (A4, university header, signature block) and can be saved as PDF.
- An installable PWA shell (manifest, icons, service worker) with a branded offline fallback page.
- The layout remains usable from 360 px to 1440 px.

### US10 — CSV export (2 points)

> As an administrator, I want to export the data to CSV so that it can be reused in Excel.

- Students, courses and grades are exported with a dated file name.
- The file is UTF-8 with a BOM and a semicolon separator so Excel displays accents correctly.
- Cells starting with `=`, `+`, `-` or `@` are neutralised to prevent formula injection.

## 3. Definition of Ready

A story can enter a sprint only if it has: a clear user value, acceptance criteria, an estimate,
a priority, a task breakdown in ClickUp, and no unresolved dependency.
