"""Command line entry point for LedgerWisp Companion."""

import argparse
from typing import Sequence

from .data_manager import LedgerFileStore
from .entries import ExpenseEntry, HabitEntry
from .reports import finance_summary, habit_summary


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ledgerwisp",
        description="LedgerWisp Companion keeps a simple ledger for habits and spending.",
    )
    parser.add_argument("--version", action="version", version="%(prog)s 0.1")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    expense = subparsers.add_parser("add-expense", help="Record a new expense entry")
    expense.add_argument("--amount", type=float, required=True, help="Amount spent in USD")
    expense.add_argument("--category", default="unassigned", help="Category tag")
    expense.add_argument("--note", default="", help="Optional description")
    expense.add_argument("--origin", default="cli", help="Source of the entry")

    habit = subparsers.add_parser("add-habit", help="Record a habit completion")
    habit.add_argument("--name", required=True, help="Name of the habit")
    habit.add_argument("--notes", default="", help="Additional context")
    habit.add_argument("--goal", type=int, default=1, help="Goal quantity for the habit")

    summary = subparsers.add_parser("summary", help="Show a quick summary of the ledger")
    summary.add_argument("--days", type=int, default=30, help="Window of days to inspect")

    return parser


def main(argv: Sequence[str] | None = None) -> None:
    parser = create_parser()
    args = parser.parse_args(argv)

    store = LedgerFileStore()
    if args.command == "add-expense":
        entry = ExpenseEntry(
            amount=args.amount,
            category=args.category,
            note=args.note,
            origin=args.origin,
        ).to_dict()
        store.append_entry(entry)
        store.persist()
        print(f"Recorded expense ${args.amount:.2f} under {args.category}.")
    elif args.command == "add-habit":
        entry = HabitEntry(
            name=args.name,
            notes=args.notes,
            goal=args.goal,
        ).to_dict()
        store.append_entry(entry)
        store.persist()
        print(f"Logged habit '{args.name}' ({args.goal} goal).")
    elif args.command == "summary":
        records = store.snapshot()
        total, categories = finance_summary(records, days=args.days)
        habits = habit_summary(records, days=args.days)
        print(f"Summary for the last {args.days} days:")
        print(f"  Total spent: ${total:.2f}")
        for category, amount in sorted(categories.items()):
            print(f"  - {category}: ${amount:.2f}")
        if habits:
            print("  Habit completions:")
            for name, count in sorted(habits.items()):
                print(f"  - {name}: {count} times")
    else:
        parser.print_help()
