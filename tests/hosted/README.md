# Hosted MCP and customer setup checks

This check installs all 20 skills through the same `npx skills add` path customers use, then asks an already configured Codex or Claude Code client to perform a read-only hosted MCP canary.

Run it first with an internal hosted account:

```bash
python3 tests/hosted/run.py --client all --config-root /path/to/repo-with-mcp-config
```

If the MCP configuration is project-scoped, install the pack into that project and test it in place:

```bash
python3 tests/hosted/run.py --client all --existing-project /path/to/configured-project
```

Non-interactive Codex may cancel even read-only MCP calls when approval hooks cannot be answered. In a controlled test environment, add `--trusted-readonly`; it bypasses approvals and sandboxing only for the fixed canary prompt. Do not use that flag with arbitrary prompts or unreviewed skills.

For customer or tenant-isolation validation, create harmless unique canary phrases in two dedicated test workspaces, then run each credential/profile separately:

```bash
python3 tests/hosted/run.py --client codex \
  --source devplaninc/devplan-skills \
  --expected-marker "intended-workspace-canary" \
  --forbidden-marker "other-workspace-canary"
```

The receipt stores only SHA-256 hashes of marker arguments and boolean results. It must not contain workspace names, customer data, source titles, or raw Devplan evidence.

## Customer matrix

For broad testing, cover each row with at least one fresh user:

| Client | Authentication | Install state | Required checks |
| --- | --- | --- | --- |
| Codex Desktop/CLI | OAuth | Fresh | all 20 installed, MCP canary, expected marker only, ambient foundation use |
| Claude Code | OAuth | Fresh | all 20 installed, MCP canary, expected marker only, ambient foundation use |
| Codex Desktop/CLI | API key when OAuth is blocked | Fresh | same checks plus revocation and reauthentication |
| Claude Code | API key when OAuth is blocked | Fresh | same checks plus revocation and reauthentication |
| Both | Existing connection | Update | `npx skills update`, no duplicate or stale skill copies |
| Both | Existing connection | Remove/reinstall | removal succeeds, reinstall restores exactly 20 skills |

Tenant isolation is not proven by a single successful account. It requires two separately authenticated workspaces with mutually exclusive canaries.
