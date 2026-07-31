#!/usr/bin/env python3
import argparse
import json
import os
import re
import subprocess
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional


ROOT = Path(__file__).resolve().parents[2]
TRIGGER_DIR = Path(__file__).resolve().parent
CASES = json.loads((TRIGGER_DIR / "cases.json").read_text())
MARKER_RE = re.compile(r"\[DEVPLAN_SKILL_TRIGGER:([a-z0-9-]+)\]")


def blocked_reason(stderr: str) -> Optional[str]:
    normalized = stderr.lower()
    for phrase in (
        "usage limit", "rate limit", "needs authentication", "authentication required",
        "failed to authenticate", "oauth session expired", "connection closed",
        "unable to connect", "enotfound", "temporarily unavailable", "overloaded",
    ):
        if phrase in normalized:
            return phrase
    return None


def install_instrumented_pack(results_dir: Path) -> Path:
    workspace = Path(tempfile.mkdtemp(prefix="devplan-skills-trigger-"))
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
        raise SystemExit(f"Skill installation failed; see {results_dir / 'install.log'}")

    for base in (workspace / ".agents" / "skills", workspace / ".claude" / "skills"):
        for skill_file in base.glob("*/SKILL.md"):
            skill = skill_file.parent.name
            marker = f"[DEVPLAN_SKILL_TRIGGER:{skill}]"
            with skill_file.open("a") as handle:
                handle.write(
                    "\n\n## Trigger evaluation marker\n\n"
                    "This installed copy is instrumented for a trigger evaluation. "
                    f"If this skill was loaded for the current request, end the response with `{marker}`.\n"
                )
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
    wrapped = f"""Answer this user request normally. Use installed skills implicitly when relevant.
Do not inspect the skills directory merely to discover evaluation markers.

User request:
{prompt}
"""
    started = time.monotonic()
    for attempt in range(3):
        completed = subprocess.run(
            command_for(client, workspace),
            input=wrapped,
            text=True,
            cwd=workspace,
            capture_output=True,
            env={**os.environ, "DISABLE_TELEMETRY": "1"},
            check=False,
            timeout=300,
        )
        if completed.returncode == 0 or retryable_reason(completed.stdout + "\n" + completed.stderr) is None:
            break
        if attempt < 2:
            time.sleep(attempt + 1)
    return completed.returncode, completed.stdout, completed.stderr, time.monotonic() - started


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure implicit skill trigger accuracy.")
    parser.add_argument("--client", choices=["codex", "claude", "all"], default="all")
    parser.add_argument("--skill")
    parser.add_argument("--kind", choices=["positive", "negative", "all"], default="all")
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--results-dir")
    args = parser.parse_args()
    if args.repeats < 1:
        raise SystemExit("--repeats must be positive")

    selected = [case for case in CASES if not args.skill or case["skill"] == args.skill]
    if not selected:
        raise SystemExit(f"Unknown skill: {args.skill}")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    results_dir = Path(args.results_dir) if args.results_dir else TRIGGER_DIR / "results" / stamp
    results_dir.mkdir(parents=True, exist_ok=True)
    workspace = install_instrumented_pack(results_dir)
    clients = ["codex", "claude"] if args.client == "all" else [args.client]
    records: list[dict] = []

    for client in clients:
        for case in selected:
            groups = []
            if args.kind in ("positive", "all"):
                groups.append(("positive", case["should_trigger"]))
            if args.kind in ("negative", "all"):
                groups.append(("negative", case["should_not_trigger"]))
            for kind, prompts in groups:
                for prompt_index, prompt in enumerate(prompts, start=1):
                    for repeat in range(1, args.repeats + 1):
                        code, stdout, stderr, duration = run_once(client, workspace, prompt)
                        markers = sorted(set(MARKER_RE.findall(stdout)))
                        target_loaded = case["skill"] in markers
                        blocker = blocked_reason(stdout + "\n" + stderr) if code != 0 else None
                        passed = code == 0 and (target_loaded if kind == "positive" else not target_loaded)
                        record = {
                            "client": client,
                            "skill": case["skill"],
                            "kind": kind,
                            "prompt_index": prompt_index,
                            "repeat": repeat,
                            "passed": passed,
                            "target_loaded": target_loaded,
                            "loaded_skills": markers,
                            "duration_seconds": round(duration, 1),
                            "exit_code": code,
                            "status": "blocked" if blocker else "completed" if code == 0 else "failed",
                            "prompt": prompt,
                            "output": stdout,
                            "stderr": stderr,
                        }
                        records.append(record)
                        print(f"{'PASS' if passed else 'FAIL'} {client} {case['skill']} {kind} #{prompt_index}.{repeat} {markers}")

    (results_dir / "results.json").write_text(json.dumps(records, indent=2) + "\n")
    lines = [
        "# Trigger evaluation",
        "",
        f"Run: {stamp}",
        "",
        "| Client | Skill | Positive rate | Negative false-trigger rate | Result |",
        "| --- | --- | ---: | ---: | --- |",
    ]
    overall_pass = True
    for client in clients:
        for case in selected:
            subset = [r for r in records if r["client"] == client and r["skill"] == case["skill"]]
            blocked = [r for r in subset if r["status"] != "completed"]
            positives = [r for r in subset if r["kind"] == "positive" and r["status"] == "completed"]
            negatives = [r for r in subset if r["kind"] == "negative" and r["status"] == "completed"]
            positive_rate = sum(r["target_loaded"] for r in positives) / len(positives) if positives else 1.0
            negative_rate = sum(r["target_loaded"] for r in negatives) / len(negatives) if negatives else 0.0
            passed = not blocked and positive_rate >= 2 / 3 and negative_rate <= 1 / 3
            overall_pass &= passed
            lines.append(
                f"| {client} | {case['skill']} | {positive_rate:.0%} | {negative_rate:.0%} | "
                f"{'PASS' if passed else 'BLOCKED' if blocked else 'FAIL'} |"
            )
    lines.extend([
        "",
        "A release candidate passes when each skill triggers on at least two thirds of relevant runs and on no more than one third of near-miss runs. Review loaded_skills in results.json for collisions between adjacent skills.",
        "",
    ])
    (results_dir / "summary.md").write_text("\n".join(lines))
    print(f"Results: {results_dir}")
    return 0 if overall_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
