"""Structured helpers for ledger entry payloads."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Dict, Any


@dataclass
class ExpenseEntry:
    amount: float
    category: str = "unassigned"
    note: str = ""
    origin: str = "cli"
    timestamp: str | None = field(default=None)

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["type"] = "expense"
        data["timestamp"] = self.timestamp or datetime.utcnow().isoformat()
        return data


@dataclass
class HabitEntry:
    name: str
    notes: str = ""
    goal: int = 1
    timestamp: str | None = field(default=None)

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["type"] = "habit"
        data["timestamp"] = self.timestamp or datetime.utcnow().isoformat()
        return data
