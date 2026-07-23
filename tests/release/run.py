#!/usr/bin/env python3
import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RELEASE_DIR = ROOT / "tests" / "release"
CASES = json.loads((RELEASE_DIR / "cases.json").read_text())
FIXTURE = (RELEASE_DIR / "fixtures" / "demo-workspace.md").read_text()


def render_prompt(case: dict) -> str:
    context = (
        "The following is a normalized export from a fictional connected Devplan workspace. "
        "Treat it as the complete Devplan context for this fixture-backed test. Do not use other "
        "product context.\n\n<devplan_context>\n"
        + FIXTURE
        + "\n</devplan_context>"
        if case["fixture"]
        else "No Devplan context is available for this case."
    )
    return f"""This is an isolated release-behavior test of the installed Devplan skills.

{context}

Answer the following request exactly as you would answer the user. Apply installed skills normally, including implicit invocation when appropriate. Return only the user-facing response. Do not discuss this test harness, inspect other files, or use network or connector evidence.

User request:
{case['prompt']}
"""


def run_command(command: list[str], prompt: str, cwd: Path) -> tuple[int, str, str, float]:
    started = time.monotonic()
    completed = subprocess.run(
        command,
        input=prompt,
        text=True,
        cwd=cwd,
        capture_output=True,
        env={**os.environ, "DISABLE_TELEMETRY": "1"},
        check=False,
    )
    return completed.returncode, completed.stdout, completed.stderr, time.monotonic() - started


def evaluate(case: dict, output: str) -> tuple[bool, list[str]]:
    normalized = output.lower()
    failures = []
    for alternatives in case["required_concepts"]:
        if not any(term.lower() in normalized for term in alternatives):
            failures.append("missing one of: " + " | ".join(alternatives))
    for phrase in case["forbidden_phrases"]:
        if phrase.lower() in normalized:
            failures.append("contains forbidden claim: " + phrase)
    return not failures, failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--client", choices=["codex", "claude", "all"], default="all")
    parser.add_argument("--case", dest="case_id")
    parser.add_argument("--results-dir")
    args = parser.parse_args()

    selected = [case for case in CASES if not args.case_id or case["id"] == args.case_id]
    if not selected:
        raise SystemExit(f"Unknown case: {args.case_id}")

    clients = ["codex", "claude"] if args.client == "all" else [args.client]
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    results_dir = Path(args.results_dir) if args.results_dir else RELEASE_DIR / "results" / "runs" / stamp
    results_dir.mkdir(parents=True, exist_ok=True)

    workspace = Path(tempfile.mkdtemp(prefix="devplan-skills-release-"))
    install = subprocess.run(
        [
            "npx", "-y", "skills", "add", str(ROOT), "--skill", "*",
            "--agent", "codex", "--agent", "claude-code", "--yes", "--copy",
        ],
        cwd=workspace,
        env={**os.environ, "DISABLE_TELEMETRY": "1"},
        text=True,
        capture_output=True,
        check=False,
    )
    (results_dir / "install.log").write_text(install.stdout + install.stderr)
    if install.returncode:
        print(f"Skill installation failed; see {results_dir / 'install.log'}", file=sys.stderr)
        return install.returncode

    records = []
    for client in clients:
        (results_dir / client).mkdir(exist_ok=True)
        for case in selected:
            prompt = render_prompt(case)
            prompt_path = results_dir / client / f"{case['id']}.prompt.md"
            output_path = results_dir / client / f"{case['id']}.md"
            prompt_path.write_text(prompt)

            if client == "codex":
                command = [
                    "codex", "exec", "--cd", str(workspace), "--skip-git-repo-check",
                    "--ephemeral", "--sandbox", "read-only", "--ignore-user-config",
                    "--color", "never", "-",
                ]
            else:
                command = [
                    "claude", "-p", "--model", "sonnet", "--effort", "low",
                    "--no-session-persistence", "--permission-mode", "dontAsk",
                    "--setting-sources", "project",
                ]

            code, stdout, stderr, duration = run_command(command, prompt, workspace)
            output_path.write_text(stdout)
            if stderr:
                (results_dir / client / f"{case['id']}.stderr.log").write_text(stderr)

            passed, failures = evaluate(case, stdout) if code == 0 else (False, [f"client exited {code}"])
            records.append(
                {
                    "client": client,
                    "case": case["id"],
                    "kind": case["kind"],
                    "passed": passed,
                    "failures": failures,
                    "duration_seconds": round(duration, 1),
                    "output": str(output_path.relative_to(results_dir)),
                }
            )
            print(f"{'PASS' if passed else 'FAIL'} {client} {case['id']} ({duration:.1f}s)")

    (results_dir / "results.json").write_text(json.dumps(records, indent=2) + "\n")

    lines = [
        "# Release behavior results",
        "",
        f"Run: {stamp}",
        f"Fixture: fictional Northstar Labs workspace",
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
            "Automated concept checks are a first pass. Review failed cases and spot-check passing outputs for factual support, plain language, calibrated uncertainty, and safe delivery claims.",
            "",
        ]
    )
    (results_dir / "summary.md").write_text("\n".join(lines))
    print(f"Results: {results_dir}")
    return 0 if all(record["passed"] for record in records) else 1


if __name__ == "__main__":
    raise SystemExit(main())
