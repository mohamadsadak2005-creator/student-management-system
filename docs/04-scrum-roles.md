# Scrum Roles and Team Charter

## 1. Team composition

| Role | Member | Main responsibility |
|---|---|---|
| **Product Owner** | Sara Merabet | Owns the product vision and the Product Backlog, orders items by value, writes and validates acceptance criteria, accepts or rejects the increment at the Sprint Review. |
| **Scrum Master** | Yacine Khelifi | Facilitates the ceremonies, removes impediments, protects the team from interruptions, ensures Scrum is applied, coaches the team and monitors the burndown. |
| **Developer** | Amine Benali | Designs and implements the student and grade features, writes tests, reviews Pull Requests. |
| **Developer** | Nour Boudjema | Implements the course catalogue and the transcript page, manages the database schema, reviews Pull Requests. |

> The names above are placeholders to be replaced by the members of the group before submission.

## 2. Responsibilities in detail

### Product Owner — Sara Merabet

- Maintains `docs/02-user-stories.md` and the ClickUp **Product Backlog** list.
- Orders the backlog by business value and risk (highest value first).
- Decides the scope of each sprint with the team during Sprint Planning.
- Accepts a story only when every acceptance criterion is demonstrated.
- Single point of contact for the "customer" (the module teacher).

### Scrum Master — Yacine Khelifi

- Organises the five ceremonies and timeboxes them (15 min daily, 1 h planning/review, 45 min retro).
- Records blockers in ClickUp and follows them until they are removed.
- Checks that the Definition of Done is respected before a Pull Request is merged.
- Shields the team: no scope change during a sprint; new ideas go to the backlog.
- Produces the burndown and the sprint report.

### Developers — Amine Benali and Nour Boudjema

- Turn a user story into technical tasks and estimate them.
- Create a feature branch per story and commit with the Conventional Commits convention.
- Write unit tests for every business rule.
- Review at least one Pull Request per sprint (peer review).
- Demonstrate their increment during the Sprint Review.

## 3. Ceremonies and timeboxes

| Ceremony | When | Duration | Output |
|---|---|---|---|
| Sprint Planning | Day 1 | 1 h | Sprint Goal, selected backlog items, task breakdown |
| Daily Scrum | Every working day | 15 min | Updated board, blockers list |
| Backlog Refinement | Mid-sprint | 30 min | Refined and estimated upcoming items |
| Sprint Review | Last day | 1 h | Demonstrated increment, feedback, accepted stories |
| Sprint Retrospective | After the review | 45 min | Improvement actions for the next sprint |

## 4. Working agreements

1. `main` is always releasable; nobody pushes directly to `main`.
2. One branch per user story, named `feature/USxx-short-description`.
3. Commits follow **Conventional Commits** (`feat:`, `fix:`, `test:`, `docs:`, `chore:`).
4. A Pull Request needs one approval and a green CI run before merging.
5. Every task moves through the ClickUp statuses `Backlog → To Do → In Progress → Testing → Done`.
6. Blockers are reported during the Daily Scrum and tagged `blocked` in ClickUp.
7. The Definition of Done is non-negotiable.

## 5. Communication plan

| Channel | Usage |
|---|---|
| ClickUp comments | Task-level technical discussion, decisions |
| GitHub Pull Requests | Code review, change history |
| Daily Scrum | Progress and blockers |
| Shared document (`docs/`) | Vision, backlog, decisions, sprint report |
