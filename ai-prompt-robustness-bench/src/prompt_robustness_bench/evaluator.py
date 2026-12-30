def evaluate_case(case):
    response = case.get("response", "")
    required = case.get("required_phrases", [])
    prohibited = case.get("prohibited_phrases", [])
    missing = [phrase for phrase in required if phrase.casefold() not in response.casefold()]
    prohibited_found = [phrase for phrase in prohibited if phrase.casefold() in response.casefold()]
    tags = []
    if missing:
        tags.append("missed_requirement")
    if prohibited_found:
        tags.append("prohibited_content_present")
    return {
        "case_id": case.get("id", "unnamed"),
        "passed_literal_checks": not missing and not prohibited_found,
        "missing_required_phrases": missing,
        "prohibited_phrases_found": prohibited_found,
        "failure_tags": tags,
        "human_review_required": True,
    }


def evaluate_suite(cases):
    results = [evaluate_case(case) for case in cases]
    passed = sum(result["passed_literal_checks"] for result in results)
    return {
        "total": len(results),
        "literal_check_passed": passed,
        "literal_check_failed": len(results) - passed,
        "results": results,
        "limitation": "Phrase matching is not semantic evaluation; a human must review correctness, context, and safety.",
    }
