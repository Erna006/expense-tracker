from __future__ import annotations
import json
from pathlib import Path
from typing import Any

DEFAULT_DB_PATH = Path("expenses.json")


def load_expenses(db_path: Path = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    if not db_path.exists():
        return []
    content = db_path.read_text(encoding="utf-8")
    return json.loads(content)


def save_expenses(expenses: list[dict[str, Any]], db_path: Path = DEFAULT_DB_PATH) -> None:
    db_path.write_text(json.dumps(expenses, indent=2), encoding="utf-8")