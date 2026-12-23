"""Normalize explicit ISO 8601 timestamp offsets to UTC."""
from datetime import datetime, timezone
import argparse
import json
import re
import sys


def normalize(value):
    text = value.strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?(?:Z|[+-]\d{2}:\d{2})", text):
        raise ValueError("timestamp must include seconds and an explicit UTC offset or Z")
    if text[-1] != "Z":
        # fromisoformat allows offsets like +01:99; reject them.
        if int(text[-2:]) >= 60 or int(text[-5:-3]) >= 24:
            raise ValueError("invalid UTC offset")
    dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
    return dt.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("timestamp", nargs="*")
    args = p.parse_args()
    inputs = args.timestamp or (line.strip() for line in sys.stdin if line.strip())
    failed = False
    for number, timestamp in enumerate(inputs, 1):
        try:
            result = {"line": number, "utc": normalize(timestamp)}
        except (ValueError, OverflowError) as exc:
            result = {"line": number, "error": str(exc)}
            failed = True
        print(json.dumps(result))
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
