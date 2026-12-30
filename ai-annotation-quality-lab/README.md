# AI Annotation Quality Lab

A small, reproducible toolkit for auditing human labels in AI-training datasets.

## What it demonstrates
- Required-field and label-schema validation
- Duplicate and contradictory annotation detection
- Agreement measurement between two annotators using Cohen's kappa
- A review queue for disputed records
- Clear separation between automated flags and human decisions

## Quick start
```bash
python -m pip install -e ".[test]"
python -m annotation_quality_lab audit examples/annotations.csv --annotator-a reviewer_a --annotator-b reviewer_b
pytest
```

## Dataset format
CSV columns: `item_id,text,label,annotator`. Each item should have one row per annotator. Labels are illustrative and the included data is synthetic.

## Responsible use
Agreement is not the same as correctness. Kappa can be affected by class imbalance and dataset design. Automated checks identify records for review; they do not decide the correct label. Do not upload private or sensitive data without authorization.

## Scope
This is a portfolio demonstration, not a certified assessment or production annotation platform.
