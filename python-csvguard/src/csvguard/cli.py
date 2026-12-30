"""CSVGuard command line interface."""

import argparse
import json

from .validator import validate_csv


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a CSV file without modifying it.")
    parser.add_argument("file")
    parser.add_argument("--required", nargs="*", default=[])
    args = parser.parse_args()
    report = validate_csv(args.file, tuple(args.required))
    print(json.dumps(report, indent=2))
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
