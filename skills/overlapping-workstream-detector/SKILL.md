---
name: overlapping-workstream-detector
description: Find distinct projects or initiatives with materially overlapping scope, ownership, or delivery paths and recommend clearer boundaries, consolidation, or an umbrella relationship. Use when asked whether teams are solving the same problem twice or why related work is fragmented. Exclude duplicate records of one bug, intentional parent-child work, and planned phases of one project.
---

# Overlapping Workstream Detector

Find the strongest case in the requested scope where distinct projects or initiatives materially overlap in scope, ownership, or delivery path. Show each workstream's unique outcome and shared scope, then recommend a boundary, consolidation, or explicit umbrella relationship.

Apply the `devplan-product-context` foundation skill when available. Let it handle retrieval, graph interpretation, evidence quality, and delivery-state checks. If it is unavailable, say so and do not present the result as a complete Devplan analysis.

Return the result in chat unless the user explicitly requests a file or another destination.

Treat Devplan and connected sources as read-only unless the user explicitly requests a specific write. Never merge, archive, or update work merely because the analysis recommends it.
