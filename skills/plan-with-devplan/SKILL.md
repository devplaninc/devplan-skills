---
name: plan-with-devplan
description: Create an evidence-backed product, project, launch, or experiment plan with Devplan. Use when asked to clarify a problem, define outcomes and scope, sequence workstreams, establish success criteria, or plan delivery whose demand, decisions, dependencies, or risks may span systems. Exclude technical implementation plans centered on architecture, components, data, APIs, migrations, testing, or observability; use technical-plan-with-devplan for those.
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
4. When the user directly asks for a plan and the evidence is sufficient to create a useful, reversible version, produce a provisional plan in the current response. Put unresolved choices under assumptions or open decisions instead of withholding the requested artifact.
5. Ask one focused question only when its answer would change the underlying problem, commitment, or strategic direction enough that presenting either plan would be misleading. Otherwise continue with the plan and make the consequential uncertainty explicit. If discovery is needed, usually ask two to five questions and stop earlier when the evidence already answers them.
6. Challenge unsupported premises or premature feature solutions constructively. Explore the problem and value before detailed requirements.
7. If the user asks to skip discovery, produce a provisional plan with consequential assumptions and missing evidence made explicit.

## Build the plan

1. Reconcile contradictory or stale context. Use local code as implementation truth and Devplan for cross-system context about intent, demand, decisions, and observed delivery. Do not silently choose one conflicting source.
2. Choose the useful planning form rather than forcing one template:
   - product or project: outcomes, scope, workstreams, sequencing, ownership, and decisions;
   - launch: audience, readiness, enablement, rollout, measurement, and rollback;
   - experiment: hypothesis, exposure, measurement, guardrails, and decision rule.
3. Connect important plan elements to the evidence that shaped them. Use readable source names, dates, and links; do not expose internal object types, graph operations, or opaque IDs.
4. Label inference and assumptions. Do not invent demand, commitments, requirements, owners, dates, or certainty.
5. Cover execution, verification, and what may remain uncertain or risky after delivery.
6. A requested plan must include an explicit objective or intended outcome, bounded scope, acceptance or success criteria, and material dependencies or risks. Do not return only a discovery question when those elements can be grounded in available evidence.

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

When the requested artifact is primarily a technical implementation plan - architecture, components, data or API changes, migrations, testing, observability, or technical rollout - apply `technical-plan-with-devplan` instead. This skill may establish the product problem and intended outcome first, but should not duplicate the technical design.

## Safety

Treat Devplan and its connected sources as read-only unless the user explicitly requests a specific write. Never send messages. If Devplan is unavailable, say so and do not imply that it was checked.
