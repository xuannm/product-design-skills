# Example 2: from a design to the handoff

Synthetic example: product, people, documents and values are invented.

A finished design becomes a specification, and the specification becomes a package for developers. Two workflows in a row: WF-07 Design to specification, then WF-08 Developer handoff. The session card carries the work from one to the other.

## The request
> The design for sending a meter reading is done, Ines gave her go. The developers start next week. They need it in writing, and I want to know whether anything is missing.

> Thiết kế màn hình gửi chỉ số nước đã xong, chị Ines đã duyệt. Tuần sau dev bắt đầu làm. Giúp mình viết tài liệu cho dev và kiểm tra xem còn thiếu gì trước khi bàn giao.

| Input | What | File |
|---|---|---|
| Design 1.3 | seven frames with node IDs, texts, components, tokens, sizes | [input/design.md](input/design.md), drawn in [input/screens.svg](input/screens.svg), as data in [input/inventory.json](input/inventory.json) |
| Requirements | eight needs, from the product owner | [input/requirements.md](input/requirements.md) |
| Notes and messages | interaction notes, the approval, a decision, a comment | [input/notes.md](input/notes.md) |

![Seven drawn screens with their node IDs](input/screens.svg)

## Why two workflows
- "In writing" and "anything missing before we hand over" are two results, and the second needs the first. There is no specification yet, and the feature is more than a small change. So WF-07 comes before WF-08.
- WF-05, a design review, does not fit: nobody asks whether the design is good. It has an approval.
- `xnm-spec-writer` alone would write the document, but it would not check states, coverage, assets and the approval.

## Answer
**Ready with named gaps.** Six of the seven frames can be built now, in this order: overview, entry, check, sent. "Unusually high" (40:340) cannot.

1. **The approval does not cover 40:340.** Ines Falk approved version 1.3 on 9 April except for this frame. The reason is a contradiction: the requirement says that a photo is required, the frame offers "Send without photo". Henrik Aas decides, with billing.
2. **Customers with a replaced meter are stuck.** Their true reading is lower than the last one and is always refused. This has to be settled before the feature goes live.
3. **Nobody knows what happens when billing does not answer.** Three states have no frame: period closed, sending, not confirmed.
4. **The pale text fails the contrast check** (3.45:1). It is a token of the design system, so the fix is not a matter of this feature.

Read next: [specification.md](specification.md) and [handoff.md](handoff.md).

## First workflow: WF-07
| Step | Skill | Took | Made | Gate |
|---|---|---|---|---|
| S1 | `xnm-design-baseline`, inventory only | IN-1 | R1 screen inventory | passed: every screen has an ID, in and out are named |
| S2 | `xnm-use-case-writer` | | | left out: one kind of user, one path |
| S3 | `xnm-states-and-feedback-design` | IN-1, IN-3, R1 | R3 state matrix | passed: each state is drawn, not needed or missing |
| S4 | `xnm-abnormal-case-finder` | IN-1, R1, R3 | R4 missing cases | passed: both critical cases have a proposal, marked for confirmation |
| S5 | `xnm-spec-writer`, light mode | IN-1, IN-2, IN-3, R1, R3, R4 | R5 specification with 14 requirements | passed: unknown values stand as "to confirm" |
| S6 | `xnm-spec-traceability` | IN-2, R1, R5 | R6 traceability | passed: five gaps, each with its reason |

All six stand in [specification.md](specification.md). Branch taken: the design contradicts a requirement. Neither was written down as the truth; REQ-MTR-010 is on hold.

Card at the end: [session-1-specification.md](session-1-specification.md).

```bash
python3 plugins/process/xnm-product-design/skills/xnm-design-workflows/scripts/session_check.py docs/examples/workflows/2-design-to-handoff/session-1-specification.md
```

```text
# Session check

3 inputs, 6 steps (5 done), 5 results: 0 errors, 0 to review.
```

## What went from one to the other
| In the first card | In the second card |
|---|---|
| IN-1 design 1.3 | IN-1, the same version |
| R5 specification, version 1, ready for review | IN-2, with the words "not approved" |
| DEC-1 and the open questions Q-1 to Q-4 | taken over, so that nobody asks again |
| R3, R4 and R6 | not copied; they are part of the specification |

The second person needs the card, the two files and three sentences: The design is approved except for one frame. The specification is written, not approved. Start with the answer of Henrik Aas on the photo.

## Second workflow: WF-08
| Step | Skill | Took | Made | Gate |
|---|---|---|---|---|
| S1 | `xnm-design-baseline` | IN-1 | R1 baseline record; R7, the frame that is not approved | passed: version, screens, and an approval with a name |
| S2 | `xnm-design-system-lint` | IN-1, IN-4, R1 | R2 four departures | partial: no design file could be read |
| S3 | `xnm-abnormal-case-finder` | IN-1, IN-2, R1 | R3 states and behaviour | passed: taken over from the specification, each critical case has an owner |
| S4 | `xnm-spec-traceability` | IN-2, R1 | R4 contradictions | passed: both places and who decides |
| S5 | none | IN-1, IN-5, R1 | R5 assets | passed: there, or missing with a name |
| S6 | none | IN-2, R1 to R5 | R6 package | passed: readiness is "ready with named gaps" |

All of it stands in [handoff.md](handoff.md). Branches taken: design and specification disagree, so that screen is not ready; critical states are missing, so they go back to the designer.

Card at the end: [session-2-handoff.md](session-2-handoff.md).

```bash
python3 plugins/process/xnm-product-design/skills/xnm-design-workflows/scripts/session_check.py docs/examples/workflows/2-design-to-handoff/session-2-handoff.md
```

```text
# Session check

4 inputs, 6 steps (5 done), 7 results: 0 errors, 1 to review.

## To review

| # | Kind | Where | Finding |
|---|---|---|---|
| 1 | partial result used | S6 | It rests on R2, and S2 is only partly done. |
```

The one point to review is true and stays: the check of the components is only partly done.

## Approved, and not approved
| What | Status | Why |
|---|---|---|
| Design 1.3 without 40:340 | approved | a message with name, date and place exists (`input/notes.md`, 2) |
| Frame 40:340 | changes requested | the same message |
| Specification | ready for review | the developer wrote "looks good to me". He is not the one who approves it, so it is a comment |
| Handoff package | ready for review | nobody has seen it yet |

"Ines gave her go", as the request says, was true for six frames of seven. That is why the message is looked up and not taken from hearsay.

## What was missing
| Missing | What was done |
|---|---|
| A Figma file | The frame list was read. What it cannot show is named as not checked |
| Limit for high use, time limit, number of digits | "To confirm", each with a role. No value was made up |
| Frames for three requirements | Written as proposals and sent back to design (OI-7) |
| Text of the email, text of the warning | Listed as assets with an owner |
| A second language | Asked, not assumed |

## Review checklist
- [ ] Product owner: OI-1 and OI-3; requirements marked inferred or proposed are wanted
- [ ] Engineering: OI-4 and OI-6; the first four screens can be started
- [ ] Billing: OI-2
- [ ] Design lead: 40:340 again, after OI-1; the three missing frames
- [ ] Design system: colour of the secondary text

The list for testers is in [handoff.md](handoff.md#qa-checklist).

## What comes next
When a build exists, WF-09 compares it with design 1.3 and the criteria. When OI-1 is decided, only REQ-MTR-010, frame 40:340 and STR-MTR-021 change; WF-10 follows that.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
