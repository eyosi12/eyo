import argparse
import json
from .evaluator import evaluate_suite


def main():
    parser = argparse.ArgumentParser(description="Run literal prompt-response checks.")
    parser.add_argument("cases_json")
    args = parser.parse_args()
    with open(args.cases_json, encoding="utf-8") as handle:
        cases = json.load(handle)
    print(json.dumps(evaluate_suite(cases), indent=2))


if __name__ == "__main__":
    main()
