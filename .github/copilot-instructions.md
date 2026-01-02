# Copilot / Agent Instructions for todo-app

Purpose: Short, actionable guidance so an AI coding agent can be immediately productive in this repo.

## Quick facts
- Language: Python (requires Python >= 3.13)
- Package manager / runner: UV (see `README.md`) — use `uv sync` to install deps, `uv run <cmd>` to execute
- App entrypoint: `python -m src.main` or `todo-app` (script defined in `pyproject.toml`)
- Test runner: tests are executed via the script `test_todo.py` (run with `python test_todo.py` or `uv run python test_todo.py`). Tests are not pytest-style by default.

## Where to look first (key files)
- `README.md` — high-level project purpose and run/install commands
- `pyproject.toml` — project metadata and `todo-app` console script
- `src/main.py` — CLI / UI loop and input validation
- `src/models/task.py` — `Task` dataclass; validation rules live in `__post_init__` and `update`
- `src/services/task_manager.py` — `TaskManager` in-memory service and public methods used by `main`
- `test_todo.py` — canonical tests and examples of expected behavior
- `CLAUDE.md` — contains project-specific agent workflows (PHR creation, ADR suggestions); useful to follow when generating artifacts

## Project-specific conventions & patterns
- Small, focused changes only: preserve the smallest viable diff that implements the request.
- In-memory storage is the chosen design (see `TaskManager`): do not replace it with persistent storage unless the change specifically requires it and includes tests and a migration plan.
- Data model constraints (enforce these exactly):
  - `Task.title` must be non-empty, string, max 200 chars (see `src/models/task.py`)
  - `Task.description` must be a string, max 1000 chars
  - Timestamps set in `__post_init__` (`created_at`, `updated_at`)
- `TaskManager` behavior: `add_task` assigns sequential IDs (`_next_id`) and `get_all_tasks()` returns a shallow copy; tests rely on this in-memory behavior.
- CLI expectations: input is validated by `main.py` (e.g., ID inputs must be numeric). If changing CLI messages, update tests and README where applicable.

## Testing & CI notes
- Tests are simple script-based checks in `test_todo.py`. When adding features or fixing bugs, add/modify test cases in this file to demonstrate behavior; keep tests runnable without additional test frameworks.
- Run tests locally with: `uv run python test_todo.py` or `python test_todo.py`.

## How to propose/implement changes (agent workflow)
- Clarify requirements (1–2 targeted questions) before implementing.
- Make minimal, test-backed changes. If behavior changes are non-trivial, include examples in tests (`test_todo.py`) and update `README.md` if behavior visible to users changed.
- Commit messages / PRs: keep them small and descriptive, reference the files changed.
- When a change is architecturally significant, follow ADR guidance in `CLAUDE.md` and suggest creating an ADR (do not create it without confirmation).
- For auditability and traceability, prefer the PHR process described in `CLAUDE.md` (Prompt History Records) when implementing multi-step or user-facing changes.

## Common edits an agent might do (examples)
- Fix validation bug in `Task.__post_init__` → add targeted unit test in `test_todo.py` that fails before the fix, passes after.
- Add a new service function to `TaskManager` → add method in `src/services/task_manager.py`, call sites in `src/main.py`, and tests in `test_todo.py`.
- Refactor output formatting in `main.view_tasks()` → update CLI presentation and adjust test expectations accordingly.

## Do / Don't quick checklist
- ✅ Do: Add focused tests to `test_todo.py` for any behavioral change.
- ✅ Do: Keep diffs small and self-contained; reference files in commit/PR.
- ✅ Do: Use `uv` to run the app and tests (`uv run ...`) to match developer workflow.
- ❌ Don't: Add persistent storage or large refactors without an ADR and tests.
- ❌ Don't: Modify global behavior without explicit tests and README updates.

---

If anything above is unclear or you want more detail on a specific area (ADR process, PHRs, test guidelines), I can expand the relevant section. Please tell me which parts you want clarified or edited.