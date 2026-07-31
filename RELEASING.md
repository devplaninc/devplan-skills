# Releasing Devplan Skills

The first release distributes all 20 skills through:

```bash
npx skills add devplaninc/devplan-skills --skill '*'
```

## Release gates

1. **Static integrity**
   - `./tests/validate.sh`
   - Security scan passes.
   - `release-manifest.json` matches the exact skill files.
2. **Selection behavior**
   - Every skill passes positive and near-miss trigger thresholds in Codex and Claude Code.
   - Review collisions between adjacent skills.
3. **Incremental value**
   - Every candidate passes its mechanical assertions and does not regress against foundation-only or no-skill baseline.
   - Blind human review is complete for customer-facing and high-consequence outputs.
4. **Hosted behavior**
   - All 20 install from the GitHub npx source in clean Codex and Claude Code projects.
   - Hosted MCP canary succeeds without mutation or raw-content capture.
   - Two separately authenticated test workspaces pass mutually exclusive canary checks.
5. **Customer evidence**
   - Customers, rather than synthetic fixtures alone, complete real product tasks.
   - Record setup friction, selected skill, usefulness, factual corrections, latency, and whether they would reuse the workflow.
6. **Distribution**
   - Public docs make Skills the primary onboarding path and use current MCP names.
   - Repository visibility supports the intended customers. A private pilot requires GitHub access; unauthenticated npx distribution requires a public repository.
   - Changelog and version are final; open release issues reflect current state.

## Commands

```bash
./tests/validate.sh
python3 tests/trigger/run.py --client all --repeats 3
python3 tests/evals/run.py --client all
python3 tests/hosted/run.py --client all
python3 tests/release/preflight.py --allow-private  # controlled pilot only
```

After every skill edit, print the proposed deterministic manifest, review its diff, and update `release-manifest.json` intentionally:

```bash
python3 tests/release/build_manifest.py --version 0.1.0 --print
```

Only tag `v0.1.0` after every gate above is supported by saved evidence. Do not treat harness existence as proof that the harness passed.
