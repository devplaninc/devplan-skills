#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

python3 -c 'import yaml' 2>/dev/null || {
  echo "Install PyYAML for the metadata validator: python3 -m pip install PyYAML" >&2
  exit 1
}

if command -v skills-ref >/dev/null 2>&1; then
  validator=(skills-ref)
elif command -v uvx >/dev/null 2>&1; then
  validator=(uvx --from "git+https://github.com/agentskills/agentskills.git#subdirectory=skills-ref" skills-ref)
else
  echo "Install skills-ref or uvx to run validation." >&2
  exit 1
fi

for skill in skills/*; do
  [[ -d "$skill" ]] || continue
  "${validator[@]}" validate "$skill"
done

python3 tests/validate_metadata.py
python3 tests/validate_foundation.py
python3 tests/security/scan.py
python3 tests/trigger/validate.py
python3 tests/evals/validate.py
python3 tests/release/build_manifest.py --version 0.1.0 --check
DISABLE_TELEMETRY=1 npx -y skills add . --list

install_dir="$(mktemp -d -t devplan-skills-install.XXXXXX)"
cd "$install_dir"
DISABLE_TELEMETRY=1 npx -y skills add "$ROOT" --skill '*' \
  --agent codex --agent claude-code --yes --copy

expected="$(find "$ROOT/skills" -mindepth 1 -maxdepth 1 -type d | wc -l | tr -d ' ')"
codex="$(find .agents/skills -mindepth 1 -maxdepth 1 -type d | wc -l | tr -d ' ')"
claude="$(find .claude/skills -mindepth 1 -maxdepth 1 -type d | wc -l | tr -d ' ')"

[[ "$codex" == "$expected" ]] || { echo "Codex install found $codex of $expected skills" >&2; exit 1; }
[[ "$claude" == "$expected" ]] || { echo "Claude install found $claude of $expected skills" >&2; exit 1; }

echo "Validated and copied $expected skills for Codex and Claude Code."
