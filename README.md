# Expense Tracker CLI

Simple command-line tool to log and summarize personal expenses in JSON format.

## Usage
```bash
python3 -m src.expense_tracker.cli add --amount 25.50 --category food --note "Lunch"
python3 -m src.expense_tracker.cli summary

#### 3. `src/expense_tracker/__init__.py`
```python
"""Expense Tracker package."""