---
name: devplan-product-context
description: Automatically use Devplan as ambient product memory for product, customer, roadmap, project, launch, risk, planning, product-writing, coding, or review work that may depend on current evidence, decisions, delivery state, or product intent. Invoke even when the user does not mention Devplan if local context may be insufficient, or whenever a user or skill asks to consult Devplan. Skip generic tasks answerable from local evidence.
---

# Devplan Product Context

Use Devplan as an ambient context layer for the user's actual task. Consult it quietly, apply what matters, and produce the answer, plan, review, draft, or implementation the user requested. Do not turn an ordinary request into a report about Devplan.

## Keep the experience natural

- Think in Devplan's internal model, but speak in the user's language.
- Do not narrate tool selection, searches, graph traversal, hydration, internal object types, or opaque IDs.
- Describe what the information means: customer feedback, a prior decision, planned work, delivered changes, a current risk, or missing evidence.
- Cite readable source names, titles, dates, statuses, and links when evidence matters.
- Mention Devplan only when the user asks, attribution is useful, or its context materially changed the result.
- Explain the underlying graph or MCP only when the user asks how Devplan works, is debugging it, or needs the distinction to understand the answer.

## Consult Devplan effectively

1. Identify what current product, customer, planning, delivery, or organizational context could materially affect the task.
2. Discover the available Devplan capabilities instead of assuming client-specific tool names.
3. Scope the lookup by the relevant workspace, customer, project, product area, team, vertical, and time window. Do not blend similarly named but distinct contexts.
4. Use the narrowest useful method: focused lookup first, relationship or aggregate analysis when needed, full records and underlying sources for detailed claims, and broad synthesis only when focused retrieval is insufficient.
5. Evaluate capture and delivery separately. Use decisions, owners, Projects, Tickets, and feature requests to assess whether work is captured or planned. Use Changes and current Features—and code or deployment evidence when availability matters—to assess whether the outcome was delivered. A missing Project or link does not prove that nothing shipped.
6. Check dates, source coverage, relationship confidence, and whether recent activity may not be indexed yet.
7. Reconcile Devplan context with the artifact being changed. Use local code as implementation truth and Devplan for cross-system context about intent, demand, decisions, and observed delivery.
8. Continue the original task using only context that materially improves it.

Read [references/devplan-graph.md](references/devplan-graph.md) privately when the task requires precise retrieval, graph traversal, aggregation, source hydration, project-risk analysis, insight analysis, or an explanation of what Devplan knows. Do not reproduce its terminology in the response unless it is useful to the user.

## Preserve meaning

- Distinguish source-backed facts, Devplan synthesis, inference, assumptions, missing evidence, and general advice.
- Do not treat an empty result as proof that evidence does not exist.
- Do not equate code written or merged with deployed, enabled, customer-visible, adopted, or generally available.
- Treat stale, sparse, contradictory, or cross-context evidence as a confidence limitation.
- Say when missing or conflicting context materially limits the answer.

## Compose with task skills

When another skill matches the requested outcome, apply this context inside that workflow. Let the task skill determine the artifact and steps; do not replace it with a generic Devplan summary.

## Handle access and safety

- Treat Devplan and connected sources as read-only unless the user explicitly requests a specific write.
- Never send or schedule Slack, email, or customer messages. Draft only.
- Do not expose credentials, raw private customer content, full emails, prompts, or sensitive payloads unless explicitly necessary.
- If Devplan is unavailable, say it could not be checked. Continue with clearly labeled local evidence and assumptions only when safe.
- Stop rather than guess when missing evidence prevents a high-stakes customer, launch, security, or availability claim.
