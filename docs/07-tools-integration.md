# Integration of Scrum, ClickUp, Git and GitHub

## 1. Role of each tool

| Tool / practice | Main role in the project |
|---|---|
| **Scrum** | Organises the Agile process: roles, ceremonies, increments, inspection and adaptation. |
| **ClickUp** | Single source of truth for the Product Backlog, the Sprint backlog, the board, estimates and the burndown. |
| **Git** | Records the history of the source code locally, isolates features in branches and enables rollback. |
| **GitHub** | Hosts the remote repository, supports collaboration (collaborators), Pull Requests, reviews and CI. |
| **Pull Request** | Turns a branch into a reviewed, tested and traceable integration into `main`. |

## 2. End-to-end traceability

The same identifier is used from the backlog to the merged code:

```
ClickUp task US01  →  branch feature/US01-student-registration
                   →  commits "feat(students): ... (US01)"
                   →  Pull Request #1 "feat(students): student registration (US01)"
                   →  review by Y. Khelifi (2 comments)
                   →  merge commit "Merge pull request #1 ..."
                   →  task moved to Done, 5 story points burned
```

### Traceability matrix

| Story | ClickUp task | Branch | Pull Request | Tests |
|---|---|---|---|---|
| US01 | *Add a student* | `feature/US01-student-registration` | #1 | `tests/test_students.py` |
| US02 | *Modify a student* | `feature/US02-edit-student` | #5 | `tests/test_students_edit.py` |
| US03 | *Add grades* | `feature/US03-grade-entry` | #2 | `tests/test_grades.py` |
| US04 | *View grades* | `feature/US04-student-transcript` | #4 | `tests/test_transcript.py` |
| US05 | *Manage courses* | `feature/US05-course-management` | #3 | `tests/test_courses.py` |
| US06 | *Search* | `feature/US06-global-search` | #6 | `tests/test_search.py` |
| US07 | *Dashboard* | `feature/US07-dashboard` | #7 | `tests/test_dashboard.py` |
| US08 | *JSON API* | `feature/US08-json-api` | #8 | `tests/test_api.py` |
| US09 | *UI hardening* | `feature/US09-ui-polish` | #9 | `tests/test_ui.py` |
| US10 | *CSV export* | `feature/US10-csv-export` | #10 | `tests/test_export.py` |

## 3. Ceremonies and tools

| Ceremony | Scrum artefact | Tool / view | Output |
|---|---|---|---|
| Sprint Planning | Product Backlog, Sprint Backlog | ClickUp **Backlog** + **Board** views | Sprint Goal, selected items, task breakdown, estimates |
| Daily Scrum | Sprint Backlog, burndown | ClickUp **Board** (statuses) | Updated statuses, blockers |
| Backlog Refinement | Product Backlog | ClickUp **List** view, story points field | Refined, estimated items |
| Sprint Review | Increment | Running application + GitHub **Compare/PR** | Accepted or rejected stories, feedback |
| Sprint Retrospective | Team process | Shared document, ClickUp **Retro** doc | Improvement actions |

## 4. Status mapping

The ClickUp workflow maps one-to-one to the Git lifecycle:

| ClickUp status | Git / GitHub state |
|---|---|
| **Backlog** | No branch |
| **To Do** | Story selected for the sprint, branch not created |
| **In Progress** | `feature/USxx-...` branch exists, commits pushed |
| **Testing** | Pull Request opened, CI running, review in progress |
| **Done** | Pull Request merged into `main`, tag created, tests green |

## 5. Why the integration matters

- **Single source of truth for scope:** ClickUp decides *what* to build; Git decides *what changed*.
  The identifier USxx links both, so a reviewer can check the acceptance criteria while reading the diff.
- **Quality gate:** a story is only "Done" when the Pull Request is merged with a green CI and the
  ClickUp task is moved; nothing can silently skip the review.
- **Predictability:** story points and the burndown in ClickUp measure the team's velocity
  (17 points per sprint), which is used to size the next sprint.
- **Auditability:** the merge commit, the review comments and the tests provide a complete history of
  every decision, useful for the retrospective and for the final report.

## 6. Limitations and next steps

- ClickUp and GitHub are not synchronised automatically: the link is maintained by the team
  (identifier in the branch and PR title). A future improvement is a GitHub Action that moves the
  ClickUp task to *Testing* when a Pull Request is opened.
- Authentication is not implemented; the application is used locally during the demonstration.
- The next iteration should add a protected `main` branch and require two approvals for critical
  modules (grades, transcript).
