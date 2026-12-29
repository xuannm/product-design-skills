# Recurring payment, requirements v0.9
- REQ-RP-01 The person sets recipient, amount, rhythm (weekly, monthly) and day.
- REQ-RP-02 Before confirming, the person sees the date of the first payment.
- REQ-RP-03 A recurring payment can be paused and continued later without setting it up again.
- REQ-RP-04 Two days before each payment the person gets a push notification with recipient and amount.
- REQ-RP-05 If the balance is too low, the person is told when the next attempt takes place.
- REQ-RP-06 Every change is written to the audit log with time and user.
- REQ-RP-07 A single payment is at most 1,000.00.
- REQ-RP-08 Stopping a recurring payment asks for confirmation once.
