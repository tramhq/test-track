"""Compare the three users' observed pin lists. Never query the app's database."""

import argparse
import json
import sys
from pathlib import Path

# Explicit user-visible outcomes, independent of how the app stores pins.
EXPECTED = {
    "pinned": {"Mira": ["Map", "Signal"], "Jules": ["Signal", "Tide"], "Lee": []},
    "moved": {"Mira": ["Map"], "Jules": ["Signal", "Tide"], "Lee": []},
    "revoked": {"Mira": ["Map"], "Jules": ["Tide"], "Lee": []},
}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def compare(observed):
    if not isinstance(observed, dict) or observed.keys() != EXPECTED.keys():
        raise ValueError("expected exactly pinned, moved and revoked")
    for step, people in EXPECTED.items():
        snapshot = observed[step]
        if not isinstance(snapshot, dict) or snapshot.keys() != people.keys():
            raise ValueError(f"{step} requires exactly Mira, Jules and Lee")
        for person, titles in people.items():
            actual = snapshot[person]
            if not isinstance(actual, list) or any(not isinstance(x, str) for x in actual):
                raise ValueError(f"{step} for {person} needs a list of titles")
            if sorted(actual) != sorted(titles):
                raise ValueError(f"{step} for {person} expected {titles!r}, got {actual!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=argparse.FileType("r", encoding="utf-8"))
    args = parser.parse_args()
    try:
        with args.observations as stream:
            compare(json.load(stream, object_pairs_hook=unique_keys))
    except (ValueError, OSError) as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1
    print("PASS All nine observed pin lists match. Review the capture separately.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
