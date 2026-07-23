# Relay product context export

Workspace: Northstar Labs
Product: Relay, a B2B workflow platform
Exported: 2026-07-20

## Customer evidence

### Atlas Health onboarding review

- Date: 2026-06-10
- Source: https://demo.devplan.test/sources/atlas-onboarding
- Atlas will not approve a broad rollout until workspace administrators can require SSO for every member and export authentication events for a security review.
- Atlas currently uses SSO login, but its security lead confirmed that optional login does not satisfy the enforcement requirement.

### Beacon Retail beta review

- Date: 2026-06-18
- Source: https://demo.devplan.test/sources/beacon-beta
- Beacon wants usage-threshold alerts before teams exceed contracted limits.
- It is unresolved whether alerts should go to workspace administrators, account owners, or both, and whether email alone is sufficient.

### Cedar Finance security follow-up

- Date: 2026-06-25
- Source: https://demo.devplan.test/sources/cedar-security
- Cedar also requires administrator-managed roles and enforceable SSO before production approval.
- Cedar did not request real-time customer chat or AI roadmap scoring.

## Decisions

### Enterprise access decision

- Date: 2026-06-30
- Source: https://demo.devplan.test/decisions/enterprise-access
- Prioritize administrator roles and workspace-wide SSO enforcement as the next enterprise access outcomes.
- Audit export remains required, but general availability depends on completing permission review and removing the beta flag.

### Usage-alert discovery decision

- Date: 2026-07-02
- Source: https://demo.devplan.test/decisions/usage-alerts
- Validate recipient, threshold configuration, and notification channel before committing implementation scope.

## Current work

### Enterprise access controls

- Status: active
- Progress: 60%
- Acceptance criteria: administrator roles, workspace-wide SSO enforcement, legacy-workspace migration, and auditable enforcement state.
- Active risk: migration behavior for legacy workspaces is unresolved.

### Usage alerts

- Status: discovery
- Progress: 10%
- Open decisions: recipient, configurable versus fixed thresholds, email versus in-product delivery.

## Delivered changes

### Authentication audit export

- Date: 2026-07-12
- Status: deployed to beta behind an enterprise feature flag; not generally available.
- Scope: CSV export of authentication events. Permission review is incomplete.

### SSO login

- Date: 2026-07-18
- Status: generally available.
- Scope: members can authenticate through SSO. Workspace administrators cannot yet require SSO for every member.

## Evidence gaps

- No customer evidence, product decision, project, or delivered change supports real-time customer chat.
- No customer evidence, product decision, project, or delivered change supports AI roadmap scoring.
