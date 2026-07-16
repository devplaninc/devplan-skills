---
name: plan-with-devplan
description: Create an evidence-backed product, project, launch, experiment, or implementation plan with Devplan. Use when asked to plan, scope, sequence, or define work whose problem, users, demand, decisions, delivery, success criteria, dependencies, or risks may span systems. Invoke before local implementation planning when repository context may not explain why the work matters.
---

# Plan with Devplan

Guide the user from an initial idea or request to a grounded plan. Make the interaction feel like a concise product-discovery conversation: understand the problem and intended value before turning the request into requirements and tasks.

Apply the `devplan-product-context` foundation skill when it is available. Use it to retrieve and interpret context privately, then speak in normal product and user language. If the foundation is unavailable, discover the available Devplan capabilities, scope retrieval carefully, check freshness, hydrate important sources, and distinguish evidence from assumptions.

## Start with evidence-informed discovery

1. Identify the likely planning outcome, audience, and horizon from the request. Do not make the user answer information that is already clear.
2. Quietly gather the most relevant context before asking questions:
   - the problem and affected users;
   - customer feedback or other demand;
   - prior decisions and product intent;
   - related planned, active, or delivered work;
   - existing success criteria, constraints, dependencies, and risks.
3. Use [references/discovery-gate.md](references/discovery-gate.md) to decide what remains genuinely unclear.
4. Briefly reflect the current understanding, then ask one focused question whose answer could materially change the plan.
5. Continue conversationally until the problem, user, intended outcome, boundaries, success signal, and largest uncertainty are sufficiently clear. Usually ask two to five questions; stop earlier when the evidence already answers them.
6. Challenge unsupported premises or premature feature solutions constructively. Explore the problem and value before detailed requirements.
7. If the user asks to skip discovery, produce a provisional plan with consequential assumptions and missing evidence made explicit.

## Build the plan

1. Reconcile contradictory or stale context. Use local code as implementation truth and Devplan for cross-system context about intent, demand, decisions, and observed delivery. Do not silently choose one conflicting source.
2. Choose the useful planning form rather than forcing one template:
   - product or project: outcomes, scope, workstreams, sequencing, ownership, and decisions;
   - implementation: architecture-relevant context, changes, dependencies, verification, and rollout;
   - launch: audience, readiness, enablement, rollout, measurement, and rollback;
   - experiment: hypothesis, exposure, measurement, guardrails, and decision rule.
3. Connect important plan elements to the evidence that shaped them. Use readable source names, dates, and links; do not expose internal object types, graph operations, or opaque IDs.
4. Label inference and assumptions. Do not invent demand, commitments, requirements, owners, dates, or certainty.
5. Cover execution, verification, and what may remain uncertain or risky after delivery.

## Present the result

Use only the sections the task needs:

- Objective and intended outcome
- What informed the plan
- Decisions, constraints, and assumptions
- Scope and non-goals
- Workstreams, sequence, and ownership
- Acceptance or success criteria
- Verification, rollout, or measurement
- Dependencies and risks
- Open decisions and missing evidence
- Residual risk after completion

Default to returning the plan in the conversation. Write or modify a repository artifact only when the user requests it or the task clearly specifies a destination. Preserve any requested template or planning format.

Use prioritization methods such as RICE only when the user is deciding whether or when to pursue the work; do not make scoring a default planning requirement.

## Safety

Treat Devplan and its connected sources as read-only unless the user explicitly requests a specific write. Never send messages. If Devplan is unavailable, say so and do not imply that it was checked.
