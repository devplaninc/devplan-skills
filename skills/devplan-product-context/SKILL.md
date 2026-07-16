---
name: devplan-product-context
description: Use Devplan as ambient product memory for product, customer, roadmap, project, launch, risk, planning, product-writing, coding, or review work that may depend on current terminology, customer evidence, decisions, cross-tool history, delivery state, acceptance criteria, organizational context, or product intent. Invoke even when the user does not explicitly mention Devplan if local files may not explain why the work matters. Skip generic tasks fully answerable from local evidence.
---

# Devplan Product Context

Use Devplan to improve the user's requested task, not to produce a separate generic report. Treat it as maintained product memory that complements local files and direct user context.

## Apply the evidence protocol

1. Determine which product truth could materially affect the task: terminology, customer demand, prior decisions, planned work, delivery state, acceptance criteria, risks, or recent changes.
2. Discover the available Devplan capabilities instead of assuming client-specific tool names.
3. Scope retrieval by the relevant workspace, customer, project, product area, team, vertical, and time window. Do not blend similarly named but distinct contexts.
4. Retrieve the smallest useful evidence set. Start with focused entity, project, or graph retrieval; use broader synthesis only when focused retrieval is insufficient. Hydrate identifiers before making specific claims when detail lookup is available.
5. Check source coverage, dates, and freshness. Recent meetings, tickets, discussions, or code may not be indexed yet.
6. Reconcile Devplan evidence with the artifact being changed. Use local code as implementation truth and Devplan as cross-system evidence of intent, demand, decisions, and observed delivery.
7. Continue the original task, including only findings that materially affect its answer or result.

## Preserve evidence meaning

- Distinguish source-backed facts, Devplan synthesis, inference, assumptions, missing evidence, and general advice.
- Cite the source type, title or name, date, and stable link or identifier when available.
- Do not treat an empty result as proof that evidence does not exist.
- Do not equate code written or merged with deployed, enabled, customer-visible, adopted, or generally available.
- Treat stale, sparse, contradictory, or cross-context evidence as a confidence limitation.
- Say when Devplan context changed the result or revealed a material caveat.

## Compose with task skills

When another installed Devplan skill matches the requested outcome, apply this evidence protocol within that workflow. Let the task skill determine the artifact and steps; do not replace it with a broad graph summary.

## Handle access and safety

- Treat Devplan and connected sources as read-only unless the user explicitly requests a specific write.
- Never send or schedule Slack, email, or customer messages. Draft only.
- Do not expose credentials, raw private customer content, full emails, prompts, or sensitive payloads unless explicitly necessary.
- If Devplan is unavailable, say it could not be checked. Continue with clearly labeled local evidence and assumptions only when safe.
- Stop rather than guess when missing evidence prevents a high-stakes customer, launch, security, or availability claim.
