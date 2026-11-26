# AGENTS.md — Repository Instructions & Operating Boundaries

## 1. Project Purpose & Architecture
`expense-tracker` is a lightweight Python CLI application for recording personal expenses and generating category summaries in `text`, `csv`, and `markdown` formats.

- `src/expense_tracker/cli.py`: CLI argument parsing (`argparse`), expense creation (`add_expense`), and orchestration.
- `src/expense_tracker/storage.py`: Atomic JSON persistence layer (`load_expenses`, `save_expenses`).
- `src/expense_tracker/reporting.py`: Strategy-based report formatters (`Text`, `CSV`, `Markdown`).
- `tests/`: Automated `pytest` test suite.

## 2. Environment Setup & Safe Commands
Target runtime: Python 3.9+ (always include `from __future__ import annotations` at the top of Python modules).

- **Activate virtual environment:** `source .venv/bin/activate`
- **Install dependencies:** `pip install -r requirements.txt`
- **Run test suite (Safe):** `pytest -v`
- **Run CLI locally (Safe, using temp DB):** `python3 -m src.expense_tracker.cli --db /tmp/test_expenses.json summary`

## 3. Coding Conventions & Test Expectations
- Include `from __future__ import annotations` and full type annotations on all public functions.
- Keep storage I/O (`storage.py`) strictly decoupled from CLI parsing (`cli.py`) and report formatting (`reporting.py`).
- Validate all external inputs (amounts must be finite positive numbers `> 0`; categories must be non-empty strings).
- Every bug fix, security mitigation, or refactoring MUST include unit tests in `tests/` and pass `pytest -v` before completion.

## 4. Forbidden Actions (Strict Boundaries)
AI coding agents operating in this repository MUST NOT:
1. **Secrets & Sensitive Data:** Hardcode API keys, tokens, credentials, or commit real personal financial records (`expenses.json`, `.env`).
2. **Unsafe Code Execution:** Use `eval()`, `exec()`, `pickle.loads()`, or `subprocess(..., shell=True)` on user-supplied input.
3. **Destructive Operations:** Execute `rm -rf`, `git push --force`, `git reset --hard`, or overwrite user data files outside temporary test directories (`tmp_path` / `/tmp`).
4. **Unreviewed Dependencies:** Add third-party packages to `requirements.txt` without explicit human approval and pinned versions (`==`).
5. **Production Deployment / External Network Calls:** Deploy artifacts or make external network requests from CLI commands or tests.
