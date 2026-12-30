"""Summary and JSON serialization for parsed logs."""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict
import json
from typing import Iterable

from .parser import LogEntry


def summarize(entries: Iterable[LogEntry]) -> dict[str, object]:
    items = list(entries)
    counts = Counter(entry.level for entry in items)
    return {
        "total": len(items),
        "by_level": dict(sorted(counts.items())),
        "errors": [
            {"line": entry.line_number, "message": entry.message}
            for entry in items
            if entry.level in {"ERROR", "CRITICAL"}
        ],
    }


def to_json(entries: Iterable[LogEntry], *, indent: int = 2) -> str:
    return json.dumps(summarize(entries), indent=indent, ensure_ascii=False)
