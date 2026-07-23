#!/usr/bin/env python3
from pathlib import Path


root = Path(__file__).resolve().parents[1]
foundation = root / "skills" / "devplan-product-context" / "SKILL.md"
copied_graph = root / "skills" / "devplan-product-context" / "references" / "devplan-graph.md"
readme = (root / "README.md").read_text()
body = foundation.read_text()

failures: list[str] = []

required_foundation_text = [
    "Automatically use Devplan as ambient product memory",
    "live Devplan MCP tool descriptions as the source of truth",
    "The MCP connection is already scoped to one workspace",
    "planned, written, merged, deployed, enabled, customer-visible",
]
for text in required_foundation_text:
    if text not in body:
        failures.append(f"foundation missing required guidance: {text}")

if copied_graph.exists():
    failures.append("foundation must not bundle references/devplan-graph.md")
if "devplan-graph.md" in body:
    failures.append("foundation must not reference a copied graph schema")
if "Scope the lookup by the relevant workspace" in body:
    failures.append("foundation must not imply that an agent selects the MCP workspace")

foundation_install = "npx skills add devplaninc/devplan-skills --skill devplan-product-context"
full_install = "npx skills add devplaninc/devplan-skills\n"
if foundation_install not in readme:
    failures.append("README must include foundation-only installation")
elif full_install not in readme:
    failures.append("README must include complete-pack installation")
elif readme.index(foundation_install) > readme.index(full_install):
    failures.append("README must present foundation-only installation before the complete pack")

for question in (
    "Why are we building this feature?",
    "What should I know before changing this part of the product?",
    "What have customers said about SSO?",
):
    if question not in readme:
        failures.append(f"README missing ambient-question example: {question}")

if "Which skill should I use?" not in readme:
    failures.append("README must include first-use skill-selection guidance")

if failures:
    raise SystemExit("\n".join(failures))

print("Foundation ownership and onboarding guidance are valid.")
