#!/usr/bin/env python3
import re
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
ALLOWED_REMOTE_HOSTS = {"https://app.devplan.com", "https://docs.devplan.com"}
SECRET_PATTERNS = {
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "bearer token": re.compile(r"(?i)authorization\s*:\s*bearer\s+\S+"),
    "OpenAI-style secret": re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
}
PRIVATE_PATTERNS = {
    "local absolute path": re.compile(r"/(?:Users|home)/[^/\s]+/"),
    "localhost dependency": re.compile(r"https?://(?:localhost|127\.0\.0\.1)"),
    "internal workspace URL": re.compile(r"app\.devplan\.com/company/\d+"),
}


def main() -> int:
    failures: list[str] = []
    for path in sorted(SKILLS.rglob("*")):
        if path.is_symlink():
            failures.append(f"{path.relative_to(ROOT)}: symlinks are not allowed in the distributed pack")
            continue
        if not path.is_file():
            continue
        relative = path.relative_to(ROOT)
        if path.stat().st_mode & 0o111:
            failures.append(f"{relative}: executable files require explicit security review")
        text = path.read_text(errors="replace")
        for label, pattern in {**SECRET_PATTERNS, **PRIVATE_PATTERNS}.items():
            if pattern.search(text):
                failures.append(f"{relative}: contains {label}")
        for url in re.findall(r"https?://[^\s)\]>'\"]+", text):
            if not any(url.startswith(host) for host in ALLOWED_REMOTE_HOSTS):
                failures.append(f"{relative}: unapproved remote URL {url}")

    for skill_file in sorted(SKILLS.glob("*/SKILL.md")):
        body = skill_file.read_text()
        if "read-only" not in body:
            failures.append(f"{skill_file.relative_to(ROOT)}: missing read-only default")
        metadata_path = skill_file.parent / "agents" / "openai.yaml"
        metadata = yaml.safe_load(metadata_path.read_text())
        tools = metadata.get("dependencies", {}).get("tools", [])
        if len(tools) != 1 or tools[0].get("value") != "devplan-remote":
            failures.append(f"{metadata_path.relative_to(ROOT)}: unexpected tool dependency set")
        if tools and tools[0].get("url") != "https://app.devplan.com/api/v1/mcp":
            failures.append(f"{metadata_path.relative_to(ROOT)}: unexpected MCP endpoint")

    if failures:
        raise SystemExit("\n".join(failures))
    print("Security scan passed: no executables, secrets, local paths, internal workspace URLs, or unapproved remote dependencies.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
