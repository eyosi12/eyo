from logpilot.parser import parse_lines
from logpilot.report import summarize, to_json


def test_summary_counts_levels_and_errors():
    entries = parse_lines([
        "2026-12-30 09:10:11 INFO started",
        "2026-12-30 09:10:12 ERROR failed",
    ])
    report = summarize(entries)
    assert report["total"] == 2
    assert report["by_level"] == {"ERROR": 1, "INFO": 1}
    assert report["errors"] == [{"line": 2, "message": "failed"}]


def test_json_report_is_valid_json():
    import json

    data = json.loads(to_json(parse_lines(["plain message"])))
    assert data["total"] == 1
