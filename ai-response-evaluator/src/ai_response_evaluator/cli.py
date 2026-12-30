"""Command line interface for AI response review summaries."""

import argparse
import json
from pathlib import Path

from .evaluator import summarize_reviews


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize human AI-response evaluations from JSONL.")
    sub = parser.add_subparsers(dest="command", required=True)
    summary = sub.add_parser("summarize")
    summary.add_argument("input", type=Path)
    args = parser.parse_args()
    reviews = []
    with args.input.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if line.strip():
                try:
                    reviews.append(json.loads(line))
                except json.JSONDecodeError as error:
                    raise SystemExit(f"Invalid JSON on line {line_number}: {error}") from error
    print(json.dumps(summarize_reviews(reviews), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
