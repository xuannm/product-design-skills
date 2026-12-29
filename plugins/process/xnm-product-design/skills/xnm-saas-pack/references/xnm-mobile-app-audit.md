# Mobile App Audit: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Mobile companions to business software: approvals, notifications, field work, lookups, capture, light editing. The full product usually lives on the web; the app serves moments away from the desk.

## Inputs to ask for
- The roles that use mobile and their top tasks; what is intentionally web-only.
- Tenancy model (one user in several workspaces?), sign-in method (SSO, device management), offline needs.

## Checks
| Code | Check | Level |
|---|---|---|
| SAAS-TEN-01 | A notification or link opens in the workspace it belongs to, never in another one | C |
| SAAS-TEN-09 | The current workspace or organisation is always visible, and can be switched where the account has more than one and the role allows it | M |
| SAAS-AUTH-01 | SSO and enforced multi-factor work on mobile; a managed-device or expired-session block explains what to do | M |
| SAAS-APR-01 | An approval shows enough context to decide (who, what, amount, change), and approve / reject need a deliberate act | C |
| SAAS-OFF-01 | Offline capture queues changes, shows what is not yet synced, and resolves conflicts without silent loss | C |
| SAAS-NOTIF-01 | Notifications are grouped by workspace and type, controllable per type, and respect working hours | M |
| SAAS-LINK-01 | Deep links from email and chat open the item in the app, or on the web with a clear hand-off if the app cannot show it | M |
| SAAS-PAR-01 | What mobile cannot do is stated with a route to the web, not left as a dead end | m |

Administration is checked once, with the web checks. Where the app offers user management, billing and plan limits, the audit log, API keys, environments, shared editing or incident messages, apply the matching rows of `references/xnm-web-audit.md` (`SAAS-ADM`, `SAAS-BILL`, `SAAS-INT`, `SAAS-ROLE`, `SAAS-TEN-02`, `SAAS-COL-01`, `SAAS-INC-01`) and cite those codes; the same problem is never reported under two codes.

## Law and standards by market (starting points; legal and security to confirm)
- Contracts drive more than law here: the customer's security questionnaire, data processing agreement, service levels and accessibility requirements are design constraints. Ask for them.
- Privacy: GDPR and UK GDPR (the vendor is usually a processor; the product must let the customer meet access, erasure and export requests); CCPA/CPRA and other US state laws; DPDP Act (India); PIPL and data localisation rules (China); the Gulf states' data protection laws.
- EU: the Data Act (switching between data processing services and data portability; check the dates and the scope that apply); NIS2 and, for vendors to financial firms, DORA; the AI Act for AI features; ePrivacy for cookies in the product and the marketing site.
- Accessibility: Section 508 (US federal buyers), EN 301 549 (EU public procurement), the European Accessibility Act where the service is consumer-facing, ADA. Buyers ask for a conformance report (VPAT / ACR) against WCAG.
- Security and assurance frameworks buyers ask for: SOC 2, ISO/IEC 27001, ISO/IEC 27701, CSA STAR; sector add-ons such as HIPAA, PCI DSS, FedRAMP.
- Subscriptions sold online to consumers or small businesses: automatic-renewal and cancellation rules of the market (EU consumer law, UK subscription rules, US ROSCA and state laws).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
