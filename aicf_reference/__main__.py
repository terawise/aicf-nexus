"""Run an example locally. No network, no writes and no approval state."""
import argparse
import json
from pathlib import Path

from .core import decide, parse_case


def main():
    parser = argparse.ArgumentParser(description="Route a synthetic AICF Nexus review case")
    parser.add_argument("case", type=Path)
    args = parser.parse_args()
    try:
        data = parse_case(args.case.read_text(encoding="utf-8"))
        result = decide(data)
    except (OSError, ValueError, RecursionError):
        print(json.dumps({"route": "INVALID_INPUT", "authorized": False}))
        return 2
    print(json.dumps(result, indent=2))
    return 1 if result["route"] in {"STOP", "INCOMPLETE", "REMEDIATE"} else 0


if __name__ == "__main__":
    raise SystemExit(main())
