# Screens, export of 14 December
The texts are complete: every text and every button of a screen is listed.

| ID | Name | Texts and buttons | Serves |
| --- | --- | --- | --- |
| RP-010 | Set up | "Recipient" · "Amount, up to 1,000.00" · "Every: week, month" · "On day" · button "Continue" | REQ-RP-01, REQ-RP-07 |
| RP-020 | Check | "Anna K. gets 450.00 every month, on day 1" · "You can stop this at any time" · button "Confirm" | REQ-RP-02 |
| RP-030 | Done | "Your recurring payment is set up" · button "Close" | REQ-RP-01 |
| RP-040 | Detail | "Anna K." · "450.00 every month" · "Next payment: 1 February" · buttons "Edit", "Stop payment" | REQ-RP-03, REQ-RP-08 |
| RP-041 | Stop | "Stop the payment to Anna K.? Payments already made are not affected." · buttons "Stop payment", "Keep" | REQ-RP-08 |
| RP-050 | Balance too low | export failed, no texts | REQ-RP-05 |

Audit log: the events recurring_payment_created, _changed and _stopped are specified with time and user in the interface document v3.
Push notification: the text is written by the messaging team; it is not part of this export.
