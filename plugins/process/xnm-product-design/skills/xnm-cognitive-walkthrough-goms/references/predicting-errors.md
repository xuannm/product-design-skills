# What could anybody do wrong here?

Read when a wrong step costs money, health, rights, data or another person's trust, or cannot be taken back: a transfer, a dose, a deletion for a whole team, access for a stranger. The four questions of the walkthrough ask whether a **newcomer finds** the way. This asks what goes wrong for **people who know it**, too: they are in a hurry, interrupted, or sure of themselves.

Not for a whole product. One to three tasks; for ordinary screens the walkthrough and undo are enough.

## 1. Take the task apart
Goal, then parts, then single operations, with the order that holds between them.

```
0 Pay a new supplier            order: 1, 2, 3; if the supplier exists, leave out 1
  1 Enter the supplier          1.1 find the account number on the invoice · 1.2 type it · 1.3 compare it
  2 Set the payment             2.1 amount · 2.2 date
  3 Release it                  3.1 read the summary · 3.2 confirm · 3.3 see that it went out
```
- Stop dividing where a slip would no longer have a consequence of its own.
- What happens **off the screen** counts: reading a letter, measuring, asking a colleague. So does **checking**, which most flows leave out.
- Take the task as it is really done. From a design alone it is an assumption; say so.

## 2. Ask each operation what fits it
| Kind of operation | Could be | Often in software |
|---|---|---|
| **Doing** | left out · twice · too soon · too much or little · on the wrong thing | the row above; Enter sends; a decimal point; the button that was "Next" is now "Send" |
| **Looking up** | not found · wrong one · incomplete | two people with one name; old value; unit not seen |
| **Checking** | not done · too early · done by habit | a summary confirmed unread; a tick before it is complete |
| **Telling** | not told · unclear · to the wrong one | handing over to a colleague; a note nobody sees |
| **Choosing** | the wrong one · none | two options that differ in one word; a default nobody noticed |

Write down only what a sensible person could do **here**, and what in the design invites it. Empty boxes stay empty.

**Slip or mistake?** Somebody who meant the right thing and did another (slip) is helped by distance, difference and undo. Somebody who meant the wrong thing (mistake: wrong belief about the rule, state or unit) confirms every question with conviction; only showing the state and the consequence helps. A step that was forgotten needs a reminder at the place where it is due. Who breaks a rule on purpose usually has a reason: look for what the rule costs them.

## 3. One line for each
| # | Operation | What goes wrong, and what invites it | Then | Noticed by whom, when | Can be put right until | Consequence | Remedy |
|---|---|---|---|---|---|---|---|

- **Order:** heavy and noticed too late · heavy · light and frequent. The level comes from the consequence, as in every review.
- **How often** is said only when somebody has data; otherwise "not known". No percentages, no sum of errors.
- **Noticed too late** is the most useful column: the summary that shows the same wrong number again notices nothing.

## 4. Remedies, strongest first
1. **Take the operation away:** the invoice is read by the product, the unit is fixed.
2. **Make the wrong one impossible or hard:** limits from the case itself, things that look alike moved apart, nothing dangerous where the finger already is.
3. **Make it seen in time:** compare with an *independent* source (name of the account holder, the last dose), not with the entry itself.
4. **Make it reversible:** undo, a time to call it back, a draft.
5. **A second person,** if they see the original and may say no. One who only confirms adds nothing.
6. **A question, a warning, a training:** last. A question that always comes is answered by habit.

Each remedy is a new operation: go through step 2 once more for it. A step that protects is not cut for the sake of time in Part 2.

## What it is worth
A prediction, not an observation: write "could", never "users do". The method finds many errors and invents some. In a study with a ticket machine, people who had just learned it found more real errors than a group that only searched by general principles, but also raised more false alarms than those who used the other method tested; asked again, they agreed only moderately with themselves (r about 0.4 to 0.6). So two people do it apart and join their lists, somebody who knows the work strikes out what cannot happen, and the heavy ones are tried with people (`xnm-usability-test-plan`). It does not compare two designs by the number of lines. No chance of an error is calculated: that needs data that a design team does not have.

What the **system** does wrong is another list: `xnm-abnormal-case-finder`.

## Example (invented, a clinic's order form)
| # | Operation | What goes wrong, and what invites it | Then | Noticed | Until | Consequence | Remedy |
|---|---|---|---|---|---|---|---|
| 1 | 2.1 set the dose | 50 instead of 5.0: field without unit, the point is dropped when pasted | ten times the dose is ordered | the summary repeats "50"; perhaps the pharmacy | the order is filled | Critical | Unit fixed in the field; the usual range from the clinic's own list; compare with the last order |
| 2 | 1.1 find the patient | the row above: two people with one surname, birth date in another column | order for somebody else | nobody in the form | the order is filled | Critical | Name with birth date in each row and at the top of the form |

**Sources:** taking the task apart and asking by kind of operation follow hierarchical task analysis and SHERPA (Systematic Human Error Reduction and Prediction Approach), as described and tested by Neville Stanton and Christopher Baber, "Error by design: methods for predicting device usability", Design Studies (2002); the kinds are shortened and the examples are ours. Slips, lapses, mistakes and violations: James Reason, *Human Error* (1990), not read again for this page. The order of the remedies is our own judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
