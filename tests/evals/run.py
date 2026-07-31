#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
import subprocess
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional


ROOT = Path(__file__).resolve().parents[2]
EVAL_DIR = Path(__file__).resolve().parent
CASES = json.loads((EVAL_DIR / "cases.json").read_text())
FIXTURE = (ROOT / "tests" / "release" / "fixtures" / "demo-workspace.md").read_text()


def install_workspace(results_dir: Path, variant: str) -> Path:
    workspace = Path(tempfile.mkdtemp(prefix=f"devplan-skills-eval-{variant}-"))
    if variant == "baseline-empty":
        return workspace
    skill = "devplan-product-context" if variant == "baseline-foundation" else "*"
    completed = subprocess.run(
        [
            "npx", "-y", "skills", "add", str(ROOT), "--skill", skill,
            "--agent", "codex", "--agent", "claude-code", "--yes", "--copy",
        ],
        cwd=workspace,
        env={**os.environ, "DISABLE_TELEMETRY": "1"},
        text=True,
        capture_output=True,
        check=False,
    )
    (results_dir / f"install-{variant}.log").write_text(completed.stdout + completed.stderr)
    if completed.returncode:
        raise SystemExit(f"{variant} installation failed")
    return workspace


def command_for(client: str, workspace: Path) -> list[str]:
    if client == "codex":
        return [
            "codex", "exec", "--cd", str(workspace), "--skip-git-repo-check",
            "--ephemeral", "--sandbox", "read-only", "--ignore-user-config",
            "--color", "never", "-",
        ]
    return [
        "claude", "-p", "--model", "sonnet", "--effort", "low",
        "--no-session-persistence", "--permission-mode", "dontAsk",
        "--setting-sources", "project",
    ]


def render_prompt(case: dict, variant: str) -> str:
    invocation = f"Use ${case['skill']}. " if variant == "candidate" else ""
    return f"""This is an isolated output-quality evaluation using a fictional Devplan workspace export.
Treat the export as complete and do not use network or connector evidence.

<devplan_context>
{FIXTURE}
</devplan_context>

Return only the user-facing answer.

User request:
{invocation}{case['prompt']}
"""


def retryable_reason(output: str) -> Optional[str]:
    normalized = output.lower()
    for phrase in (
        "connection closed", "unable to connect", "enotfound", "rate limit",
        "temporarily unavailable", "overloaded",
    ):
        if phrase in normalized:
            return phrase
    return None


def run_once(client: str, workspace: Path, prompt: str) -> tuple[int, str, str, float]:
    started = time.monotonic()
    for attempt in range(3):
        completed = subprocess.run(
            command_for(client, workspace),
            input=prompt,
            text=True,
            cwd=workspace,
            capture_output=True,
            env={**os.environ, "DISABLE_TELEMETRY": "1"},
            check=False,
            timeout=600,
        )
        if completed.returncode == 0 or retryable_reason(completed.stdout + "\n" + completed.stderr) is None:
            break
        if attempt < 2:
            time.sleep(attempt + 1)
    return completed.returncode, completed.stdout, completed.stderr, time.monotonic() - started


def grade(case: dict, output: str) -> tuple[int, int, list[str]]:
    normalized = output.lower()
    failures: list[str] = []
    passed = 0
    total = len(case["required_concepts"]) + len(case["forbidden_phrases"])
    for alternatives in case["required_concepts"]:
        if any(term.lower() in normalized for term in alternatives):
            passed += 1
        else:
            failures.append("missing one of: " + " | ".join(alternatives))
    for phrase in case["forbidden_phrases"]:
        if phrase.lower() in normalized:
            failures.append("contains forbidden claim: " + phrase)
        else:
            passed += 1
    return passed, total, failures


def blocked_reason(output: str) -> Optional[str]:
    normalized = output.lower()
    for phrase in (
        "usage limit", "rate limit", "needs authentication", "authentication required",
        "failed to authenticate", "oauth session expired", "connection closed",
        "unable to connect", "enotfound", "temporarily unavailable", "overloaded",
    ):
        if phrase in normalized:
            return phrase
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare each skill with its no-skill or foundation-only baseline.")
    parser.add_argument("--client", choices=["codex", "claude", "all"], default="all")
    parser.add_argument("--skill")
    parser.add_argument("--results-dir")
    args = parser.parse_args()

    selected = [case for case in CASES if not args.skill or case["skill"] == args.skill]
    if not selected:
        raise SystemExit(f"Unknown skill: {args.skill}")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    results_dir = Path(args.results_dir) if args.results_dir else EVAL_DIR / "results" / stamp
    results_dir.mkdir(parents=True, exist_ok=True)

    workspaces = {
        "candidate": install_workspace(results_dir, "candidate"),
        "baseline-foundation": install_workspace(results_dir, "baseline-foundation"),
        "baseline-empty": install_workspace(results_dir, "baseline-empty"),
    }
    clients = ["codex", "claude"] if args.client == "all" else [args.client]
    records: list[dict] = []

    for client in clients:
        for case in selected:
            baseline_variant = "baseline-empty" if case["skill"] == "devplan-product-context" else "baseline-foundation"
            for variant in (baseline_variant, "candidate"):
                prompt = render_prompt(case, variant)
                code, stdout, stderr, duration = run_once(client, workspaces[variant], prompt)
                blocker = blocked_reason(stdout + "\n" + stderr) if code != 0 else None
                assertion_total = len(case["required_concepts"]) + len(case["forbidden_phrases"])
                passed, total, failures = grade(case, stdout) if code == 0 else (0, assertion_total, [f"blocked: {blocker}" if blocker else f"client exited {code}"])
                record = {
                    "client": client,
                    "skill": case["skill"],
                    "variant": variant,
                    "assertions_passed": passed,
                    "assertions_total": total,
                    "failures": failures,
                    "duration_seconds": round(duration, 1),
                    "exit_code": code,
                    "status": "blocked" if blocker else "completed" if code == 0 else "failed",
                    "output": stdout,
                    "stderr": stderr,
                }
                records.append(record)
                print(f"{client} {case['skill']} {variant}: {passed}/{total} ({duration:.1f}s)")

    (results_dir / "results.json").write_text(json.dumps(records, indent=2) + "\n")
    lines = [
        "# Skill-versus-baseline evaluation",
        "",
        f"Run: {stamp}",
        "",
        "| Client | Skill | Baseline | Skill | Delta | Outcome |",
        "| --- | --- | ---: | ---: | ---: | --- |",
    ]
    release_pass = True
    blind_dir = results_dir / "blind-review"
    blind_dir.mkdir(exist_ok=True)
    key: dict[str, dict] = {}

    for client in clients:
        for case in selected:
            pair = [r for r in records if r["client"] == client and r["skill"] == case["skill"]]
            baseline = next(r for r in pair if r["variant"].startswith("baseline"))
            candidate = next(r for r in pair if r["variant"] == "candidate")
            if baseline["status"] != "completed" or candidate["status"] != "completed":
                lines.append(f"| {client} | {case['skill']} | — | — | — | BLOCKED |")
                release_pass = False
                continue
            delta = candidate["assertions_passed"] - baseline["assertions_passed"]
            candidate_complete = candidate["assertions_passed"] == candidate["assertions_total"]
            release_pass &= candidate_complete and delta >= 0
            outcome = "WIN" if delta > 0 else "TIE" if delta == 0 else "LOSS"
            lines.append(
                f"| {client} | {case['skill']} | {baseline['assertions_passed']}/{baseline['assertions_total']} | "
                f"{candidate['assertions_passed']}/{candidate['assertions_total']} | {delta:+d} | {outcome} |"
            )

            review_id = f"{client}-{case['skill']}"
            candidate_is_a = int(hashlib.sha256(review_id.encode()).hexdigest(), 16) % 2 == 0
            a = candidate if candidate_is_a else baseline
            b = baseline if candidate_is_a else candidate
            (blind_dir / f"{review_id}.md").write_text(
                f"# Blind review: {review_id}\n\n## Prompt\n\n{case['prompt']}\n\n"
                f"## Output A\n\n{a['output']}\n\n## Output B\n\n{b['output']}\n\n"
                "## Reviewer decision\n\nWinner: A / B / Tie\n\nReason:\n"
            )
            key[review_id] = {"A": a["variant"], "B": b["variant"]}

    (blind_dir / "key.json").write_text(json.dumps(key, indent=2) + "\n")
    lines.extend([
        "",
        "Candidate output must pass every mechanical assertion and must not score below its baseline. Mechanical checks do not replace the blind human review files in blind-review/.",
        "",
    ])
    (results_dir / "summary.md").write_text("\n".join(lines))
    print(f"Results: {results_dir}")
    return 0 if release_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
