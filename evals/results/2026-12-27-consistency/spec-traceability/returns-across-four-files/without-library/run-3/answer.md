**The set isn't ready to hand over yet.** Only REQ-03 (damage photo) lines up across requirement, screen and test. Four screens contradict or fall short of the requirements, two tests still check the old rules, and two requirements have neither a screen nor a test. Most fixes are small text edits. The missing parts, REQ-07, REQ-09 and gift cards, are the real risk for Friday.

I treated requirements v1.3 as the correct version wherever files disagree.

## Fix before Friday

### Contradictions

| # | Where | Problem | Fix |
|---|---|---|---|
| 1 | S1, REQ-01, CHG-04 | The screen says "within 30 days after **ordering**". The rule is now after **delivery**. | "Return within 30 days after delivery." |
| 2 | S2, REQ-02, CHG-01 | The screen still says "(optional)". The change list says S2 was updated, but this file doesn't show it. | "Other: tell us more (at least 10 characters)". Also check whether you exported an old version of S2. |
| 3 | T2, REQ-02, CHG-01 | The test expects Next to stay **active** with an empty text. That is the old rule. | Next is inactive at 0 and 9 characters, and active at 10. |
| 4 | S4, REQ-05 | The screen says shipping is "deducted **later**". The customer must see the final amount before sending. | Show item price, shipping deducted and refund total. |
| 5 | T6, REQ-06, CHG-02 | The test allows **15** minutes. The rule is now 5. | "Email with label arrives within 5 minutes." |
| 6 | S1, REQ-08, T7 | Final sale items are greyed out, but no reason is given for the customer. T7 expects one. | Add to each item: "Final sale: can't be returned." |
| 7 | T8, CHG-03 | It tests exchange (REQ-10), which was removed from this release. | Remove T8 from this release. |

**T2 and T6 are the most dangerous:** they can pass while the product breaks the current requirement.

### Gaps

| # | Requirement | Missing | Needed |
|---|---|---|---|
| 8 | REQ-07, label cannot be created | Screen and test. S5 only covers success. | An error state with a retry, plus tests for failure, a successful retry and a repeated failure |
| 9 | REQ-09, support starts a return | Screen and test | A support flow, or a note saying where it is designed, plus a test |
| 10 | REQ-04, gift card refund | The gift card half: S4 shows only a card, and T4 tests only a card | An S4 variant such as "Refund to: a new gift card", plus a test |

## Smaller points

- **S5, "The label is in your inbox":** the email can take up to 5 minutes, so this may be untrue when the screen appears. "Your return is on its way" is also early, as the customer hasn't posted anything yet. Suggested text: "Return registered. We'll email your label within 5 minutes."
- **S6, Track return:** it has no requirement and no test. "Refund in 3 to 5 days" is a promise with no source in these files. Add a requirement and test, or take S6 out.
- **S3, "up to 3":** the maximum isn't in REQ-03, and the text doesn't say that one photo is required. Suggested text: "Add 1 to 3 photos of the damage", if 3 is the agreed limit.
- **T1:** it tests days 29 and 31, but not day 30 itself. Add it.

## Coverage after checking

| Requirement | Screen | Test |
|---|---|---|
| REQ-01 Return period | S1 wrong | T1 OK, add day 30 |
| REQ-02 Reason | S2 wrong | T2 outdated |
| REQ-03 Photo | S3 OK, clarify text | T3 OK |
| REQ-04 Refund method | S4 card only | T4 card only |
| REQ-05 Refund amount | S4 wrong | T5 OK |
| REQ-06 Label email | S5 wording too early | T6 outdated |
| REQ-07 Label failure | **None** | **None** |
| REQ-08 Final sale | S1 reason missing | T7 OK |
| REQ-09 Support | **None** | **None** |
| No requirement | S6 | T8 (removed REQ-10) |

## Decisions I need from you

1. **Is REQ-09 (support) in this release?** If it is, who is designing it? If not, move it out of v1.3 and add it to the change list.
2. **Is S6 in scope,** and who confirmed "3 to 5 days"?
3. **Which shipping costs does REQ-05 deduct:** the original delivery, the return, or both? Does that also apply to damaged items? Have legal check this, because consumer rules in your markets may limit it.
4. **Can a damaged final sale item be returned?** REQ-08 currently blocks it without exception.

## Suggested order

1. Correct S1, S2, S4, T2 and T6, and remove T8.
2. Answer questions 1 to 3, as they decide how much design work is left.
3. Design the REQ-07 error state and the gift card variant, and write their tests.
4. Add the later screen and test edits to `changes.md`, and correct CHG-01's "Screen S2 updated" if S2 really wasn't changed.

If items 8 to 10 can't be finished by Friday, hand over with them listed as open, each with an owner and a date.

**Not checked:** I only had the screen texts, not the layouts, states or flow between screens. I also didn't have v1.2, so I can't tell whether `changes.md` lists every change.
