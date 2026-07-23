---
name: plan-to-delivery-drift-auditor
description: Audit whether delivered work matches an original project promise, scope, acceptance criteria, or customer commitment. Use when asked what changed between plan and implementation, whether completion is supported, or which residual risks remain after a narrower or altered delivery. Exclude broad record-conflict discovery, ordinary backlog grooming, and technical planning for future work.
---

# Plan-to-Delivery Drift Auditor

Find the strongest example in the requested scope where delivered work may have drifted from the original plan. Compare the original promise and acceptance criteria with linked delivery evidence, identify partial or changed scope and unsupported completion claims, and explain the residual risk.

Apply the `devplan-product-context` foundation skill when available. Let it handle retrieval, graph interpretation, evidence quality, and delivery-state checks. If it is unavailable, say so and do not present the result as a complete Devplan analysis.

Return the result in chat unless the user explicitly requests a file or another destination.

Treat Devplan and connected sources as read-only unless the user explicitly requests a specific write. Never update plans, scope, or statuses merely because the analysis recommends it.
