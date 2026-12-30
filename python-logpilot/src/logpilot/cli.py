"""Command-line interface for LogPilot."""

from __future__ import annotations

import argparse
from pathlib import Path

from .parser import parse_file
from .report import to_json


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="logpilot",
        description="Summarize application log files as JSON.",
    )
    parser.add_argument("logfile", type=Path, help="path to a UTF-8 log file")
    parser.add_argument("-o", "--output", type=Path, help="write report to this file")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if not args.logfile.is_file():
        raise SystemExit(f"Log file not found: {args.logfile}")
    result = to_json(parse_file(args.logfile))
    if args.output:
        args.output.write_text(result + "\n", encoding="utf-8")
    else:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
