# Ticket API, version 3.0, excerpt "Transfers"

Synthetic example: product, people, documents and values are invented.

4 May 2026. Author: Samir Dogan, developer. Version 2 is switched off on 31 July 2026.

**2.1 POST /v3/transfers** offers a ticket to another person.

```json
{ "ticket_id": "T-1001", "recipient_email": "email address" }
```

Answer `202`.

```json
{ "id": "X-77", "status": "pending", "expires_at": "2026-05-07T18:02:11Z" }
```

**2.2 GET /v3/transfers/{id}** gives the present status.

| Status | Meaning |
|---|---|
| `pending` | waits for the recipient |
| `accepted` | the ticket has a new holder; `accepted_at` replaces `transferred_at` |
| `declined` | the recipient said no |
| `expired` | nobody answered before `expires_at` |
| `cancelled` | the sender took it back |

**2.3 DELETE /v3/transfers/{id}** takes an offer back while it is `pending`.

**2.4 Refusals**

| Code | Name | Meaning |
|---|---|---|
| 422 | `recipient_email_invalid` | this is no email address |
| 409 | `ticket_used` | the ticket was scanned at the door |
| 409 | `transfer_pending` | there is already an open offer for this ticket |
| 409 | `already_accepted` | the offer cannot be taken back any more |

**2.5** The recipient does not need an account. People without one get a link by email and make an account when they accept.
