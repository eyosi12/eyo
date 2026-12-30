from prompt_robustness_bench.evaluator import evaluate_case, evaluate_suite


def test_missing_requirement_fails():
    result = evaluate_case({"id": "x", "response": "hello", "required_phrases": ["world"]})
    assert not result["passed_literal_checks"]
    assert "missed_requirement" in result["failure_tags"]


def test_suite_summary():
    result = evaluate_suite([
        {"id": "a", "response": "yes", "required_phrases": ["yes"]},
        {"id": "b", "response": "no", "required_phrases": ["yes"]},
    ])
    assert result["total"] == 2
    assert result["literal_check_passed"] == 1
