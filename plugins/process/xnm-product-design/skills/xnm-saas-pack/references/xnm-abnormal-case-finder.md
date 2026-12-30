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

## Hard cases
Walk these through when the product has the function. Write what administrator, user, guest and the vendor's support each see at that minute.

| Case | Why it is hard | What the design must answer |
|---|---|---|
| The last administrator has left the firm | Nobody can invite, pay or export | How the firm proves that it owns the workspace, who decides, how long it takes |
| Single sign-on is down or set up wrongly | Everybody is locked out, the one who can repair it too | A way in for emergencies, set up beforehand, watched and logged |
| Two firms merge, one is split | Same addresses, double records, different rights | What is joined, what stays apart, who wins on a conflict, a trial run |
| A bulk action stops half way | 1,800 of 4,300 are changed, e-mails have gone out | Which ones, go on or go back, what cannot be taken back |
| Downgrade with more data or seats than allowed | Somebody must decide what becomes read-only | Who chooses, until when, what the people concerned see |
| A person leaves and owned everything | Automations, keys and shared links run in that name | What stops, what is handed over, before the account is closed |
| An agent acted for a person | The person had rights to more than was meant | What was read and changed, on whose behalf, how to undo it |
| Rights are withdrawn while the page is open | Unsaved work, a page that still shows data | What happens to the draft, what disappears at once |
| Support works in the customer's workspace | Help is wanted, trust is at stake | Who asked, for how long, what is visible, where it is recorded |
| Leaving the product | The export lacks history, comments, links between records | What comes along, in which form, how long there is still access, proof of deletion |
| An import was wrong and is noticed after a week | People have worked on with the data since | What undo would destroy, a list of records changed since |
| Payment failed in accounting, not at the user | Users see "suspended" and can do nothing | A neutral text for users, the action only for the billing role, time before data is closed |

## Pairs that are often forgotten
Invite and withdraw the invitation · give a role and take it away · connect and disconnect · import and undo · share a link and end it · archive and restore · create a key and replace it · switch a function on for all and off again · move in and move out.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
