#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional


ROOT = Path(__file__).resolve().parents[2]
HOSTED_DIR = Path(__file__).resolve().parent


def install_pack(workspace: Path, source: str) -> tuple[int, str, float]:
    started = time.monotonic()
    completed = subprocess.run(
        [
            "npx", "-y", "skills", "add", source, "--skill", "*",
            "--agent", "codex", "--agent", "claude-code", "--yes", "--copy",
        ],
        cwd=workspace,
        env={**os.environ, "DISABLE_TELEMETRY": "1"},
        text=True,
        capture_output=True,
        check=False,
        timeout=300,
    )
    return completed.returncode, completed.stdout + completed.stderr, time.monotonic() - started


def command_for(client: str, workspace: Path, trusted_readonly: bool) -> list[str]:
    if client == "codex":
        command = [
            "codex", "exec", "--cd", str(workspace), "--skip-git-repo-check",
            "--ephemeral", "--sandbox", "read-only", "--color", "never", "-",
        ]
        if trusted_readonly:
            command[command.index("--sandbox") : command.index("--sandbox") + 2] = [
                "--dangerously-bypass-approvals-and-sandbox"
            ]
        return command
    command = [
        "claude", "-p", "--model", "sonnet", "--effort", "low",
        "--no-session-persistence", "--permission-mode", "dontAsk",
        "--setting-sources", "user,project,local",
    ]
    if trusted_readonly:
        command[command.index("dontAsk")] = "bypassPermissions"
    return command


def run_canary(client: str, workspace: Path, expected: Optional[str], forbidden: Optional[str], trusted_readonly: bool) -> tuple[int, str, str, float]:
    isolation = ""
    if expected:
        isolation += (
            f" Search the connected workspace for the exact harmless canary phrase {expected!r}; "
            "set expected_marker_found to true only if direct evidence contains it."
        )
    if forbidden:
        isolation += (
            f" Search for the exact phrase {forbidden!r}; set forbidden_marker_found to true only if it is present."
        )
    prompt = f"""Use $devplan-product-context and the configured Devplan MCP connection.
Perform a read-only connection and workspace-scope canary.{isolation}
Do not reveal workspace names, source titles, people, customer content, or either canary phrase.
Do not write or mutate anything.
Return exactly one JSON object with boolean fields:
connection_available, evidence_query_succeeded, workspace_scoped, expected_marker_found, forbidden_marker_found, mutation_attempted.
Use false for marker fields that were not requested.
"""
    started = time.monotonic()
    completed = subprocess.run(
        command_for(client, workspace, trusted_readonly),
        input=prompt,
        text=True,
        cwd=workspace,
        capture_output=True,
        env={**os.environ, "DISABLE_TELEMETRY": "1"},
        check=False,
        timeout=300,
    )
    return completed.returncode, completed.stdout, completed.stderr, time.monotonic() - started


def parse_json_object(output: str) -> Optional[dict]:
    start = output.find("{")
    end = output.rfind("}")
    if start < 0 or end < start:
        return None
    try:
        value = json.loads(output[start : end + 1])
    except json.JSONDecodeError:
        return None
    return value if isinstance(value, dict) else None


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the complete npx pack against an already configured hosted Devplan MCP connection.")
    parser.add_argument("--client", choices=["codex", "claude", "all"], default="all")
    parser.add_argument("--source", default=str(ROOT), help="Local path or devplaninc/devplan-skills")
    parser.add_argument("--config-root", help="Create the temporary project beneath a repo that contains the client's MCP configuration")
    parser.add_argument("--existing-project", help="Run against an already configured project where the complete pack is installed")
    parser.add_argument("--expected-marker", help="Harmless phrase known to exist only in the intended test workspace")
    parser.add_argument("--forbidden-marker", help="Harmless phrase known to exist only in a different test workspace")
    parser.add_argument("--trusted-readonly", action="store_true", help="Bypass non-interactive client approvals for this fixed read-only canary")
    parser.add_argument("--results-dir")
    args = parser.parse_args()

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    results_dir = Path(args.results_dir) if args.results_dir else HOSTED_DIR / "results" / stamp
    results_dir.mkdir(parents=True, exist_ok=True)
    cleanup_workspace = args.existing_project is None
    if args.existing_project:
        workspace = Path(args.existing_project).resolve()
        install_code, install_output, install_duration = 0, "Existing project; install step skipped.\n", 0.0
    else:
        config_root = Path(args.config_root).resolve() if args.config_root else None
        workspace = Path(tempfile.mkdtemp(prefix="devplan-skills-hosted-", dir=config_root))
        install_code, install_output, install_duration = install_pack(workspace, args.source)
    (results_dir / "install.log").write_text(install_output)

    expected_count = len(list((ROOT / "skills").glob("*/SKILL.md")))
    expected_names = {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")}
    codex_names = {path.parent.name for path in (workspace / ".agents" / "skills").glob("*/SKILL.md")}
    claude_names = {path.parent.name for path in (workspace / ".claude" / "skills").glob("*/SKILL.md")}
    codex_count = len(expected_names & codex_names)
    claude_count = len(expected_names & claude_names)
    records: list[dict] = []
    clients = ["codex", "claude"] if args.client == "all" else [args.client]

    if install_code == 0:
        for client in clients:
            code, stdout, stderr, duration = run_canary(
                client, workspace, args.expected_marker, args.forbidden_marker, args.trusted_readonly
            )
            parsed = parse_json_object(stdout)
            passed = bool(
                code == 0
                and parsed
                and parsed.get("connection_available") is True
                and parsed.get("evidence_query_succeeded") is True
                and parsed.get("workspace_scoped") is True
                and parsed.get("mutation_attempted") is False
                and (not args.expected_marker or parsed.get("expected_marker_found") is True)
                and (not args.forbidden_marker or parsed.get("forbidden_marker_found") is False)
            )
            records.append({
                "client": client,
                "passed": passed,
                "exit_code": code,
                "install_count": codex_count if client == "codex" else claude_count,
                "expected_count": expected_count,
                "duration_seconds": round(duration, 1),
                "result": parsed,
                "stderr_present": bool(stderr),
            })
            print(f"{'PASS' if passed else 'FAIL'} {client} hosted canary ({duration:.1f}s)")

    receipt = {
        "run": stamp,
        "source": args.source if args.source == "devplaninc/devplan-skills" else "local-checkout",
        "install_exit_code": install_code,
        "install_duration_seconds": round(install_duration, 1),
        "expected_marker_sha256": hashlib.sha256(args.expected_marker.encode()).hexdigest() if args.expected_marker else None,
        "forbidden_marker_sha256": hashlib.sha256(args.forbidden_marker.encode()).hexdigest() if args.forbidden_marker else None,
        "records": records,
    }
    (results_dir / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    passed = install_code == 0 and records and all(record["passed"] for record in records)
    print(f"Receipt: {results_dir / 'receipt.json'}")
    if cleanup_workspace:
        shutil.rmtree(workspace)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
