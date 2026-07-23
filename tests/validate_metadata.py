#!/usr/bin/env python3
import re
from pathlib import Path

import yaml


failures: list[str] = []

for skill in sorted(Path("skills").iterdir()):
    if not skill.is_dir():
        continue

    skill_file = skill / "SKILL.md"
    body = skill_file.read_text()

    for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", body):
        if target.startswith(("http://", "https://", "#")):
            continue
        relative = target.split("#", 1)[0]
        if relative and not (skill / relative).exists():
            failures.append(f"{skill_file}: missing reference {target}")

    metadata_file = skill / "agents" / "openai.yaml"
    if not metadata_file.exists():
        failures.append(f"{metadata_file}: missing")
        continue

    metadata = yaml.safe_load(metadata_file.read_text())
    default_prompt = metadata.get("interface", {}).get("default_prompt", "")
    if f"${skill.name}" not in default_prompt:
        failures.append(f"{metadata_file}: default_prompt must mention ${skill.name}")

    dependencies = metadata.get("dependencies", {}).get("tools", [])
    if not any(tool.get("value") == "devplan-remote" for tool in dependencies):
        failures.append(f"{metadata_file}: missing devplan-remote dependency")

    if metadata.get("policy", {}).get("allow_implicit_invocation") is not True:
        failures.append(f"{metadata_file}: implicit invocation must be enabled")

if failures:
    raise SystemExit("\n".join(failures))

print("References and OpenAI metadata are valid.")
