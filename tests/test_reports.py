"""Basic sanity tests for the LedgerWisp reporting helpers."""

from datetime import datetime, timedelta

from ledgerwisp.reports import finance_summary, habit_summary


def _recent_timestamp(days: int) -> str:
    return (datetime.utcnow() - timedelta(days=days)).isoformat()


def test_finance_summary_respects_window() -> None:
    entries = [
        {"type": "expense", "amount": 10, "category": "food", "timestamp": _recent_timestamp(1)},
        {"type": "expense", "amount": 5, "category": "food", "timestamp": _recent_timestamp(20)},
    ]
    total, breakdown = finance_summary(entries, days=7)
    assert total == 10
    assert breakdown == {"food": 10}


def test_habit_summary_counts_completions() -> None:
    entries = [
        {"type": "habit", "name": "Read", "timestamp": _recent_timestamp(0)},
        {"type": "habit", "name": "Read", "timestamp": _recent_timestamp(2)},
        {"type": "habit", "name": "Stretch", "timestamp": _recent_timestamp(1)},
    ]
    habits = habit_summary(entries, days=3)
    assert habits == {"Read": 2, "Stretch": 1}
