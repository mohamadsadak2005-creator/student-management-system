# ClickUp Setup Guide — Student Management System

This guide reproduces, step by step, the Agile project used during the practical work.
The task data is provided in `docs/clickup-import.csv`; the board can also be recreated manually
in about ten minutes.

## 1. Workspace and space

1. Create a workspace named **SMS — Agile TP8** (or use the university workspace).
2. Create a **Space** named `Student Management System`.
3. Inside the space, create two folders/lists:
   - **Product Backlog** (list of all user stories, ordered by priority);
   - **Sprint Board** (the current sprint, displayed as a Kanban board).

## 2. Statuses

Configure the list statuses exactly as follows (they map to the Git lifecycle):

| Order | Status | Colour | Meaning |
|---|---|---|---|
| 1 | Backlog | Grey | Not selected for a sprint |
| 2 | To Do | Blue | Committed, not started |
| 3 | In Progress | Purple | Branch created, code being written |
| 4 | Testing | Amber | Pull Request opened, review + CI |
| 5 | Done | Green | Merged into `main`, demonstrated |

## 3. Custom fields

| Field | Type | Values |
|---|---|---|
| Story Points | Number | 1, 2, 3, 5, 8, 13 |
| Sprint | Dropdown | Sprint 1, Sprint 2, Sprint 3 |
| User Story ID | Text | US01 … US10 |
| Priority | ClickUp native | High / Normal / Low (or Urgent/High/Normal/Low) |
| Due Date | Date | End of the sprint |
| Acceptance Criteria | Text (long) | Copied from `docs/02-user-stories.md` |

## 4. Import the tasks

1. In the **Product Backlog** list, click `…` → **Import** → **CSV**.
2. Upload `docs/clickup-import.csv`.
3. Map the columns: Task Name → Name, Description → Description, Status → Status,
   Priority → Priority, Assignee → Assignee, Due Date → Due date, Sprint → custom field,
   Story Points → custom field, Tags → Tags.
4. Start the import. The ten tasks US01–US10 are created.

## 5. Views to create

| View | Type | Configuration |
|---|---|---|
| **Backlog** | List | Group by Sprint, sort by Priority, show Story Points |
| **Sprint Board** | Board | Group by Status, filter `Sprint = current`, swimlanes by Assignee |
| **Burndown** | Line/Chart | Story Points remaining per day (Sprint 1 data in `docs/03-product-backlog.md`) |
| **Timeline** | Gantt | Due dates per sprint |
| **Dashboard** | Dashboard | Cards: tasks by status, points per sprint, workload per assignee |

## 6. Automation suggestions

- When the status becomes **Testing**, add a comment: “Open the Pull Request and request a review”.
- When a task is moved to **Done**, clear the assignee to signal that it is closed.
- Create a recurring task “Daily Scrum notes” every working day at 09:00.

## 7. Expected final state

| Status | Tasks |
|---|---|
| Backlog | 0 |
| To Do | 0 |
| In Progress | 0 |
| Testing | 0 |
| Done | 10 (US01–US10) |

The burndown of Sprint 1 falls from 18 points to 0 in ten working days, matching the data used in
`docs/05-sprint-report.md` and in the report.
