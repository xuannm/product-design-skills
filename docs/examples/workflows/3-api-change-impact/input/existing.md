# What exists: sending a ticket

Synthetic example: product, people, documents and values are invented.

App version 5.8, live since January 2026. Specification "Send a ticket" version 1.2 of 15 December 2025, approved by Lena Ortiz on 16 December 2025 (comment on the first page of the specification). Written for API 2.4. Screens approved by Paul Reyes, design lead, on 12 December 2025 (comment in the design file).

## Requirements
| ID | Requirement | Screen or target |
|---|---|---|
| REQ-TRF-001 | The system shall offer "Send to someone" on every ticket that was not used. | TRF-020 |
| REQ-TRF-002 | The system shall accept an email address or a phone number as recipient. | TRF-030 |
| REQ-TRF-003 | If nobody has an account with this address or number, then the system shall not send the ticket and shall show STR-TRF-032. | TRF-030 |
| REQ-TRF-004 | Before sending, the system shall show ticket, recipient and STR-TRF-041. | TRF-040 |
| REQ-TRF-005 | When the ticket has been transferred, the system shall show TRF-050 with the name of the new holder. | TRF-050 |
| REQ-TRF-006 | When the ticket has been transferred, the system shall remove it from "My tickets" of the sender. | TRF-010 |
| REQ-TRF-007 | When the ticket has been transferred, the system shall show it under "My tickets" of the recipient, marked as new. | TRF-060 |
| REQ-TRF-008 | When the ticket has been transferred, the system shall tell the recipient by email. | email EML-03 |
| REQ-TRF-009 | If the ticket was used, then the system shall not send it and shall show STR-TRF-021. | TRF-020 |
| REQ-TRF-010 | The system shall keep the purchase in the order history of the buyer after a transfer. | TRF-070 |

From another feature, "Entry": REQ-ENT-004 "The system shall show the barcode of a ticket only to its holder. A ticket has one holder at a time."

## Screens
| ID | Screen | Shows |
|---|---|---|
| TRF-010 | My tickets | list of tickets, soonest event first |
| TRF-020 | Ticket | barcode, event, "Send to someone" |
| TRF-030 | Who gets it? | one field for email address or phone number |
| TRF-040 | Check and send | ticket, recipient, warning, "Send ticket" |
| TRF-050 | Ticket sent | new holder, "Done" |
| TRF-060 | My tickets of the recipient | the ticket, marked as new |
| TRF-070 | Order history | purchases with date and price |

## Texts
| StringID | Text |
|---|---|
| STR-TRF-021 | This ticket was used and cannot be sent. |
| STR-TRF-031 | Email address or phone number |
| STR-TRF-032 | We found nobody with this address or number. |
| STR-TRF-041 | This cannot be undone. |
| STR-TRF-051 | This ticket now belongs to {name}. |
| EML-03 | {name} sent you a ticket. You find it in the app under "My tickets". |
| HLP-014 | Help article "Send a ticket": describes email and phone number, says that sending is final |

## Tests
| ID | Checks |
|---|---|
| TC-TRF-01 | "Send to someone" on an unused ticket |
| TC-TRF-02 | send to an email address |
| TC-TRF-03 | send to a phone number |
| TC-TRF-04 | recipient without an account is refused |
| TC-TRF-05 | TRF-040 shows ticket, recipient and warning |
| TC-TRF-06 | after sending: TRF-050, and the ticket has left the list |
| TC-TRF-07 | recipient sees the ticket and gets the email |
| TC-TRF-08 | a used ticket is refused |
| TC-TRF-09 | order history is unchanged after a transfer |
