"""Command-line entry point."""
import json
import sys
from .parser import parse_failed_logins, summarize

def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python -m authlog_watch PATH_TO_AUTH_LOG", file=sys.stderr)
        return 2
    print(json.dumps(summarize(parse_failed_logins(sys.argv[1])), indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
