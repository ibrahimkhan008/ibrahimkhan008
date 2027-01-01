"""Command-line entry point."""
import argparse
import json
import sys
from pathlib import Path
from .checks import inspect
from .report import render

def main(argv=None):
    parser = argparse.ArgumentParser(description="Read-only local Git readiness report")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--json", action="store_true", help="emit structured JSON")
    args = parser.parse_args(argv)
    try:
        report = inspect(Path(args.path))
    except (OSError, ValueError) as exc:
        print(f"maintainer: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2) if args.json else render(report))
    return 1 if report["blockers"] else 0
