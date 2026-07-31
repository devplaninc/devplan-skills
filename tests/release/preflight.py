#!/usr/bin/env python3
import argparse
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def command(*args: str) -> str:
    return subprocess.run(args, cwd=ROOT, check=True, text=True, capture_output=True).stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Check non-behavioral prerequisites before tagging a release.")
    parser.add_argument("--allow-private", action="store_true", help="Allow a private repository for a controlled customer pilot")
    args = parser.parse_args()
    failures: list[str] = []
    manifest = json.loads((ROOT / "release-manifest.json").read_text())
    tag = f"v{manifest['version']}"

    if command("git", "branch", "--show-current") != "main":
        failures.append("release must be prepared from main")
    if command("git", "status", "--porcelain"):
        failures.append("working tree must be clean")
    if tag in command("git", "tag", "--list", tag).splitlines():
        failures.append(f"tag {tag} already exists")

    try:
        visibility = command("gh", "api", "repos/devplaninc/devplan-skills", "--jq", ".visibility")
        if visibility != "public" and not args.allow_private:
            failures.append("repository must be public for unauthenticated npx distribution")
    except (subprocess.CalledProcessError, FileNotFoundError):
        failures.append("could not verify GitHub repository visibility")

    if failures:
        raise SystemExit("\n".join(failures))
    print(f"Release preflight passed for {tag}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
