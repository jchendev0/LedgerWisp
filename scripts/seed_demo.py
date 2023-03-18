"""Helper script to seed a demo ledger for experimentation."""

from datetime import datetime, timedelta
from pathlib import Path

from ledgerwisp.data_manager import LedgerFileStore


def build_demo_entries() -> list[dict]:
    base_time = datetime(2023, 1, 16, 12, 0)
    entries = []
    for day in range(5):
        entries.append({
            "type": "expense",
            "amount": 4.5 + day,
            "category": "coffee",
            "note": f"Coffee run #{day + 1}",
            "timestamp": (base_time + timedelta(days=day)).isoformat(),
        })
        entries.append({
            "type": "habit",
            "name": "Stairs",
            "goal": 1,
            "notes": "Office stairs",
            "timestamp": (base_time + timedelta(days=day, hours=3)).isoformat(),
        })
    return entries


def main() -> None:
    destination = Path("demo") / "ledger.json"
    store = LedgerFileStore(destination)
    for entry in build_demo_entries():
        store.append_entry(entry)
    store.persist()
    print(f"Seeded {len(store.snapshot())} entries into {destination}")


if __name__ == "__main__":
    main()
