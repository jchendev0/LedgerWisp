"""Command line entry point for LedgerWisp Companion."""

import argparse
from typing import Sequence

from .data_manager import LedgerStore


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ledgerwisp",
        description="LedgerWisp Companion keeps a simple ledger for habits and spending.",
    )
    parser.add_argument("--version", action="version", version="%(prog)s 0.1")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    subparsers.add_parser("add-expense", help="Record a new expense entry")
    subparsers.add_parser("add-habit", help="Record a habit completion")
    subparsers.add_parser("summary", help="Show a quick summary of the ledger")
    return parser


def main(argv: Sequence[str] | None = None) -> None:
    parser = create_parser()
    args = parser.parse_args(argv)

    store = LedgerStore()
    if args.command == "add-expense":
        print("Add expense command placeholder")
    elif args.command == "add-habit":
        print("Add habit command placeholder")
    elif args.command == "summary":
        print("Summary placeholder")
    else:
        parser.print_help()
