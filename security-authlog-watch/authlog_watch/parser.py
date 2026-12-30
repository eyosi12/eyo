"""Offline parser for failed SSH authentication events in local logs."""
from dataclasses import dataclass
from pathlib import Path
import re

_PATTERN = re.compile(r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>[0-9a-fA-F:.]+) port (?P<port>\d+)")

@dataclass(frozen=True)
class FailedLogin:
    user: str
    source_ip: str
    source_port: int
    line_number: int

def parse_failed_logins(path: str | Path) -> list[FailedLogin]:
    events = []
    with Path(path).open(encoding="utf-8", errors="replace") as stream:
        for number, line in enumerate(stream, 1):
            match = _PATTERN.search(line)
            if match:
                events.append(FailedLogin(match["user"], match["ip"], int(match["port"]), number))
    return events

def summarize(events: list[FailedLogin]) -> dict:
    counts: dict[str, int] = {}
    for event in events:
        counts[event.source_ip] = counts.get(event.source_ip, 0) + 1
    return {"failed_attempts": len(events), "by_source_ip": dict(sorted(counts.items()))}
