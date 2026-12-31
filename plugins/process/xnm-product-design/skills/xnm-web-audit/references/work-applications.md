# Applications people work in: admin panels, back offices, internal tools

Read this instead of the groups for the home page, trust, commerce and booking when people work in the product for hours, on records that others depend on. The other groups of the skill still hold.

Faults here are seldom seen on one screen. They lie between screens: a record nobody can correct, a right that holds in the list and not in the export, an approval of something that has changed since. So the review begins with two matrices, not with the pictures.

## Contents
Ask for · Process · Which skill goes deeper · Checks · Level by harm and frequency · Weak and strong · In the report

## Ask for
- Screens, a prototype, a specification or access to a test system. With access: only test data, and nothing is saved, sent or deleted without a yes.
- Roles, and what each may do. Records and their states. Rules for approval.
- How often each task is done, by how many people, on how many records. Nobody knows: write "frequency not known" and ask; do not invent it.

What is missing does not stop the review: read roles and records from the screens, mark them as assumed, and say what stays open.

## Process
1. **Frame it** in a few lines: who works here, on which records, what is done daily, what would do the most harm if it went wrong.
2. **Draw two matrices** from the material: records × operations, and roles × rights (`work-matrices.md`). Every empty cell is a question: not needed, forbidden, or forgotten? Most missing screens and rights are found here.
3. **Choose the groups** of checks below whose thing exists in the product. Name those left out.
4. **Walk three tasks** from beginning to end, each in the role that does it: the most frequent; the one with the heaviest effect; one that goes wrong half-way. With approvals, also as the person who approves. Note for each step what is seen, decided, typed and remembered.
5. **Bring in the skills** that go deeper (table below), only where the material calls for them. Give them the matrices, so that nothing is asked twice.
6. **Try to refute** every critical and major finding at its place: is it there, would somebody meet it, is it a rule of the organisation? Then one table, in the order below.

**Quick:** steps 1 and 2 in short, one task, and the three groups with the greatest possible harm. Say which groups were left out.

**What a picture cannot prove.** That a button is hidden says nothing about whether the service refuses the action. Enforcement of rights, two people saving at once, speed with real amounts and completeness of the log are `To verify` with engineering, unless a test system, a specification or a log shows them.

## Which skill goes deeper
| Seen | Skill or reference |
|---|---|
| Table, filter, selection | `data-tables.md` in the references of `xnm-data-visualization-design` |
| A record or long form that is hard to scan | `dense-screens.md` in the references of `xnm-visual-hierarchy-design` |
| Overview with key figures | `dashboards.md` there |
| Where one lands, undo or confirm, two people at once | `after-the-action.md`, `behaviour.md` of `xnm-interaction-flow-design` |
| Schedules, jobs, queues, log | `scheduled-work.md` of `xnm-interaction-flow-design` |
| Entry forms | `xnm-form-design`, with its `form-cases.md` |
| Empty, partial, refused, long jobs | `data-and-recovery.md` of `xnm-states-and-feedback-design` |
| A record with many states | `xnm-state-machine-model` |
| Rules decide who approves or what is valid | `xnm-business-rules-decision-model` |
| Nobody can say how the work runs across people | `xnm-business-process-model` |
| A frequent task that feels slow | `xnm-cognitive-walkthrough-goms`, `effort.md` of `xnm-interaction-flow-design` |
| Keyboard, screen reader, dense grids | `xnm-accessibility-review` |
| Cases that nobody drew | `xnm-abnormal-case-finder` |
| Is this step or this solution needed at all? | `solution-critique.md` in the references of `xnm-review-orchestrator`. What a control protects: `controls-and-data.md` |

A skill that is not installed: do its part with the checks here and say so.

## Checks
C = critical, M = major, m = minor. The level is a starting point: see "Level by harm and frequency".

### CRUD – Records and what can be done with them
| Code | Check | Level |
|---|---|---|
| CRUD-01 | Every record can be created, found, opened, changed and ended by somebody, or the reason why not is known; no record gets stuck without a way on | M |
| CRUD-02 | What cannot be changed any more (sent, booked, closed) says so before the attempt and offers the right way: correct, reverse, new version | M |
| CRUD-03 | Delete, deactivate, archive and cancel are different words with different effects, and each says which one it is | M |
| CRUD-04 | Before something is ended, one sees what hangs on it: linked records, people, planned jobs. What happens to them is decided, not left to chance | C |
| CRUD-05 | What was deleted by mistake can be brought back, or it says before that it cannot and why | C |
| CRUD-06 | After every operation the person sees the record with its confirmed state and gets back to the same place in the list | M |
| CRUD-07 | Copying says what is taken over and what is not: state, owner, dates, rights | m |

### PERM – Roles and permissions
| Code | Check | Level |
|---|---|---|
| PERM-01 | For every role it is settled what it sees, does and administers; each role has a view of its own, not the administrator's with grey parts | M |
| PERM-02 | A right holds in the same way everywhere: list, detail, search, export, message, link opened directly, action on many | C |
| PERM-03 | Rights are given in terms of work ("may refund up to a limit"), with their effect shown before saving; one can see what a person may do in the end, and through which role | M |
| PERM-04 | Not allowed: it is clear why, and who can help, without telling that something secret exists | M |
| PERM-05 | Duties that must not meet in one person are named, and the conflict is shown when the role is given, not found later | C |
| PERM-06 | Nobody can lock out the last administrator, or raise their own rights, without a second person or a way back | C |
| PERM-07 | Rights for a time (holiday, project, emergency) end by themselves and are seen as such | M |
| PERM-08 | A right taken away, or a change of role, during the work is told, and entries are not lost in silence | M |

### GRID – Data tables
| Code | Check | Level |
|---|---|---|
| GRID-01 | The columns answer the question with which people come; the first says which record it is | M |
| GRID-02 | Sorting, filters, search, sums and "all" hold for all records, or say that they do not | C |
| GRID-03 | What is filtered is always seen, and a view used daily can be kept | M |
| GRID-04 | It is designed for nothing, one, many and very many records, long values and slow answers | M |
| GRID-05 | Values can be trusted at a glance: unit, currency, time zone, how old; zero, empty, not known and not allowed look different | M |
| GRID-06 | The table can be worked by keyboard, and row actions do not depend on hover | M |

### MASS – Actions on many
| Code | Check | Level |
|---|---|---|
| MASS-01 | Before it runs: how many, which set (seen, page, all that match), and what changes | C |
| MASS-02 | Records that cannot take part are named before, with the reason, and the rest can go on | M |
| MASS-03 | The result is told record by record: done, not done and why; only those that failed are tried again | C |
| MASS-04 | A heavy one can be tried on a few or previewed, and there is a way back, or it says that there is none | C |
| MASS-05 | It runs on while people work elsewhere; the end and the result are found later, also by the one who takes over | M |
| MASS-06 | Import: checked before anything is written, faults by row and column, doubles are decided (skip, replace, both), and one import can be undone as a whole or found again | C |

### APPR – Approval
| Code | Check | Level |
|---|---|---|
| APPR-01 | Who approves sees what is decided: what, how much, for whom, what is different from before or from usual, and the evidence, in one place | C |
| APPR-02 | What is approved is what was seen. Changed since then: the change is shown and the decision is asked anew | C |
| APPR-03 | Nobody approves their own request where a second person is demanded, also not through a stand-in or an action on many | C |
| APPR-04 | The one who asked sees where it is, with whom, since when, and can withdraw or remind | M |
| APPR-05 | Nobody there, term over, refused, sent back for more: each has a next step and an owner | M |
| APPR-06 | Refusing and sending back are two things; the reason is asked for, and it is said who reads it | M |
| APPR-07 | The queue is in order of what is urgent and at risk, and leads from one case to the next | M |
| APPR-08 | The number of approvals fits the risk. If nearly all are waved through, the control protects nobody: say so | M |

### DATA – Integrity
| Code | Check | Level |
|---|---|---|
| DATA-01 | Two people change the same record: nobody's work is overwritten in silence; the difference is shown and one can choose | C |
| DATA-02 | Wrong values are stopped at the entry, with the reason; doubtful ones warn and let pass with a reason. The two look different | M |
| DATA-03 | A possible double is shown before a record is created; joining two shows what stays, and can be undone or is confirmed | M |
| DATA-04 | Where a value comes from is seen: typed, calculated, taken from another system; one that comes from elsewhere is not changed here in vain | M |
| DATA-05 | A change that counts from a date shows from when it holds and what it does to what already exists | C |
| DATA-06 | Several records that belong together are saved all or not at all, or it is told what is only half done | C |
| DATA-07 | The history of a record tells who, what, before and after, when, by hand or by the system, and why, where a reason was asked | M |
| DATA-08 | Test and real data cannot be confused on any screen | C |

### EXCP – Exceptions
| Code | Check | Level |
|---|---|---|
| EXCP-01 | Cases that do not go through land in a place where somebody looks, with cause, age and owner; none disappears | C |
| EXCP-02 | From an exception one gets to the cause and the repair, not only to a message | M |
| EXCP-03 | Going past a rule is a way of its own: who may, with a reason, seen by others, for this case only | C |
| EXCP-04 | A mistake found late can be put right without wiping out what happened: counter-entry or correction, linked with the first | C |
| EXCP-05 | The case the form does not know can be recorded without false values ("999", "n/a", a full stop) | M |
| EXCP-06 | When another system is away, it is said what still works, what waits, and how one sees that it caught up | M |

### EFFI – How fast the daily work goes
| Code | Check | Level |
|---|---|---|
| EFFI-01 | The first screen of a role is its work: what waits, in order, not a welcome | M |
| EFFI-02 | The most frequent task needs no change of screen for something that could stand beside it, and nothing is carried over from memory or typed twice | M |
| EFFI-03 | One gets from case to case without going back to the list each time | M |
| EFFI-04 | The usual case is filled in and quick; only the unusual one costs more | M |
| EFFI-05 | It can be done by keyboard; shortcuts are shown where the action stands | m |
| EFFI-06 | Broken off by a call or a colleague, one finds the case, the entries and the place again | M |
| EFFI-07 | What people keep in a spreadsheet or on paper beside the tool is known, and it is said what is missing here | M |

How to judge and compare: `daily-work.md`.

## Level by harm and frequency
| The fault | Occurs often | Occurs rarely |
|---|---|---|
| loses, exposes or falsifies data, money or access | C | C |
| touches many records or people at once, or is found only later | C | C, or M if it is easily put right |
| leads to a wrong decision or work done again | M | M |
| only slows down | M in a task done all day, else m | m |

Frequency comes from the material or from somebody who knows. Without it give the lower of the two levels, add "M if done daily", and ask.

**Order of the report:** loss, exposure or false data → rights and approvals that do not hold → work that stops → work that is slow, by time lost in all → polish.

**A rule of the organisation is not a fault.** A second signature costs time on purpose. Say what it costs and what it protects (`controls-and-data.md`), and let its owner decide.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Records | "Editing is missing." | "A supplier can be created and archived, but nobody can change its bank details; the buyer role has only 'Archive' (CRUD-01, supplier page). People will create it a second time." |
| Rights | "Permissions are unclear." | "'Salary' is hidden in the staff list for team leads, but the export dialog of the same list offers it as a column (PERM-02). To verify: does the file contain it?" |
| Many | "Bulk delete is dangerous." | "'Delete all' after filtering 40 of 3,200 rooms does not say which set is meant (MASS-01)." |
| Approval | "Add more information." | "The approver sees the new total, not that it was raised after the first approval (APPR-02)." |
| Speed | "Too many clicks." | "Each of about 150 daily returns, a number given by the team lead, needs the order page opened to read one date; show it in the row (EFFI-02)." |

## In the report
The template of the skill, with these additions: roles and records under the title; a column "Role" in the findings; the gaps of the two matrices before the findings; for each task walked its role, its frequency and who gave it, and where it holds people up; at the end, apart, what engineering has to verify and what the owner of a rule has to decide.

What the checks rest on: `work-sources.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
