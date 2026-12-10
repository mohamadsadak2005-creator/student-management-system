# Git and GitHub Workflow

## 1. Branching model

The team applies a light **GitHub Flow**: `main` is always releasable, every change goes through a
short-lived branch and a reviewed Pull Request.

```
main ──●──────────●──────────●──────────●──────────●──►
        \        / \        / \        / \        /
         ●──────●   ●──────●   ●──────●   ●──────●
       US01        US03        US05        US04      ...
```

### Branch naming

| Prefix | Usage | Example |
|---|---|---|
| `feature/` | New user story | `feature/US01-student-registration` |
| `fix/` | Bug fix | `fix/US03-decimal-comma` |
| `docs/` | Documentation only | `docs/sprint-report` |
| `chore/` | Tooling, dependencies | `chore/ci-pytest` |

Branches are deleted after the merge.

## 2. Commit convention

Commits follow **Conventional Commits**:

```
<type>(<scope>): <short imperative description>
```

| Type | Meaning |
|---|---|
| `feat` | New feature |
| `fix` | Bug fix |
| `test` | Adding or fixing tests |
| `docs` | Documentation |
| `refactor` | Code change without behaviour change |
| `chore` | Build, tooling, dependencies |
| `ci` | Continuous integration |

Examples used in the project:

```
feat(students): add registration form, list and student file (US01)
feat(grades): implement the 40/20/40 weighted average (US03)
fix(grades): accept the decimal comma separator
test(students): cover registration rules and academic numbers
docs: add sprint simulation report
```

A commit must be atomic: one logical change, a message that explains *what* and *why*.

## 3. Pull Request process

1. Push the branch: `git push -u origin feature/US01-student-registration`.
2. Open a Pull Request using `.github/pull_request_template.md`.
3. Attach the ClickUp story identifier (US01) in the title.
4. A second developer reviews: logic, naming, tests, security, UI consistency.
5. The reviewer leaves comments; the author fixes them in new commits (no force-push during review).
6. CI must be green (`pytest`).
7. Merge with `--no-ff` to preserve the feature branch in the history: the merge commit is named
   `Merge pull request #N from <branch>`.
8. Delete the branch and move the ClickUp task to **Done**.

### Pull Requests of the project

| # | Title | Author | Reviewer | Comments | Result |
|---|---|---|---|---|---|
| 1 | feat(students): student registration (US01) | A. Benali | Y. Khelifi | 3 (validation, naming, tests) | Merged |
| 2 | feat(grades): grade capture and weighting (US03) | A. Benali | N. Boudjema | 2 (rounding, duplicate rule) | Merged |
| 3 | feat(courses): course catalogue (US05) | N. Boudjema | A. Benali | 2 (unique code, cascade) | Merged |
| 4 | feat(students): academic transcript (US04) | N. Boudjema | S. Merabet | 3 (empty state, decision badge) | Merged |
| 5 | feat(students): edit a student (US02) | N. Boudjema | A. Benali | 1 (email uniqueness) | Merged |
| 6 | feat(search): global search (US06) | Y. Khelifi | A. Benali | 2 (case-insensitivity, empty state) | Merged |
| 7 | feat(dashboard): KPI dashboard (US07) | S. Merabet | Y. Khelifi | 2 (aggregation SQL, rounding) | Merged |
| 8 | feat(api): read-only JSON API (US08) | Y. Khelifi | N. Boudjema | 1 (404 body) | Merged |
| 9 | feat(ui): dark mode, command palette, instant search and printable transcript (US09) | A. Benali | Y. Khelifi | 4 (contrast, reduced motion, print CSS, keyboard) | Merged |
| 10 | feat(export): CSV exports (US10) | N. Boudjema | A. Benali | 2 (encoding, CSV injection) | Merged |
| 11 | docs: sprint report, README and CI | S. Merabet | Y. Khelifi | 1 (broken link) | Merged |

## 4. Review checklist

- [ ] The code respects the architecture (`routes` → `services` → `database`).
- [ ] Business rules are covered by tests.
- [ ] No secret, no absolute path, no debug print.
- [ ] Validation errors are displayed next to the field.
- [ ] The UI works in light and dark themes and on a narrow screen.
- [ ] The ClickUp task contains the story points and the acceptance criteria.
- [ ] The commit messages follow the convention.

## 5. Versioning and tags

| Tag | Content |
|---|---|
| `v0.1.0-sprint1` | Student registration, grade capture, course catalogue |
| `v0.2.0-sprint2` | Transcript, edition, search, dashboard, API |
| `v1.0.0` | Sprint 3 hardening, exports, documentation, CI |

## 6. Useful commands

```bash
git switch -c feature/US06-global-search
git add -A && git commit -m "feat(search): add global search (US06)"
git push -u origin feature/US06-global-search

git fetch origin
git rebase origin/main                # keep the branch up to date
git switch main
git merge --no-ff feature/US06-global-search -m "Merge pull request #6 from feature/US06-global-search"
git tag -a v0.2.0-sprint2 -m "Sprint 2 increment"
git push origin main --tags
```

## 7. Conflict resolution example

The only conflict of the project occurred on `app/routes/__init__.py` because two branches registered
a new blueprint on the same lines. The conflict was resolved manually by keeping both imports, then
the test suite was executed before pushing the merge commit.
