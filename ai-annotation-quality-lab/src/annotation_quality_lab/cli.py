import argparse
import json
from .audit import audit_rows, load_rows


def main():
    parser = argparse.ArgumentParser(description="Audit paired AI-training annotations.")
    parser.add_argument("csv_path")
    parser.add_argument("--annotator-a", required=True)
    parser.add_argument("--annotator-b", required=True)
    args = parser.parse_args()
    print(json.dumps(audit_rows(load_rows(args.csv_path), args.annotator_a, args.annotator_b), indent=2))


if __name__ == "__main__":
    main()
