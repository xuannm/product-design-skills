# What does this design choice rest on?

Read with `xnm-research-repository`, or by a skill that reviews, specifies or designs while the project keeps research. For a project without any, this page is not needed and research is not mentioned.

## 1. Which choices
Not every one. Take those the work turns on, usually up to five: what the user has to do first, what is left out or hidden, the order of steps, what is asked of people, a default, a promise in the text, whatever is hard to undo or was disputed. A spacing, a component of the design system or a common convention needs no research.

## 2. Look it up
1. By link: `research_book.py support <files>` lists decisions, requirements and solutions with their state; `--ids "REQ-4; DEC-002"` only those on the screen.
2. By meaning: `find --words` with the words of the screen and with those people use, also in the other languages of the files. A choice often has no ID, and an insight about it exists all the same.
3. **Read the entry.** A link shows that somebody saw a connection, not that the evidence says it. Same users, same situation, same version?

No Python: read the tables and say that nothing was checked by script.

## 3. Say in which state it is
| State | When | In the result |
|---|---|---|
| **Evidence** | an entry says it, for these users and this version | ID, how many participants, how sure: "IN-07, 6 of 8, moderate" |
| **Need shown** | the difficulty is shown, the solution is not | both halves: "That they check by phone is shown (IN-07). That a time stamp ends it is an assumption" |
| **Against it** | an entry says the opposite | both sides with IDs, and who decides |
| **Old or replaced** | it rests only on another version, or on an entry marked as replaced | what has changed since, and whether that touches this choice |
| **Another reason** | law, contract, technology, strategy, a standard, a convention people know | the reason. Nothing is missing |
| **Assumption** | nothing of this is there | "assumption", and only if it matters, the cheapest look |

**The step most often skipped is the one from need to solution.** Research on a problem carries the problem. That this screen solves it is a statement of its own and usually an assumption until somebody has used it.

## 4. What it does to the work
- **An assumption is not a fault.** It has no level, does not stand in the table of findings and holds nothing up. Most of a design consists of them.
- **Evidence against the design can be a finding.** Its level comes from what happens to the user, as with every finding; how sure the evidence is goes under Confidence. A weak entry gives a question, not a fault.
- **No evidence does not lower a finding.** A button that cannot be reached is wrong without a study. Research does not outvote a standard for access or safety either.
- **A choice against research can be right.** If a decision on record says why, quote it and do not open it again without something new.
- Costly or hard to undo, and an assumption: say what would sink it and the smallest check (`opportunity-tree.md` in the references of `xnm-discovery-plan`), and hold the release until the least evidence for such a choice is there (`enough-evidence.md`, same place). A prediction (`prediction-and-result.md` in the references of `xnm-design-decision-record`) goes with it and does not replace it. Small and easily undone: go on.

## 5. Where it stands
| Work | Place |
|---|---|
| Quick review, short answer | one or two lines after the findings, only what could change a decision |
| Full review | a part "What the main choices rest on" after the findings: choice · state · IDs · what follows |
| Specification, requirements | a field `Based on` with each requirement that has one: IDs, another reason, or "assumption". For the rest nothing |
| Flow, concept, ideas | with the choice it belongs to, in half a line |
| Prioritised list | with the score it supports; research and business reasons in different columns |

Once in a job, not once for each skill that takes part. No count such as "60% backed by research": it rewards evidence for things nobody doubted.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Support | "Research confirms this screen." | "That people want to know before they set out is shown (IN-07, 6 of 8). Whether they notice the line under the photo nobody has seen." |
| Gap | "12 decisions have no evidence!" | "One assumption matters here: that volunteers record returns the same day. If not, the page promises something wrong. Look at last week's list." |
| Conflict | "Remove the printed label (IN-12)." | "REQ-014 asks for a printed label; five of six had no printer (IN-12, moderate). The owner of returns decides. Until then offer the code on the phone beside it." |
| Nothing kept | "No research was found. Please provide…" | *(not mentioned)* |

(All examples are invented.)

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
