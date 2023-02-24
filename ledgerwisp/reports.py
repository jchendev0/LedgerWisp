"""Utility helpers for generating small reports from ledger entries."""

from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timedelta
from typing import Dict, Iterable, List, Tuple


def _parse_timestamp(record: Dict[str, object]) -> datetime | None:
    raw = record.get("timestamp")
    if isinstance(raw, str):
        try:
            return datetime.fromisoformat(raw)
        except ValueError:
            return None
    return None


def _recent_entries(records: Iterable[Dict[str, object]], days: int) -> List[Dict[str, object]]:
    cutoff = datetime.utcnow() - timedelta(days=days)
    recent: List[Dict[str, object]] = []
    for record in records:
        ts = _parse_timestamp(record)
        if ts and ts >= cutoff:
            recent.append(record)
    return recent


def finance_summary(records: Iterable[Dict[str, object]], days: int = 30) -> Tuple[float, Dict[str, float]]:
    recent = _recent_entries(records, days)
    total = 0.0
    breakdown: Dict[str, float] = defaultdict(float)
    for entry in recent:
        if entry.get("type") != "expense":
            continue
        amount = entry.get("amount")
        try:
            amount_value = float(amount)
        except (TypeError, ValueError):
            continue
        total += amount_value
        categor = entry.get("category", "uncategorized")
        breakdown[categor] += amount_value
    return total, dict(breakdown)


def habit_summary(records: Iterable[Dict[str, object]], days: int = 30) -> Dict[str, int]:
    recent = _recent_entries(records, days)
    habits: Dict[str, int] = defaultdict(int)
    for entry in recent:
        if entry.get("type") != "habit":
            continue
        name = entry.get("name") or "unknown"
        habits[name] += 1
    return dict(habits)
