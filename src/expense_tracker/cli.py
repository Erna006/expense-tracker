from __future__ import annotations

import argparse
import math
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.expense_tracker.reporting import get_report_strategy
from src.expense_tracker.storage import DEFAULT_DB_PATH, load_expenses, save_expenses


def add_expense(
    amount: float,
    category: str,
    note: str = "",
    tax_rate: float = 0.0,
    db_path: Path = DEFAULT_DB_PATH,
) -> dict[str, Any]:
    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("Amount must be a finite positive number greater than 0.")
    if not math.isfinite(tax_rate) or tax_rate < 0 or tax_rate > 100:
        raise ValueError("Tax rate must be between 0 and 100 percent.")
    clean_category = category.strip().lower()
    if not clean_category:
        raise ValueError("Category must not be empty.")

    expenses = load_expenses(db_path)
    final_amount = amount * (1.0 + tax_rate / 100.0)

    record = {
        "id": len(expenses) + 1,
        "amount": round(final_amount, 2),
        "category": clean_category,
        "note": note.strip(),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    expenses.append(record)
    save_expenses(expenses, db_path)
    return record


def generate_report(expenses: list[dict[str, Any]], fmt: str = "text") -> str:
    total = round(sum(item["amount"] for item in expenses), 2)
    by_category: dict[str, float] = {}
    for item in expenses:
        cat = item["category"]
        by_category[cat] = round(by_category.get(cat, 0.0) + item["amount"], 2)

    strategy = get_report_strategy(fmt)
    return strategy.render(by_category, total)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Expense Tracker CLI")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH, help="Path to JSON storage")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_cmd = subparsers.add_parser("add", help="Add a new expense")
    add_cmd.add_argument("--amount", type=float, required=True)
    add_cmd.add_argument("--category", type=str, required=True)
    add_cmd.add_argument("--note", type=str, default="")
    add_cmd.add_argument("--tax-rate", type=float, default=0.0, help="Tax percentage (0-100)")

    sum_cmd = subparsers.add_parser("summary", help="Show expense summary")
    sum_cmd.add_argument("--format", choices=["text", "csv", "markdown"], default="text")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add":
        record = add_expense(
            amount=args.amount,
            category=args.category,
            note=args.note,
            tax_rate=args.tax_rate,
            db_path=args.db,
        )
        print(f"Added #{record['id']}: {record['amount']:.2f} [{record['category']}]")
        return 0

    if args.command == "summary":
        expenses = load_expenses(args.db)
        print(generate_report(expenses, fmt=args.format))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
