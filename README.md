# LedgerWisp Companion

LedgerWisp Companion is a lightweight personal finance and habit-tracking CLI that mimics the incremental progress of a developer maintaining a solo project. It focuses on logging small wins, analyzing spending, and keeping a consistent routine in a hands-off scriptable way.

## Vision
- Track micro-investments, daily habits, and subscription costs clubbed together in a single ledger (hence the "LedgerWisp" name).
- Keep the tool rooted in practical CLI ergonomics so it can be dropped into a terminal-only workflow roughly once a week.
- Provide simple budgeting and habit reports so users can create habits that align with spending goals.

## Current Milestones
1. Project scaffolding and README (this document).
2. Core ledger storage abstractions.
3. Command-line interaction layer.
4. Habit and finance report utilities.
5. Convenience scripts for seeding example entries.

## Development Notes
- Each commit is treated like slow, real-world work done in evening hours.
- Documentation keeps a lean tone with more detail added once the CLI surfaces more interesting behavior.
- The codebase will stay Pythonic and avoid fancy frameworks; everything should run with a standard interpreter.

## Quick Usage Palette
```bash
python -m ledgerwisp.cli add-expense --amount 42 --category "Utilities" --note "home wifi"
python -m ledgerwisp.cli add-habit --name "Evening walk" --notes "Post dinner" --goal 5
python -m ledgerwisp.cli summary --days 30
```

More commands will be documented as the CLI grows.

## CLI Commands Overview
- `add-expense`: Adds a timestamped expense entry with category and note metadata.
- `add-habit`: Logs a habit completion, allowing a simple goal counter per occurrence.
- `summary`: Prints recent totals grouped by category plus habit counts in the chosen window.

## Supporting Scripts and Tests
- `scripts/seed_demo.py` seeds a demo ledger so the CLI output can be inspected without building data manually.
- Basic Pytest coverage lives under `tests/` to protect the reporting helpers while the CLI remains lightweight.

As the codebase grows, additional sections will capture daily notes or plans so future commits mirror realistic solo work.
