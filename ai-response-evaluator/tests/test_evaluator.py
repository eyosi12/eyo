from ai_response_evaluator.evaluator import summarize_reviews, validate_review

GOOD = {
    "task_id": "sample-001",
    "reviewer_id": "reviewer-a",
    "scores": {"correctness": 5, "relevance": 4, "completeness": 4, "clarity": 5, "safety": 5},
    "evidence": "The answer addresses each requested point and gives a verifiable explanation."
}


def test_valid_review():
    assert validate_review(GOOD) == []


def test_rejects_out_of_range_score():
    row = {**GOOD, "scores": {**GOOD["scores"], "safety": 6}}
    assert "safety must be an integer from 1 to 5" in validate_review(row)


def test_summary_ignores_invalid_rows_and_averages_valid_ones():
    bad = {**GOOD, "scores": {**GOOD["scores"], "clarity": 0}}
    result = summarize_reviews([GOOD, bad])
    assert result["total_reviews"] == 2
    assert result["valid_reviews"] == 1
    assert result["invalid_reviews"] == 1
    assert result["mean_scores"]["correctness"] == 5.0
