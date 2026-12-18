#!/usr/bin/env python3
"""Pillow alibi entry: emit one validated line to the harness output."""

import os
import sys

LINE = (
    "I have filed for overtime: he set five alarms, "
    "hit snooze six times, and I absorbed every negotiation."
)
LIMIT = 160


def validate(text):
    if not text or "\n" in text:
        raise ValueError("entry must be a single non-empty line")
    if len(text) >= LIMIT:
        raise ValueError(f"entry too long: {len(text)} chars, limit {LIMIT}")
    return text



def candidate_paths():
    primary = os.path.join(os.sep, "output", "entry.txt")
    fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    return [primary, fallback]


def emit(text):
    payload = validate(text)
    errors = []
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(payload + "\n")
            return path
        except OSError as exc:
            errors.append(f"{path}: {exc}")
    raise OSError("could not write entry: " + "; ".join(errors))


def main(argv=None):
    try:
        written = emit(LINE)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
