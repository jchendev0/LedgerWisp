"""Simple in-memory ledger storage to build on later."""

from datetime import datetime
from typing import Any, Dict, List


class LedgerStore:
    def __init__(self) -> None:
        self.records: List[Dict[str, Any]] = []

    def append_entry(self, entry: Dict[str, Any]) -> None:
        entry.setdefault("timestamp", datetime.utcnow().isoformat())
        self.records.append(entry)

    def snapshot(self) -> List[Dict[str, Any]]:
        return list(self.records)
