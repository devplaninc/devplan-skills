---
name: estimate-with-devplan
description: Estimate remaining engineering effort or elapsed delivery time using current scope, comparable completed work, velocity, capacity, dependencies, and codebase complexity. Use when asked how long unfinished product or implementation work will take or whether an existing estimate is plausible. Exclude prioritization, technical planning without an estimate, and estimates unsupported by a defined remaining scope.
---

# Estimate with Devplan

Estimate the remaining effort for the specified work using comparable completed work, current velocity and capacity, dependencies, and codebase complexity. Give a range, confidence level, key assumptions, and the factors most likely to change the estimate. Distinguish engineering effort from elapsed calendar time and identify when available evidence cannot support capacity-adjusted precision.

Apply the `devplan-product-context` foundation skill when available. Let it handle retrieval, graph interpretation, evidence quality, and delivery-state checks. If it is unavailable, say so and do not present the result as a complete Devplan analysis.

Return the result in chat unless the user explicitly requests a file or another destination.

Treat Devplan and connected sources as read-only unless the user explicitly requests a specific write. Never commit a date or update an estimate merely because the analysis recommends it.
