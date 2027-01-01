# Requirements: patterns, a worked screen and acceptance criteria

Read with `xnm-spec-writer`. The product is an invented app that helps small teams plan their week.

## Sentence patterns (EARS)

| Pattern | Form | Example |
|---|---|---|
| Ubiquitous | The system shall … | The system shall show each task's owner on the plan screen. |
| Event | When <trigger>, the system shall … | When the user moves a task to another day, the system shall save the change and show the new day within 1 s. |
| State | While <state>, the system shall … | While the device is offline, the system shall show the last synced plan and mark it "Not synced". |
| Optional feature | Where <feature is present>, the system shall … | Where the team has enabled workload limits, the system shall mark a person whose tasks exceed the limit. |
| Unwanted behaviour | If <condition>, then the system shall … | If saving a change fails, then the system shall return the task to its original day and offer Retry. |
| Combined | While <state>, when <trigger>, the system shall … | While a sync is in progress, when the user edits a task, the system shall queue the edit and apply it after the sync. |

One pattern, one behaviour, one ID. If a sentence needs "and", it is usually two requirements. One result and how it is shown may stand together ("save the date and show the card in that day"); two results that can fail apart may not ("cancel the appointment" and "start the refund").

## A worked screen (light mode)

```
### PLN-020 Week plan
Purpose: show the team's tasks for one week and let the lead move and reassign them.
Entered from: PLN-010 Home, notification "Plan changed" · Exits to: TSK-030 Task detail · Figma: UX <link> · UI <link>

Elements
| # | Element | Type | Content / StringID | Action | Display condition |
| 1 | Week selector | control | STR-PLN-001 | Previous / next week | Always |
| 2 | Day column | list | date | – | One per working day `[TO CONFIRM: are weekends shown?]` |
| 3 | Task card | card | title, owner, status | Tap: open TSK-030. Long press: move | One per task |
| 4 | Load marker | badge | STR-PLN-014 | – | Where workload limits are enabled and the person is over the limit |

Requirements
REQ-PLN-020 [Mandatory] When PLN-020 opens, the system shall show the current week.
REQ-PLN-021 [Mandatory] When the user moves a task card to another day, the system shall save the new date and show the card in that day.
REQ-PLN-022 [Mandatory] If saving the move fails, then the system shall return the card to its original day and show STR-ERR-005 with a Retry action.
REQ-PLN-023 [Mandatory] While the device is offline, the system shall show the last synced plan with the label STR-PLN-020 and the time of the last sync.
REQ-PLN-024 [Recommended] When a task is moved, the system should notify its owner. `[TO CONFIRM: channel and timing, owner: PO]`

States
Default · Loading (skeleton for cards) · Empty week (STR-PLN-030 with an Add action) · Error (plan could not be loaded: STR-ERR-001, Retry) · Offline · Read-only (member without edit rights) `[TO CONFIRM: is read-only drawn?]`

Interruptions
App sent to the background during a move → the move is completed or reverted, never left half done · Connection lost during save → REQ-PLN-022

Acceptance criteria
AC-PLN-021-1 Given a week with a task on Tuesday, when the lead drags it to Thursday, then the card appears under Thursday and remains there after the screen is reopened.
AC-PLN-022-1 Given the server rejects the save, when the lead drags a task to Thursday, then the card returns to Tuesday and STR-ERR-005 is shown with Retry.
AC-PLN-023-1 Given the device is offline, when PLN-020 opens, then the last synced plan is shown with "Not synced" and the last sync time.
```

## Acceptance criteria

- One criterion checks one outcome; a requirement usually needs one for the normal case and one for each failure.
- Given: the starting state, concrete enough to set up. When: one action or event. Then: what can be observed.
- No "should work correctly", no "as expected": name what is seen.
- Use real values at the edges: 0 items, 1 item, the maximum, a name of 60 characters, the longest translation.

## Words to avoid, and what to write instead

| Avoid | Because | Write |
|---|---|---|
| fast, quickly, responsive | No measure | A time, a device, a condition |
| user-friendly, intuitive, simple | Not testable | The behaviour that makes it so |
| etc., and so on, such as (in a requirement) | The list is open | The full list, or a reference to where it is kept |
| if needed, where appropriate | Who decides? | The condition |
| support, handle, manage | Says nothing observable | What the system shows or does |
| should (when it is mandatory) | Ambiguous force | shall for mandatory, should only for recommended |
| the user shall | Tests the person | What the system does in response |

## What specs most often leave out

Limits (length, count, size) · what happens at the limit · timeouts · concurrent edits by two people · permissions and the read-only view · first use and the empty state · returning after an interruption · the state after an error (what is kept, what is lost) · time zones and dates across midnight · the text of every message. Each becomes a requirement or a `[TO CONFIRM]` question; none is filled in by guessing.