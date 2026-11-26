from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any

DEFAULT_DB_PATH = Path("expenses.json")


def load_expenses(db_path: Path = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    if not db_path.exists():
        return []
    content = db_path.read_text(encoding="utf-8")
    try:
        data = json.loads(content)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Corrupted JSON storage at {db_path}") from exc
    if not isinstance(data, list):
        raise ValueError(f"Invalid storage format at {db_path}: expected a JSON list")
    return data


def save_expenses(expenses: list[dict[str, Any]], db_path: Path = DEFAULT_DB_PATH) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(expenses, indent=2)
    fd, tmp_name = tempfile.mkstemp(dir=str(db_path.parent), prefix=".tmp_expenses_")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            tmp_file.write(payload)
        os.replace(tmp_name, db_path)
    except Exception:
        if os.path.exists(tmp_name):
            os.remove(tmp_name)
        raise
