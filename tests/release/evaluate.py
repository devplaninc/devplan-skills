#!/usr/bin/env python3
import argparse
import json
from pathlib import Path

from run import CASES, evaluate


def main() -> int:
    parser = argparse.ArgumentParser(description="Re-evaluate saved release outputs without rerunning clients.")
    parser.add_argument("run_dir")
    args = parser.parse_args()

    run_dir = Path(args.run_dir)
    records = []
    for client in ("codex", "claude"):
        client_dir = run_dir / client
        if not client_dir.exists():
            continue
        for case in CASES:
            output_path = client_dir / f"{case['id']}.md"
            if not output_path.exists():
                continue
            passed, failures = evaluate(case, output_path.read_text())
            records.append(
                {
                    "client": client,
                    "case": case["id"],
                    "kind": case["kind"],
                    "passed": passed,
                    "failures": failures,
                    "output": str(output_path.relative_to(run_dir)),
                }
            )

    lines = [
        "# Re-evaluated release behavior results",
        "",
        "| Client | Case | Result | Notes |",
        "| --- | --- | --- | --- |",
    ]
    for record in records:
        notes = "; ".join(record["failures"]) if record["failures"] else "Automated checks passed"
        lines.append(
            f"| {record['client']} | {record['case']} | {'PASS' if record['passed'] else 'FAIL'} | {notes} |"
        )
    lines.extend(
        [
            "",
            "This re-evaluation applies the current concept checks to unchanged saved outputs. Manual semantic review remains required before release.",
            "",
        ]
    )
    (run_dir / "reevaluated-summary.md").write_text("\n".join(lines))
    (run_dir / "reevaluated-results.json").write_text(json.dumps(records, indent=2) + "\n")
    print(run_dir / "reevaluated-summary.md")
    return 0 if records and all(record["passed"] for record in records) else 1


if __name__ == "__main__":
    raise SystemExit(main())
