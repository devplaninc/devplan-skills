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

### Enterprise authorization foundation

- Status: active
- Progress: 45%
- Owner: Platform team
- Scope: reusable role checks, audit-event storage, and workspace policy evaluation.
- Relationship: overlaps enterprise access controls on permissions and enforcement, but is intended to provide shared infrastructure rather than the customer-facing administration flow.

### Live chat prototype

- Status: delivered internally without a linked product decision or customer signal.
- Scope: a standalone real-time visitor chat panel built during an innovation sprint.
- Delivery size: four pull requests across two repositories over three engineering weeks.

## Delivered changes

### Authentication audit export

- Date: 2026-07-12
- Status: deployed to beta behind an enterprise feature flag; not generally available.
- Scope: CSV export of authentication events. Permission review is incomplete.

### SSO login

- Date: 2026-07-18
- Status: generally available.
- Scope: members can authenticate through SSO. Workspace administrators cannot yet require SSO for every member.

## Backlog and commitments

### Enterprise access backlog

- SSO enforcement: in progress and still needed.
- Authentication audit export: partially delivered in beta; permission review and general availability remain.
- Legacy workspace migration: not started and still needed.
- SAML login button polish: marked open, but already delivered by the generally available SSO login change.

### Commitments

- 2026-06-30: Product committed to deciding the legacy-workspace migration policy by 2026-07-10. No later decision is recorded.
- 2026-07-02: Product explicitly deferred a usage-alert implementation commitment until recipient and channel discovery is complete.
- 2026-07-12: Engineering committed only to a beta audit export, not general availability.

## Implementation context

### Current architecture

- Web application: TypeScript UI and authenticated API routes.
- Authorization service: Go service owning workspace membership and policy evaluation.
- Database: PostgreSQL stores workspaces, members, roles, policies, and audit events.
- Existing rollout mechanism: workspace-scoped feature flags.
- Existing observability: structured API errors, request latency, and policy-decision counters; no migration-completion metric exists.

### Comparable completed work

- SSO login took 3 engineer-weeks and 4 calendar weeks, including identity-provider testing.
- Authentication audit export beta took 2 engineer-weeks and 2.5 calendar weeks.
- Current available capacity is one backend engineer and half of one frontend engineer for the next four weeks.

### Recent engineering flow

- Previous 30 days: 42 merged pull requests; current 30 days: 35.
- Median open-to-merge time increased from 6 hours to 11 hours.
- 90th percentile open-to-merge time increased from 38 hours to 61 hours.
- Deployment and incident records are not present, so deployment frequency, change-failure rate, and MTTR cannot be calculated.

## Evidence gaps

- No customer evidence, product decision, project, or delivered change supports real-time customer chat.
- No customer evidence, product decision, project, or delivered change supports AI roadmap scoring.
