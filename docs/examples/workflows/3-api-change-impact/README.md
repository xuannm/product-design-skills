# Example 3: an API has changed

Synthetic example: product, people, documents and values are invented.

Engineering changes an interface. The question is which requirements, screens, texts and tests that touches, what to do first and what to test again. Workflow: WF-10 Change and impact, standard mode.

## The request
> Engineering moved the ticket API to version 3. Sending a ticket works differently now. Which of our screens and documents have to change, and where do we start?

> Bên kỹ thuật vừa đổi API gửi vé sang bản 3, cách gửi vé giờ khác trước. Màn hình với tài liệu nào của mình phải sửa, và nên bắt đầu từ đâu?

| Input | File |
|---|---|
| New interface, version 3.0, and the notes of the change meeting | [input/api-v3.0.md](input/api-v3.0.md), [input/change-notes.md](input/change-notes.md) |
| What exists: requirements, screens, texts, tests | [input/existing.md](input/existing.md) |
| Interface before, version 2.4 | [input/api-v2.4.md](input/api-v2.4.md) |
| Session card of the design work | [session-before.md](session-before.md) |

## Why this workflow
- An API is the input, but a design already rests on it. So this is WF-10, not WF-04. WF-04 comes back for the one new screen.
- A list of differences alone would be one skill. "Which have to change, and where do we start" asks for impact and order as well.
- The change is decided (notes, lines 3 and 4). Otherwise the work would stop after the size of the impact.

## Answer
**Six of seven screens are touched, eight of ten requirements, seven of nine tests.** The order history and the refusal of used tickets stay as they are.

What matters most: a ticket no longer changes its holder at once. It waits until the recipient accepts. Today the app says "This ticket now belongs to {name}" and removes the ticket from the list. From version 3 on that would be untrue.

1. **First, two answers from Samir Dogan.** Who can go in with the ticket while it waits (TQ-001)? Does an offer end before the event begins (TQ-002)? Without them two people can stand at the door with one ticket.
2. **Start as soon as Samir Dogan has confirmed the change list:** the field for the recipient (email only) and the sentence "This cannot be undone". They wait for no other answer.
3. **Then** the state "waiting" on three screens, one new screen for the recipient, the email, the specification.
4. **To decide by Paul Reyes:** how a waiting ticket is shown ([decision.md](decision.md)). The proposal is to leave it in the list with a mark.

The approvals of December do not cover the six changed screens. Version 2 is switched off on 31 July.

## How the work went
| Step | Skill | Took | Made | Gate |
|---|---|---|---|---|
| S1 | none: list of files and versions, there is no Figma file | IN-2, IN-3 | R1 baseline | passed: every document has a version or is marked unknown |
| S2 | `xnm-technical-input-to-design` | IN-1, IN-3, R1 | R2 seven changes | passed: old value, new value and source; the one new name is kept apart from behaviour |
| S3 | `xnm-spec-traceability` | IN-2, IN-4, R1, R2 | R3 impact matrix | passed: CHG-007 says "none found" and where it was looked for |
| S4 | `xnm-abnormal-case-finder` | IN-2, R2, R3 | R4 six new cases, five questions | passed: both critical cases have a proposal and a question |
| S5 | `xnm-prioritization` | R2, R3, R4 | R5 eleven updates, sixteen tests | passed: each has an owner, a place and a check |
| S6 | `xnm-design-decision-record` | R2, R3, R5 | R6 record DEC-2 | passed: it says "not decided" |

R1 to R4 stand in [impact.md](impact.md), R5 in [updates.md](updates.md), R6 in [decision.md](decision.md).

Branches taken: the change contradicts a requirement of another feature (REQ-ENT-004), so that part stops and the rest goes on. A part is already built, so app 5.8 is listed apart.

## Before the change: what rests on the API?
The card of the design work names under "Rests on" what each result was made from. The script follows it:

```bash
python3 plugins/process/xnm-product-design/skills/xnm-design-workflows/scripts/session_check.py docs/examples/workflows/3-api-change-impact/session-before.md --after IN-1
```

```text
# What rests on IN-1

| Step | State | Makes | Through | Approved |
|---|---|---|---|---|
| S1 | done | R1 | IN-1 | – |
| S3 | done | R3 | R1 | R3 by Paul Reyes, 5 December 2025 |
| S4 | done | R4 | R1, R3 | – |
| S5 | done | R5 | R3, R4 | – |
| S6 | done | R6 | R1, R3, R4, R5 | – |
| S7 | done | R7 | R3, R4, R5, R6 | R7 by Paul Reyes, 12 December 2025 |

Check these in this order and make again only what the change touches. A new version of an approved result needs a new approval.
```

This says where to look and which approvals are touched. It does not say what is wrong there. It also knows only this card: specification, texts and tests came later and were found through the links in `trace.json`.

## After the change
Two cards. [session-change.md](session-change.md) is the card of this work. [session-after.md](session-after.md) is the card of the design work, brought up to date: the new version of the API, the steps that have to be looked at again, and the old approvals with the version they were given for. No result is called approved any more.

```bash
python3 plugins/process/xnm-product-design/skills/xnm-design-workflows/scripts/session_check.py docs/examples/workflows/3-api-change-impact/session-after.md
```

```text
# Session check

3 inputs, 7 steps (0 done), 6 results: 0 errors, 0 to review.
```

```bash
python3 plugins/process/xnm-product-design/skills/xnm-design-workflows/scripts/session_check.py docs/examples/workflows/3-api-change-impact/session-change.md
```

```text
# Session check

4 inputs, 6 steps (6 done), 6 results: 0 errors, 0 to review.

## Not checked

- not checked: reviews: the card has no such section
```

If the old card had only got the new version of IN-1 and kept its steps as they were, nothing would have warned the next reader. That is why the steps go back to "pending". A step that names the version it used, such as "IN-1 v2.4", is found by the script on its own.

## What was missing
| Missing | What was done |
|---|---|
| Who may use a ticket while it waits | TQ-001, blocking; assumption A-1; the contradiction with "Entry" is shown |
| Length of an offer | TQ-002, blocking; no duration was made up. The API document shows one date as an example, which is no rule |
| Reason for dropping the phone number | "Few people used it", without a figure (notes, line 2). It stands as a statement, not as evidence |
| Design file | Listed as not checked, not as unaffected |
| Names of people for some updates | Roles, for example "designer" |
| Test cases for the change | Seven changed, seven new, two to run again |

## Review checklist
- [ ] Samir Dogan: the change list is right and complete (R2)
- [ ] Samir Dogan, with Lena Ortiz for the first: TQ-001 and TQ-002
- [ ] Lena Ortiz: the four new requirements, and REQ-TRF-003 is given up
- [ ] Paul Reyes: DEC-2
- [ ] Nia Brandt: STR-TRF-031, 041, 051, EML-03 and HLP-014 are hers to change
- [ ] Designer: the design file was searched for more places that show a transfer
- [ ] Everybody: nothing was changed before R2 was confirmed

The regression checklist is in [updates.md](updates.md#regression-checklist).

## What comes next
With the answers, WF-04 goes on in [session-after.md](session-after.md) for the changed parts. WF-07 follows for specification 1.3, and WF-09 when a build exists.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
