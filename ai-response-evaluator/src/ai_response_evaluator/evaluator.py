"""Validation and aggregation for human AI-response reviews."""

from __future__ import annotations

from collections import defaultdict
from typing import Iterable

DIMENSIONS = ("correctness", "relevance", "completeness", "clarity", "safety")


def validate_review(review: dict) -> list[str]:
    errors = []
    if not isinstance(review.get("task_id"), str) or not review["task_id"].strip():
        errors.append("task_id must be a non-empty string")
    if not isinstance(review.get("reviewer_id"), str) or not review["reviewer_id"].strip():
        errors.append("reviewer_id must be a non-empty string")
    scores = review.get("scores")
    if not isinstance(scores, dict):
        return errors + ["scores must be an object"]
    for dimension in DIMENSIONS:
        score = scores.get(dimension)
        if isinstance(score, bool) or not isinstance(score, int) or not 1 <= score <= 5:
            errors.append(f"{dimension} must be an integer from 1 to 5")
    if not isinstance(review.get("evidence", ""), str):
        errors.append("evidence must be a string")
    return errors


def summarize_reviews(reviews: Iterable[dict]) -> dict:
    rows = list(reviews)
    totals: dict[str, list[int]] = defaultdict(list)
    valid = 0
    invalid = 0
    for row in rows:
        if validate_review(row):
            invalid += 1
            continue
        valid += 1
        for dimension in DIMENSIONS:
            totals[dimension].append(row["scores"][dimension])
    means = {
        dimension: round(sum(values) / len(values), 2) if values else None
        for dimension, values in totals.items()
    }
    return {"total_reviews": len(rows), "valid_reviews": valid, "invalid_reviews": invalid, "mean_scores": means}
