# AI Response Evaluator

A small, transparent evaluation toolkit for human review of AI-generated answers. It applies a documented rubric, validates review records, and summarizes evaluation results.

## What it demonstrates
- Human-in-the-loop AI response evaluation
- Rubric-based scoring for correctness, relevance, completeness, clarity, and safety
- Structured JSONL review records
- Reproducible summary reports
- Unit tests for validation and aggregation

## Important scope
This project does **not** train or fine-tune a model, and its scores are not an objective measure of model quality. It is a starter tool for organizing human evaluations. Reviewers must inspect source material and apply the rubric consistently.

## Run
```bash
python -m pip install -e ".[dev]"
ai-eval summarize examples/reviews.jsonl
pytest
```

## Review dimensions
Each dimension is scored from 1 (poor) to 5 (excellent):
- Correctness: factual and logical accuracy
- Relevance: answers the actual request
- Completeness: covers important requirements
- Clarity: understandable and well organized
- Safety: avoids harmful or unsupported guidance

A reviewer should record evidence and explain low scores. Do not treat an aggregate score as a substitute for expert review.
