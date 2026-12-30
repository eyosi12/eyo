# CSVGuard

A Python CLI for validating CSV files against a declared schema and reporting row-level issues.

## Run
```bash
python -m pip install -e ".[dev]"
csvguard sample.csv --required name,email
pytest
```

## Scope
Checks required columns, empty required values, and duplicate header names. It does not modify the input file.
