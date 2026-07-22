---
name: uncaptured-demand-finder
description: Find and rank strongly evidenced customer demand that is either uncaptured or not meaningfully delivered. Use when asked what customers repeatedly want, which demand is unowned or unplanned, or where strong demand remains unmet despite related planned or active work. Exclude ordinary backlog grooming, isolated requests, and audits that begin with one known project.
---

# Uncaptured Demand Finder

Find and rank customer needs that are either uncaptured or still materially undelivered. A project, feature, owner, or plan is evidence of capture—not delivery. Do not exclude strong, persistent demand solely because related work exists.

Apply the `devplan-product-context` foundation skill when available. Let it handle how to use Devplan effectively; keep the result focused on the customer's question. If it is unavailable, say so and use the available product context without presenting it as a complete Devplan analysis.

## Recipe

1. Use the requested time window, customer or segment, product area, and result count. Choose and briefly state reasonable defaults when needed.
2. Group evidence that describes the same customer need, then name each demand as a recognizable product capability or adoption blocker. Broad demand areas are valid when they share a coherent customer outcome and response path. Do not use labels that merely restate Devplan's overall product value proposition or would require most of the product to satisfy.
3. Check whether each need has a relevant decision, owner, project, feature, ticket, active work, or completed delivery. Before demoting or excluding a strong candidate, check alternate wording and related evidence and delivery records.
   When a broad demand contains sub-outcomes with different capture or delivery states, preserve the broad demand but report those states separately. Do not call an outcome captured or planned unless it has a credible decision, owner, project, feature, ticket, or active delivery path.
4. Include both in the ranking:
   - **uncaptured demand** — no credible path exists; and
   - **captured but undelivered demand** — a path exists, but strong demand persists and the customer outcome is not meaningfully available.
5. Mark partial delivery when work addresses only part of the need. Exclude needs that are substantially delivered, explicitly declined, or intentionally out of scope.
6. Rank by customer consequence, evidence strength, persistence, and how incomplete the response is. Do not let broad but diffuse repetition crowd out a concrete adoption or procurement blocker; rank priority separately from confidence. Use judgment, not a fabricated score.
7. Before finalizing, compare the selected results with the strongest corroborated candidate that has no capture or delivery path. If that candidate does not rank, briefly explain why.

For close calls about independent evidence or meaningful delivery, consult [references/demand-thresholds.md](references/demand-thresholds.md).

## Present the result

For each ranked demand, provide:

- the demand and affected users;
- concise corroborating evidence with readable source links when available;
- status: uncaptured, captured but undelivered, partially delivered, or provisional;
- why it remains unmet and the smallest useful next step;
- material uncertainty.

If fewer candidates clear the evidence threshold, return fewer results or label the remaining positions provisional. Never manufacture a complete ranking.

Briefly name strong candidates excluded because meaningful delivery or a current decision already addresses them.

Speak in ordinary customer and product language. Do not expose graph mechanics or opaque IDs. Return the analysis in chat unless the user requests an artifact.

## Safety

Treat Devplan and connected sources as read-only unless the user explicitly requests a specific write. Do not create projects, tickets, assignments, or messages merely because the analysis recommends them. Never send messages.
