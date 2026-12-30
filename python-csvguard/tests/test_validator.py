import csv

from csvguard.validator import validate_csv


def test_reports_missing_values_and_missing_columns(tmp_path):
    path = tmp_path / "people.csv"
    path.write_text("name,email\nAda,ada@example.test\nBob,\n", encoding="utf-8")
    result = validate_csv(path, ("name", "email", "age"))
    assert result["missing_columns"] == ["age"]
    assert result["issues"] == [{"row": 3, "column": "email", "issue": "empty_required_value"}]
    assert result["valid"] is False


def test_valid_csv(tmp_path):
    path = tmp_path / "ok.csv"
    path.write_text("name,email\nAda,ada@example.test\n", encoding="utf-8")
    assert validate_csv(path, ("name", "email"))["valid"] is True
