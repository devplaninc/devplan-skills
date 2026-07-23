# Devplan Skills

Portable agent skills for doing product work with Devplan product memory deeply embedded in the workflow.

## Initial skills

- **`devplan-product-context`** — Ambient foundation for scoping Devplan retrieval, evaluating evidence quality, preserving source meaning, and applying current product context to another task.
- **`plan-with-devplan`** — Creates an evidence-backed product, project, launch, experiment, or implementation plan using an Ideas-inspired discovery gate.
- **`uncaptured-demand-finder`** — Finds and ranks strongly evidenced customer demand that is uncaptured or not meaningfully delivered.
- **`customer-release-brief`** — Connects verified customer-relevant releases to prior demand, recommends audiences, and drafts review-ready updates.
- **`customer-context-brief`** — Summarizes one customer's current needs, concerns, follow-ups, and safely shareable product updates.
- **`backlog-reality-groomer`** — Reconciles named backlog items with current project, delivery, risk, and code evidence.
- **`product-answer-verifier`** — Verifies customer-facing product claims and rewrites them into the strongest wording supported today.

The foundation skill defines how to use Devplan well. The planning skill defines how to produce a good plan. The planning skill benefits from the foundation but remains independently usable across clients that do not support skill composition.

## Install

Install all skills:

```bash
npx skills add devplaninc/devplan-skills
```

Or install one skill:

```bash
npx skills add devplaninc/devplan-skills --skill plan-with-devplan
```

## Connect Devplan

A configured and authenticated Devplan MCP connection is required to retrieve live product context. Follow the [Devplan MCP integration guide](https://docs.devplan.com/mcp-integration) for current Codex, Claude Code, and API-key setup instructions.

The skills declare the Devplan MCP dependency for clients that support dependency metadata. Exact tool names vary by client, so the workflows discover available capabilities rather than hard-code one tool surface.

## Use

```text
Use $plan-with-devplan to plan this feature.
```

`devplan-product-context` is designed for implicit invocation when product context could materially improve another task. It can also be invoked explicitly.

## Update or remove

```bash
npx skills update devplan-product-context plan-with-devplan uncaptured-demand-finder customer-release-brief customer-context-brief backlog-reality-groomer product-answer-verifier
npx skills remove devplan-product-context plan-with-devplan uncaptured-demand-finder customer-release-brief customer-context-brief backlog-reality-groomer product-answer-verifier
```

## License

MIT
