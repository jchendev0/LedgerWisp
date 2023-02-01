"""Simple ledger storage with optional file persistence."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
import json
from typing import Any, Dict, List


class LedgerStore:
    def __init__(self) -> None:
        self.records: List[Dict[str, Any]] = []

    def append_entry(self, entry: Dict[str, Any]) -> None:
        entry.setdefault("timestamp", datetime.utcnow().isoformat())
        self.records.append(entry)

    def snapshot(self) -> List[Dict[str, Any]]:
        return list(self.records)


class LedgerFileStore(LedgerStore):
    def __init__(self, filepath: str | Path = "ledgerwisp_data.json") -> None:
        super().__init__()
        self.filepath = Path(filepath).expanduser()
        if not self.filepath.parent.exists():
            self.filepath.parent.mkdir(parents=True, exist_ok=True)
        self._load_existing()

    def _load_existing(self) -> None:
        if not self.filepath.is_file():
            return
        try:
            with self.filepath.open("r", encoding="utf-8") as handle:
                data = json.load(handle)
            if isinstance(data, list):
                self.records = data
        except (json.JSONDecodeError, OSError):
            self.records = []

    def persist(self) -> None:
        with self.filepath.open("w", encoding="utf-8") as handle:
            json.dump(self.records, handle, indent=2)
