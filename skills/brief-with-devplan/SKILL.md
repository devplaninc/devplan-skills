---
name: brief-with-devplan
description: Create a focused current brief for a project review, planning session, launch discussion, meeting, or stakeholder update using relevant history, status, people, risks, changes, evidence, and open decisions. Use when asked what is done, in progress, blocked, recently changed, at risk, or awaiting attention. Exclude one-customer product-context briefs and deep audits of one known conflict or plan.
---

# Brief with Devplan

Create a current brief for the specified scope. Show what is done, in progress, blocked, recently changed, or awaiting a decision, with the evidence behind each important claim. End with the actions that need attention now.

Apply the `devplan-product-context` foundation skill when available. Let it handle retrieval, graph interpretation, evidence quality, and delivery-state checks. If it is unavailable, say so and do not present the result as a complete Devplan analysis.

Return the result in chat unless the user explicitly requests a file or another destination.

Treat Devplan and connected sources as read-only unless the user explicitly requests a specific write. Never update work or send the brief merely because the analysis recommends it.
