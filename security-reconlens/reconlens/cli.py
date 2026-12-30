"""Command-line report generator."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict

from .parser import parse_nmap_xml


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize an existing Nmap XML file offline.")
    sub = parser.add_subparsers(dest="command", required=True)
    report = sub.add_parser("report")
    report.add_argument("xml_file")
    args = parser.parse_args()
    hosts = parse_nmap_xml(args.xml_file)
    print(json.dumps([asdict(host) for host in hosts], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
