# Contributing

## Workflow

1. Pick a story from the ClickUp board and move it to **In Progress**.
2. Create a branch from an up-to-date `main`:

   ```bash
   git switch main && git pull
   git switch -c feature/USxx-short-description
   ```

3. Commit with the Conventional Commits format (one logical change per commit).
4. Run the tests locally: `pytest`.
5. Push and open a Pull Request using the template; request a review from another member.
6. Address the review comments, wait for a green CI, then merge with `--no-ff`.
7. Delete the branch and move the ClickUp task to **Done**.

## Code style

- Python: PEP 8, 4 spaces, type hints on public functions, docstrings in English.
- Layers: routes → services → database. A route never writes SQL directly.
- Business rules must raise `ValidationError` with a `{field: message}` dictionary.
- Templates: semantic HTML, accessible labels, no inline style.
- CSS: design tokens only (no hard-coded colour), mobile-first breakpoints.

## Tests

- Every new service function or route must be covered.
- Use the fixtures from `tests/conftest.py` (`app`, `client`, `seeded`, `sample_ids`).
- A Pull Request is not merged with a failing test or a missing test for a new business rule.

## Commit examples

```
feat(courses): add course catalogue (US05)
fix(grades): accept the decimal comma
test(export): cover CSV formula neutralisation
docs: describe the ClickUp workflow
```
