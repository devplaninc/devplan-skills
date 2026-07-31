#!/usr/bin/env python3
import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = ROOT / "release-manifest.json"


def build(version: str) -> dict:
    files = {}
    for path in sorted((ROOT / "skills").rglob("*")):
        if path.is_file() and path.name != ".DS_Store":
            relative = str(path.relative_to(ROOT))
            files[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
    return {
        "version": version,
        "distribution": "npx skills add devplaninc/devplan-skills --skill '*'",
        "skill_count": len(list((ROOT / "skills").glob("*/SKILL.md"))),
        "files": files,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or verify the deterministic skill-pack release manifest.")
    parser.add_argument("--version", default="0.1.0")
    parser.add_argument("--print", action="store_true", dest="print_manifest")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    expected = build(args.version)

    if args.print_manifest:
        print(json.dumps(expected, indent=2))
    if args.check:
        if not MANIFEST_PATH.exists():
            raise SystemExit("release-manifest.json is missing")
        actual = json.loads(MANIFEST_PATH.read_text())
        if actual != expected:
            raise SystemExit("release-manifest.json is stale; inspect changes, then regenerate it intentionally")
        print(f"Release manifest matches {expected['skill_count']} skills and {len(expected['files'])} files.")
    if not args.print_manifest and not args.check:
        parser.error("choose --print or --check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
