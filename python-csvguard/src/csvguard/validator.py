"""Read-only CSV validation helpers."""

from __future__ import annotations

import csv
from pathlib import Path


def validate_csv(path: str | Path, required: tuple[str, ...] = ()) -> dict:
    with Path(path).open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        headers = reader.fieldnames or []
        duplicates = sorted({name for name in headers if headers.count(name) > 1})
        missing = sorted(set(required) - set(headers))
        issues = []
        for row_number, row in enumerate(reader, start=2):
            for column in required:
                if column in headers and not (row.get(column) or "").strip():
                    issues.append({"row": row_number, "column": column, "issue": "empty_required_value"})
        return {
            "headers": headers,
            "missing_columns": missing,
            "duplicate_headers": duplicates,
            "issues": issues,
            "valid": not missing and not duplicates and not issues,
        }
