# Security

Devplan Skills are instructions that can cause an agent to read product and customer context through the Devplan MCP. Treat installing a skill pack like installing software with access to the tools configured in that agent.

## Pack boundaries

- The distributed skills default Devplan and connected sources to read-only.
- Skills must not send or schedule messages, mutate external systems, or expose credentials and raw private content unless the user explicitly authorizes the exact action.
- The pack contains no executable scripts. Adding one requires explicit security review and an update to the automated security policy.
- Every OpenAI metadata file may depend only on the hosted `devplan-remote` MCP endpoint documented in this repository.

## Reporting a vulnerability

Do not open a public issue for a suspected credential leak, tenant-isolation failure, prompt-injection path, or customer-data exposure. Contact the Devplan team privately through the security contact associated with your Devplan workspace and include the affected client, skill, MCP authentication method, and a redacted reproduction.

## Release checks

Every release candidate must pass structural validation, the static security scan, complete-pack installation, trigger-selection tests, fixture-backed behavior tests, and a hosted read-only MCP canary. Tenant isolation requires two separately authenticated test workspaces; one successful connection is not sufficient evidence.
