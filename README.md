# Expense Tracker CLI

Command-line utility to log personal expenses and generate category summaries (`text`, `csv`, `markdown`) backed by atomic JSON storage.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
python3 -m src.expense_tracker.cli add --amount 25.50 --category food --note "Lunch" --tax-rate 12
python3 -m src.expense_tracker.cli summary --format markdown
```

## Running Tests
```bash
pytest -v
```
