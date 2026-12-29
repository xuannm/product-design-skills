# Abnormal Case Finder: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: SaaS / B2B values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product state | Trial expired; subscription past due; workspace suspended; feature flag off; plan downgraded with data over the new limit; sandbox versus production |
| V5 User / profile | Member, guest, admin, billing owner; user in several workspaces; deactivated user who owns records; last admin leaves; role changed mid-session; SSO-only user without access to the identity provider |
| V6 Data | 0, 1, and 1,000,000 rows; a 30-column table; very long names; deeply nested hierarchy; duplicate records; import with wrong encoding, wrong delimiter or 10% bad rows; a custom field deleted while in use |
| V7 Time | Users in different time zones; scheduled job at a daylight-saving change; long-running export; token or session expiry mid-task; end of billing period |
| V8 Concurrency | Two users edit one record; one deletes what another is editing; bulk action while data changes; the same user in two tabs; an automation and a person act at once |
| V9 System | Integration disconnected or its token revoked; webhook failing; rate limit hit; partial outage of one module; a migration in progress |
| V13 Safety & security | Permission revoked while the page is open; a shared link opened by an outsider; API key leaked; mass export by a departing user; SSO misconfiguration locking everyone out |
| V14 Scale and commerce | Seat limit reached on invite; usage quota exceeded; payment failed; plan change in the middle of a period; a bulk action that would exceed a limit |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
