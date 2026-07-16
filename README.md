# Devplan Skills

Portable agent skills for doing product work with Devplan product memory deeply embedded in the workflow.

## Initial skills

- **`devplan-product-context`** — Ambient foundation for scoping Devplan retrieval, evaluating evidence quality, preserving source meaning, and applying current product context to another task.
- **`plan-with-devplan`** — Creates an evidence-backed product, project, launch, experiment, or implementation plan using an Ideas-inspired discovery gate.

The foundation skill defines how to use Devplan well. The planning skill defines how to produce a good plan. The planning skill benefits from the foundation but remains independently usable across clients that do not support skill composition.

## Install

Install both skills:

```bash
npx skills add devplaninc/devplan-skills
```

Or install one skill:

```bash
npx skills add devplaninc/devplan-skills --skill plan-with-devplan
```

A configured and authenticated Devplan product-memory integration is required to retrieve live evidence. Exact tool names vary by agent client, so the skills discover capabilities rather than hard-code one tool surface.

## Use

```text
Use $plan-with-devplan to plan this feature.
```

`devplan-product-context` is designed for implicit invocation when product context could materially improve another task. It can also be invoked explicitly.
