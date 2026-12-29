# Ticket API, version 2.4, excerpt "Transfers"

Synthetic example: product, people, documents and values are invented.

17 November 2025. In use since app version 5.8.

**2.1 POST /v2/transfers** sends a ticket to another person.

```json
{ "ticket_id": "T-1001", "recipient": "email address or phone number" }
```

Answer `201`. The ticket has changed its holder when the answer arrives.

```json
{ "id": "X-77", "status": "done", "transferred_at": "2025-11-20T18:02:11Z" }
```

**2.2 Refusals**

| Code | Name | Meaning |
|---|---|---|
| 404 | `recipient_unknown` | nobody has an account with this address or number |
| 409 | `ticket_used` | the ticket was scanned at the door |

**2.3** A transfer cannot be taken back. The new holder can send the ticket on.
