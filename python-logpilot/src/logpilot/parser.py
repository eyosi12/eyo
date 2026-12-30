"""Parsing utilities for common application log lines."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterable

_LINE = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>DEBUG|INFO|WARNING|WARN|ERROR|CRITICAL)\s+"
    r"(?P<message>.*)$",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class LogEntry:
    timestamp: datetime | None
    level: str
    message: str
    line_number: int


def parse_lines(lines: Iterable[str]) -> list[LogEntry]:
    """Parse recognized log lines; preserve unmatched lines as INFO entries."""
    entries: list[LogEntry] = []
    for number, raw in enumerate(lines, start=1):
        line = raw.rstrip("\r\n")
        if not line.strip():
            continue
        match = _LINE.match(line)
        if match:
            timestamp_text = match.group("timestamp")
            try:
                timestamp = datetime.fromisoformat(timestamp_text.replace(" ", "T"))
            except ValueError:
                timestamp = None
            level = match.group("level").upper()
            if level == "WARN":
                level = "WARNING"
            entries.append(LogEntry(timestamp, level, match.group("message"), number))
        else:
            entries.append(LogEntry(None, "INFO", line, number))
    return entries


def parse_file(path: str | Path) -> list[LogEntry]:
    """Read a UTF-8 log file and parse its lines."""
    with Path(path).open("r", encoding="utf-8", errors="replace") as stream:
        return parse_lines(stream)
