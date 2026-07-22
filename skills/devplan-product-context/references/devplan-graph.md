# Devplan MCP and product graph

This reference describes the verified graph and MCP behavior as of July 22, 2026. Runtime tool descriptions and live schema take precedence if the product evolves.

## Keep implementation details internal

Use this ontology to retrieve the right context, not as default user-facing vocabulary.

| Internal concept | Prefer saying |
| --- | --- |
| `Signal` | Customer-feedback pattern, market observation, or recurring need |
| `Insight` | Finding, feedback theme, feature request, or cross-source risk |
| `Change` | Delivered work or product change |
| `Feature` | Product capability |
| Project `Risk` | Project or delivery risk |
| `CONTRIBUTES_TO`, `LINKED_TO`, or another edge | Explain the actual relationship in plain language |

Do not expose tool names, Cypher, schema labels, hydration steps, relationship properties, or opaque IDs unless the user asks about the graph or MCP. Cite the readable underlying sources instead.

## Graph objects

| Object | Meaning | Important details |
| --- | --- | --- |
| `MeetingNote` | Provider-backed call or meeting record | Contributes to Signals; hydrate through its external provider when full content is needed. |
| `DiscussionTopic` | Discussion summary extracted from collaboration messages | Contributes to Signals; carries provider and time window. |
| `Document` | Provider-backed document | Contributes to Signals; use provider and external ID to fetch content. |
| `Ticket` | Jira or Linear issue | Can contribute to Signals and appear in hydrated delivery evidence. Status remains provider-native. |
| `PullRequest` | GitHub or Bitbucket pull request | Used by Changes; includes repository, status, branches, and merge timing. |
| `GitCommit` | Repository commit | Used by Changes. |
| `Signal` | Synthesized observation grounded in source evidence | Relates to Features and can contribute to Insights or link to Projects. Time-bounded and historical. |
| `Insight` | Durable synthesized concept | Kinds are `feedback_theme`, `risk`, and `feature_request`; evidence can support, oppose, or relate. |
| `Feature` | Product capability in the catalog | Related to Signals and created, updated, or deprecated by Changes. |
| `Change` | Grouped unit of delivered work | Uses PRs and commits; contributes to Insights and links to Projects. Hydrated records may also cite tickets. |
| `Project` | Planned work plus current delivery analysis | Has status, ownership, progress, due-date metadata, linked evidence, acceptance criteria in its hydrated summary, and Project Risks. |
| `Risk` | Durable project delivery risk | Attached by `Project-[:HAS_RISK]->Risk`; graph metadata includes score and lifecycle, while full title, explanation, evidence, and feedback live in the hydrated project summary. |
| `Person` | Person inferred from delivery or collaboration sources | Connects to authored/reviewed work, meetings, Signals, Projects, and Companies. |
| `Company` | Company associated with People | Useful for customer or stakeholder scoping when populated. |

Repository descriptions, code research, user stories, and other searchable Devplan records may be available through MCP collections without appearing as first-class graph nodes.

## Important paths

```text
MeetingNote | DiscussionTopic | Document | Ticket
    -> CONTRIBUTES_TO -> Signal

PullRequest | GitCommit
    <- USED <- Change

Signal -> RELATES_TO -> Feature
Change -> CREATED | UPDATED | DEPRECATED -> Feature

Signal | Change -> CONTRIBUTES_TO {stance} -> Insight
Signal | Change -> LINKED_TO {confidence, relation, createdAt} -> Project

Project -> HAS_RISK -> Risk
Person -> OWNS -> Project
```

People also author and review Changes and Pull Requests, attend Meeting Notes, participate in Discussion Topics, contribute to Signals, and work at Companies.

## Two kinds of risk

### Project Risk

- Represents a delivery concern for one Project.
- Has stable identity across project-analysis runs.
- Uses a 0–100 score.
- Lifecycle: active, mitigated, or dismissed.
- Mitigated risks remain available as history rather than being deleted.
- Query Risk nodes for ranking and lifecycle analysis; hydrate the owning Project for the title, explanation, evidence, user feedback, and acceptance criteria.

### Risk Insight

- Represents a durable concern synthesized across product evidence.
- Has low, medium, or high severity and active or mitigated status.
- Includes audience role IDs and a concern type such as drift, delay, instability, risk, misalignment, or inefficiency.
- Hydrate the Insight for its narrative and evidence links.

## Choose the retrieval method

1. Use semantic entity search to locate Signals, Insights, Changes, Discussion Topics, call notes, catalog Features, Projects, repository descriptions, or research by meaning.
2. Use read-only graph queries for exact traversal, relationship tests, counts, ranking, and time-based analysis. Use only schema labels and relationships exposed by the current tool; add bounded limits.
3. Hydrate opaque internal IDs before making detailed claims. Graph nodes intentionally carry compact metadata rather than complete narratives.
4. Fetch external provider records when the claim depends on the underlying Slack message, meeting note, ticket, document, or pull request.
5. Use Projects and product-catalog listings when the user wants an inventory rather than semantic matches.
6. If the client exposes a knowledge agent, use broad synthesis only when several focused paths must be reconciled or the relevant entities are not known.

For gap, absence, and status questions, run two distinct checks before concluding:

1. **Capture path:** decisions, owners, Projects, Tickets, and feature-request Insights show whether the need entered a plan or delivery path.
2. **Delivery path:** Changes and current Features show whether related behavior was built; inspect code, deployment, flags, or customer availability when the claim requires those stronger states.

A missing Project, project link, or ticket does not mean that nothing shipped. Changes can create or update Features without a dedicated Project record. Conversely, a Change or implemented Feature does not by itself prove deployment, enablement, adoption, or availability to every customer.

## Query and interpretation rules

- Search returns semantic similarity, not frequency or completeness. Use graph aggregation for “most,” “how many,” and coverage questions.
- Internal IDs are opaque. Never infer meaning from their text.
- Prefer returning higher-level Signal or Change IDs when hydration already returns their connected Features.
- Order by the relevant event or period date when recency matters.
- Inspect relationship stance, relation, and confidence when available; a link is not automatically supportive evidence.
- A missing edge may mean unlinked, not ingested, stale, or below a linking-confidence threshold.
- Project and Risk graph properties can be incomplete or retain legacy fields. Hydrated records are authoritative for full current details.
