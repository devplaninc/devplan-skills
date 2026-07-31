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
        failures.append(f"trigger coverage mismatch: missing={sorted(expected - actual)} extra={sorted(actual - expected)}")
    if len(actual) != len(cases):
        failures.append("each skill must appear exactly once in trigger cases")

    prompts: set[str] = set()
    for case in cases:
        for field in ("should_trigger", "should_not_trigger"):
            values = case.get(field, [])
            if len(values) < 2:
                failures.append(f"{case['skill']}: {field} needs at least two prompts")
            for prompt in values:
                if len(prompt.split()) < 6:
                    failures.append(f"{case['skill']}: prompt is too generic: {prompt}")
                if prompt in prompts:
                    failures.append(f"duplicate trigger prompt: {prompt}")
                prompts.add(prompt)

    if failures:
        raise SystemExit("\n".join(failures))
    print(f"Trigger manifest covers all {len(expected)} skills with {len(prompts)} prompts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
