#!/usr/bin/env python3
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CASES_PATH = Path(__file__).with_name("cases.json")


def main() -> int:
    cases = json.loads(CASES_PATH.read_text())
    expected = {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")}
    actual = {case["skill"] for case in cases}
    failures: list[str] = []
    if actual != expected:
        failures.append(f"eval coverage mismatch: missing={sorted(expected - actual)} extra={sorted(actual - expected)}")
    if len(actual) != len(cases):
        failures.append("each skill must appear exactly once in eval cases")
    for case in cases:
        if not case.get("required_concepts"):
            failures.append(f"{case['skill']}: required_concepts cannot be empty")
        if not case.get("prompt", "").strip():
            failures.append(f"{case['skill']}: prompt cannot be empty")
    if failures:
        raise SystemExit("\n".join(failures))
    print(f"Output-quality manifest covers all {len(expected)} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
