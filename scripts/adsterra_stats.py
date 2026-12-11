#!/usr/bin/env python3
"""Read only Adsterra Publisher API client.

The API token is read from the ADSTERRA_API_TOKEN environment variable.
It is never printed, logged, or written to disk by this script.
"""
import argparse
import json
import os
import sys
import urllib.request

API_BASE = "https://api3.adsterratools.com/publisher"


def fetch(path):
    token = os.environ.get("ADSTERRA_API_TOKEN")
    if not token:
        sys.exit("ADSTERRA_API_TOKEN is not set")
    request = urllib.request.Request(
        API_BASE + path,
        headers={"X-API-Key": token, "Accept": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("domains")
    placements = sub.add_parser("placements")
    placements.add_argument("--domain-id", required=True)
    stats = sub.add_parser("stats")
    stats.add_argument("--start-date", required=True)
    stats.add_argument("--finish-date", required=True)
    stats.add_argument("--group-by", default="date", choices=["date", "domain", "placement", "country"])
    args = parser.parse_args()
    if args.command == "domains":
        result = fetch("/domains.json")
    elif args.command == "placements":
        result = fetch(f"/domain/{args.domain_id}/placements.json")
    else:
        result = fetch(
            "/stats.json"
            f"?start_date={args.start_date}&finish_date={args.finish_date}"
            f"&group_by={args.group_by}"
        )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
