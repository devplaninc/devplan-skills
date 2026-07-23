---
name: engineering-performance-brief
description: Evaluate engineering productivity and delivery health using available repository, deployment, incident, and project evidence. Use when asked for engineering performance, throughput, cycle time, review bottlenecks, contributor or repository trends, or DORA metrics. Report DORA only when the required deployment and reliability data exists; otherwise label narrower GitHub measures clearly.
---

# Engineering Performance Brief

Evaluate engineering delivery performance for the requested scope and period. Report DORA metrics only where deployment and incident evidence supports them; otherwise use clearly labeled repository measures such as pull-request throughput, review time, merge rate, and change size. Highlight trends, bottlenecks, concentration, and important data gaps.

Apply the `devplan-product-context` foundation skill when available. Let it handle retrieval, graph interpretation, evidence quality, and delivery-state checks. If it is unavailable, say so. Do not imply Devplan was checked.

Return the result in chat unless the user explicitly requests a file or another destination.

Use Devplan and connected sources as read-only unless the user asks for a specific change. Do not evaluate individual performance beyond what the evidence safely supports. Do not contact contributors without a specific request.
