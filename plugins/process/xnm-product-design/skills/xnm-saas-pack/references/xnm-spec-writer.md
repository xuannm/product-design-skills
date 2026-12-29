# Spec Writer: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add
- Roles and permissions matrix: for each screen and action, who can see, do, and configure it; what each other role sees instead.
- Tenancy and scope: workspace, organisation, environment; what crosses the boundary and what never does.
- Plan and limits: which plan unlocks the feature, limits, behaviour at and over the limit.
- Data at scale: expected volumes, pagination or virtualisation, sort and filter behaviour on the server, performance targets.
- Bulk and background operations: selection scope, progress, partial failure, retry, result location.
- Destructive actions: confirmation, soft delete and retention period, restore, audit entry.
- Audit and notifications: what is logged, who is notified, through which channel.
- API parity: whether the feature is available by API and with which scopes.
- Admin controls: settings that turn the feature on or off for an organisation.

## Rules
- A requirement with no stated role is incomplete.
- Empty, loading, error, no-permission and plan-locked states are required for every screen.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
