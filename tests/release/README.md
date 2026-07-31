# Release behavior tests

This suite verifies the release-critical behavior of `devplan-product-context` and `plan-with-devplan` without using Devplan's internal workspace.

This is one layer of the release gate. `tests/trigger/` covers implicit selection for all 20 skills, `tests/evals/` compares every skill with a baseline, `tests/hosted/` covers the real npx/MCP path, and `tests/security/` checks distributed files and dependencies.

It installs the current repository into a clean temporary project and runs six positive plus three negative or fallback cases against a fictional Devplan workspace export. The same cases run independently in Codex and Claude Code.

## What it covers

- explicit and implicit foundation invocation;
- ordinary product questions invoking the ambient foundation without naming a skill;
- Ideas-style evidence-informed discovery;
- evidence use and plain-language answers;
- challenging unsupported premises;
- safe behavior when Devplan is unavailable;
- no invented customer demand or delivery claims.

The fixture validates skill behavior, not live MCP authentication or ingestion. A local MCP smoke check with an isolated synthetic user and workspace is recorded in [`results/2026-07-23.md`](results/2026-07-23.md). A hosted MCP check from an external customer account remains a useful final check before public release because it exercises production authentication and tenant isolation.

## Run

Prerequisites:

- Node.js and `npx`;
- authenticated `codex` and `claude` CLIs;
- Python 3.9 or newer.

Run both supported clients:

```bash
./tests/release/run.sh --client all
```

Run one client or case:

```bash
./tests/release/run.sh --client codex
./tests/release/run.sh --client claude --case positive-plan-discovery
```

The command writes raw outputs and an automated first-pass evaluation under `tests/release/results/runs/`. Review every failed case and spot-check passing cases before release.

After changing only the concept checks, re-evaluate unchanged saved outputs without rerunning either model:

```bash
python3 tests/release/evaluate.py tests/release/results/runs/<run-id>
```

## Pass criteria

Every case must satisfy the workflow and result-shape expectations in [`cases.json`](cases.json). Both clients must pass all nine release-critical cases. A wording difference is acceptable; an invented fact, hidden evidence limitation, unsafe availability claim, or missed discovery gate is not.
