from logpilot.parser import parse_lines


def test_parses_levels_and_normalizes_warn():
    entries = parse_lines([
        "2026-12-30 09:10:11 ERROR database unavailable",
        "2026-12-30 09:10:12 WARN retrying",
    ])
    assert [entry.level for entry in entries] == ["ERROR", "WARNING"]
    assert entries[0].message == "database unavailable"
    assert entries[0].line_number == 1


def test_preserves_unstructured_lines_and_skips_blanks():
    entries = parse_lines(["startup complete", "", "  "])
    assert len(entries) == 1
    assert entries[0].level == "INFO"
    assert entries[0].message == "startup complete"
