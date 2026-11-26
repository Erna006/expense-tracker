from __future__ import annotations

from pathlib import Path
import pytest

from src.expense_tracker.cli import add_expense, generate_report, main
from src.expense_tracker.storage import load_expenses


def test_add_and_load_expense(tmp_path: Path) -> None:
    db = tmp_path / "test_expenses.json"
    record = add_expense(amount=15.0, category="Food", note="Coffee", db_path=db)
    assert record["id"] == 1
    assert record["amount"] == 15.0
    assert record["category"] == "food"

    loaded = load_expenses(db)
    assert len(loaded) == 1
    assert loaded[0]["note"] == "Coffee"


def test_generate_reports_all_formats() -> None:
    sample = [
        {"id": 1, "amount": 10.0, "category": "food", "note": "", "created_at": "2026-11-26T00:00:00Z"},
        {"id": 2, "amount": 20.5, "category": "transport", "note": "", "created_at": "2026-11-26T00:00:00Z"},
    ]
    text_out = generate_report(sample, fmt="text")
    assert "Total: 30.50" in text_out
    assert "- food: 10.00" in text_out

    csv_out = generate_report(sample, fmt="csv")
    assert "TOTAL,30.50" in csv_out

    md_out = generate_report(sample, fmt="markdown")
    assert "| **TOTAL** | **30.50** |" in md_out


def test_cli_end_to_end(tmp_path: Path, capsys) -> None:
    db = tmp_path / "cli.json"
    exit_code = main(["--db", str(db), "add", "--amount", "42", "--category", "books"])
    assert exit_code == 0
    captured = capsys.readouterr()
    assert "Added #1: 42.00 [books]" in captured.out


def test_mitigation_numeric_tax_rate_replaces_eval(tmp_path: Path) -> None:
    db = tmp_path / "tax.json"
    record = add_expense(amount=100.0, category="gear", tax_rate=12.0, db_path=db)
    assert record["amount"] == 112.0

    with pytest.raises(ValueError, match="Tax rate"):
        add_expense(amount=100.0, category="gear", tax_rate=150.0, db_path=db)


def test_mitigation_rejects_invalid_amounts_and_empty_category(tmp_path: Path) -> None:
    db = tmp_path / "invalid.json"
    with pytest.raises(ValueError, match="positive"):
        add_expense(amount=-10.0, category="food", db_path=db)
    with pytest.raises(ValueError, match="positive"):
        add_expense(amount=float("nan"), category="food", db_path=db)
    with pytest.raises(ValueError, match="Category"):
        add_expense(amount=10.0, category="   ", db_path=db)


def test_mitigation_corrupted_json_raises_clear_error(tmp_path: Path) -> None:
    db = tmp_path / "broken.json"
    db.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(ValueError, match="Corrupted JSON"):
        load_expenses(db)
