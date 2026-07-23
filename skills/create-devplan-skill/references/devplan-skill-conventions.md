# Devplan skill conventions

Re-check the target repository before relying on this reference; its current files and contributor guidance win.

## Architecture

- Let live Devplan MCP tool descriptions define available entities, relationships, retrieval methods, workspace identity, and current query behavior.
- Let `devplan-product-context` define the durable behavior for interpreting and applying Devplan context; let the task skill determine the requested job and artifact.
- Include a small fallback for clients that do not compose skills reliably.
- Default to a thin task skill: strong frontmatter, a minimally generalized original prompt, foundation invocation, and only task-specific rules the foundation does not supply.
- Do not copy graph or retrieval guidance out of the live MCP, or duplicate evidence and delivery guidance from the foundation.

## Customer experience

- Make the workflow usable with any customer's own product, workspace, sources, and terminology.
- Think in the product graph but speak in ordinary product and customer language.
- Do not narrate tool names, traversal, hydration, schema labels, or opaque IDs unless asked.
- Cite readable source titles, names, dates, statuses, and links.
- Ask only questions whose answers materially change the result.
- Return the result in chat unless the user requests another destination.

## Structure and metadata

- Keep one recognizable job per skill.
- Put the complete routing description, including important exclusions, in frontmatter.
- Include `agents/openai.yaml` with matching display name, short description, a default prompt naming `$skill-name`, the Devplan MCP dependency, and implicit invocation enabled when appropriate.
- Put substantial optional detail in one-level references; do not add process history or auxiliary README files inside a skill folder.

## Release quality

- Validate structure and every relative reference.
- Confirm CLI discovery and copied installation in each supported client.
- Remove private customer data, internal expected answers, hard-coded workspace details, local absolute paths, and company-specific assumptions before release.
