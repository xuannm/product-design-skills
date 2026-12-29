# R5 Screens and states

Synthetic example: product, people, documents and values are invented.

Version 2, for prototype version 2. "How to reach it" names the test controls beside the prototype.

## Screens
| ID | Screen | Requirements |
|---|---|---|
| EXT-010 | My loans | REQ-EXT-001, 003, 005 |
| EXT-020 | Extend this loan?, with waiting | REQ-EXT-002, 006, 010 |
| EXT-030 | Extended | REQ-EXT-002, 007, 008 |
| EXT-040 | This loan cannot be extended | REQ-EXT-004 |
| EXT-050 | We do not know yet | REQ-EXT-009, 010 |
| EXT-060 | Your loan was not extended | REQ-EXT-009 |

## States of the list, EXT-010
| State | What the member sees | Action | How to reach it |
|---|---|---|---|
| Normal | loans by due date; Extend where it is possible | Extend | Six loans |
| Extended loan before the limit | new date, Extend again | Extend | extend the cordless drill |
| Limit reached | "Cannot be extended again: two extensions were used." | none | wallpaper steamer |
| Safety check due | reason, "bring it back on time" | none | hedge trimmer |
| Overdue | "Overdue since", desk hours (A-2) | none | belt sander |
| Waiting | "Waiting for the desk system. The date above counts until then." | none | agree, then go back at once |
| Not confirmed | "Extension not confirmed. The date above counts for now." | Check again | No answer, then back to the list |
| Result came while away | the result as a note at the loan | none | Slow, agree, go back, wait |
| Empty | what will appear here and when | none | No loans |
| Loading | heading and grey lines | none | Still loading |
| Cannot be loaded | "Your due dates have not changed." | Try again | Cannot be loaded |
| No connection | last known list with its time; no Extend | none | No connection |

## States of the request, EXT-020 to EXT-060
| State | What the member sees | Action | How to reach it |
|---|---|---|---|
| Free extension | new date, "Fee: None", one more is possible | Extend to (date) | cordless drill |
| Extension with fee | new date, EUR 2.00, also on the button | Extend to (date) for EUR 2.00 | tile cutter |
| Asking | note above the button; further presses send nothing | Back | any |
| More than 3 seconds | "This takes longer than usual", leaving is safe | Back | Slow |
| Extended | new date, fee or "There is no fee", email announced | Back | Usual |
| Reserved | reason, date to bring it back, no fee, desk hours | Back | pressure washer |
| Not known | the old date counts; checking does not extend twice | Check again | No answer, either one |
| Not extended | old date, no fee | Try again | No answer, and it was not extended; Check again |

## Not needed, or not shown
| Case | Treatment |
|---|---|
| `LIMIT` or `CHECK_DUE` as an answer although the list said otherwise | Not in the prototype. Proposal: EXT-040 with the reason the list uses |
| Check again gets no answer either | Not in the prototype. Proposal: EXT-050 stays and says when it last asked |
| Many loans, very long tool names | Texts wrap and the list grows; more than 20 loans were not looked at |
| Member signed out, account blocked | Not in the material; to be settled with the rest of the app |
| A second device extends the same loan | LIM 5 suggests that both count. To be asked together with Q-3 |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
