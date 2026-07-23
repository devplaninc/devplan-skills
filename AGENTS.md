# Devplan Skills Repository

This repository contains portable, customer-facing Agent Skills that help product and engineering teams use Devplan context in everyday work. Treat the repository as both a working skill pack and a public Devplan product surface.

## Repository structure

- `skills/` contains public skills. Every skill requires `SKILL.md` and `agents/openai.yaml`.
- `skills/devplan-product-context/` is the shared foundation for using Devplan product context well.
- `skills/create-devplan-skill/` is the default workflow for creating or substantially revising a skill in this pack.
- `tests/` contains structural validation and fixture-backed release tests.

## Skills

Use `$create-devplan-skill` at `skills/create-devplan-skill/SKILL.md` for new skills and substantive revisions. Keep public skills thin, customer-generic, and free of private data or local assumptions.

Treat live Devplan MCP tool descriptions as authoritative for graph capabilities and retrieval. Let `devplan-product-context` own the durable behavior for interpreting and applying that context. Preserve unrelated working-tree changes.

## Documentation and brand

- Capitalize the brand as `Devplan`.
- Keep `README.md` useful to a new visitor: lead with the outcome, show a fast path to value, use plain language, and keep installation instructions current.
- Group skills by the customer job they perform rather than exposing internal development history.

## Validation

Run before committing skill changes:

```bash
./tests/validate.sh
```

For a release candidate, also run the fixture-backed suite in both supported clients:

```bash
./tests/release/run.sh --client all
```

Work is complete when validation passes, the skill tree is discoverable and installable, relevant release cases pass, and the diff contains no private or unrelated material.
