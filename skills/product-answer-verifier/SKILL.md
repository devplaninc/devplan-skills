---
name: product-answer-verifier
description: Verify a customer-facing product claim against current behavior, shipped changes, relevant projects, risks, and recent feedback, then rewrite it into the strongest safe wording. Use before answering a product-capability question or sharing a claim with a customer when delivery, availability, scope, or limitations may be uncertain. Exclude broad customer briefs, backlog grooming, and general release summaries.
---

# Product Answer Verifier

Verify the specified customer-facing claim against current product behavior, shipped changes, relevant projects and risks, and recent feedback. State whether the claim is safe, partially safe, or unsupported, explain the decisive evidence and limitations, and rewrite it into the strongest version that is safe to tell a customer today.

Apply the `devplan-product-context` foundation skill when available. Let it handle retrieval, graph interpretation, evidence quality, and delivery-state checks. If it is unavailable, say so and do not present the result as a complete Devplan analysis.

Return the result in chat unless the user explicitly requests a file or another destination.

Treat Devplan and connected sources as read-only unless the user explicitly requests a specific write. Never publish, send, or update product claims merely because the analysis recommends it.
