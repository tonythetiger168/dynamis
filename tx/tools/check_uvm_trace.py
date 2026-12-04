#!/usr/bin/env python3
"""Strict content and order gate for the deterministic Dynamis UVM demo."""
import json
import sys
from pathlib import Path


def read_trace(path):
    rows = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if (not isinstance(row, dict) or set(row) != {"kind", "t", "payload"}
                or type(row["t"]) is not int or row["t"] < 0
                or not isinstance(row["kind"], str) or not isinstance(row["payload"], str)):
            raise ValueError("invalid transaction record")
        rows.append((row["kind"], row["payload"]))
    if not rows:
        raise ValueError("empty transaction trace")
    return rows


if __name__ == "__main__":
    try:
        actual, expected = map(read_trace, sys.argv[1:])
        if actual != expected:
            raise ValueError(f"sequence differs: expected {expected!r}; recorded {actual!r}")
    except (ValueError, OSError) as exc:
        sys.exit(f"Dynamis UVM transaction audit failed: {exc}")
    print(f"Dynamis UVM: {len(actual)} correct and ordered transaction records")
