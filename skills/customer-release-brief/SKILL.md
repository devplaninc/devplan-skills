---
name: customer-release-brief
description: Identify customer-relevant work that recently became available, connect it to prior customer demand, recommend which customers or segments should hear about it, and draft review-ready communication. Use when asked what shipped, who should be told, which releases address customer feedback, or what customer updates to prepare. Exclude generic engineering changelogs, internal-only release notes, and simple copywriting for a predetermined recipient when no delivery or audience analysis is needed.
---

# Customer Release Brief

Find customer-relevant work finished in the requested release window and determine who should hear about it. Verify what is currently available, match each meaningful change to prior customer evidence, recommend customers or segments, and draft concise communication for human review without overstating availability.

Apply the `devplan-product-context` foundation skill when available. Let it handle retrieval, graph interpretation, evidence quality, and delivery-state checks. If it is unavailable, say so and do not present the result as a complete Devplan analysis.

Use the release window only for completed work; relevant customer evidence may be older. Before saying no named customer exists, search underlying and historical evidence using the capability, provider, adjacent outcome, and earlier terminology.

When the user asks what is actually available, verify the current customer-facing surface or explicit deployment and enablement evidence when possible. Otherwise state only the strongest status supported by evidence; do not promote a completion label, merged code, or catalogue entry to customer availability. Preserve material setup, permissions, rollout, and partial-delivery limitations. Distinguish direct customer matches from likely segments that require human verification.

Unless the user requests a result count, cover all materially customer-relevant releases. For each, give the available outcome, matched customer evidence, recommended audience, important caveats, and a concise review-ready draft. Briefly explain meaningful exclusions.

Treat Devplan and connected sources as read-only unless the user explicitly requests a specific write. Draft only; never send or schedule messages.
