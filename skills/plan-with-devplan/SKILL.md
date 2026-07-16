---
name: plan-with-devplan
description: Create an evidence-backed product, project, launch, experiment, or implementation plan using current Devplan product context. Use when asked to plan, scope, sequence, define, or prepare work whose problem, users, demand, prior decisions, active delivery, acceptance criteria, dependencies, or risks may span multiple systems. Invoke before local implementation planning when repository context alone may not explain why the work matters.
---

# Plan with Devplan

Build the plan from current product evidence rather than treating the user's initial request as a complete specification. Adapt the plan's shape and depth to the requested outcome.

If `devplan-product-context` is installed, apply its evidence protocol. Otherwise, still discover available Devplan capabilities, scope retrieval carefully, check freshness, cite evidence, and separate facts from inference and assumptions.

## Workflow

1. Restate the intended outcome, plan type, audience, and planning horizon. Identify any ambiguity that would produce materially different plans.
2. Run the discovery-readiness gate in [references/discovery-gate.md](references/discovery-gate.md). Answer its questions from Devplan and local evidence before asking the user.
3. Retrieve the smallest evidence set needed to plan:
   - source evidence and customer demand;
   - prior decisions, product intent, and constraints;
   - related projects, features, tickets, and owners;
   - active work and recent delivery or code changes;
   - acceptance criteria and success signals;
   - dependencies, contradictions, open questions, and residual risks.
4. Reconcile conflicts and source freshness. Use local code as implementation truth; use Devplan to recover cross-system intent, demand, decisions, and delivery context. Do not silently choose one contradictory source.
5. Choose the useful planning form rather than forcing one template:
   - product or project: outcomes, scope, workstreams, sequencing, ownership, and decisions;
   - implementation: architecture-relevant context, changes, dependencies, verification, and rollout;
   - launch: audience, readiness, enablement, rollout, measurement, and rollback;
   - experiment: hypothesis, exposure, measurement, guardrails, and decision rule.
6. Trace important plan elements to evidence. Label inference and assumptions; do not invent customer demand, commitments, requirements, owners, dates, or certainty.
7. Check that the plan covers execution, verification, and what could remain unresolved after delivery.

## Ask fewer, better questions

- Ask only for a missing answer that could materially change the plan.
- Ask one focused question at a time. If several are unavoidable, state the bounded set and keep it to five or fewer.
- Offer short choices when they make the tradeoff easier to answer.
- Produce a provisional plan with explicit gaps when useful; pause when proceeding would commit to the wrong problem or direction.

## Output

Use only the sections the task needs:

- Objective and intended outcome
- Evidence and context that shaped the plan
- Decisions, constraints, and assumptions
- Scope and non-goals
- Workstreams, sequence, and ownership
- Acceptance or success criteria
- Verification, rollout, or measurement
- Dependencies and risks
- Open decisions and missing evidence
- Residual risk after completion

Keep evidence close to the plan element it supports. Prefer source titles, dates, and stable links or identifiers over a detached source dump.

Use prioritization methods such as RICE only when the user is comparing whether or when to pursue the work; do not make prioritization scoring a default planning requirement.

## Safety

Treat Devplan and its connected sources as read-only unless the user explicitly requests a write. Never send messages. If Devplan is unavailable, say so and do not imply that it was checked.
