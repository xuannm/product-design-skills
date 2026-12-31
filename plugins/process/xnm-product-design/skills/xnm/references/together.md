# Working with other installed libraries

Read this when a part of the request belongs to another entry skill, when a handover arrives from one, or when results of several skills become one answer. It names no library: what is there is seen each time, and any library that keeps to this page fits in.

## 1. See what is there
- An **entry skill** is a skill that can be loaded in this session and whose description begins with "Start here". It speaks for the skills that came with it. Look at them once, at the start of a job with several parts.
- Its description says what it owns and what not. That decides, not its name, a list in a file, or what another chat had.
- **What cannot be seen is not spoken of.** Do not name, hint at, count or offer a library that is not there, unless the text of this skill names it. Say which knowledge stays open and who could check it: "the rules of this field were not checked; ask a specialist".
- Asked which libraries there are: name those that can be seen in this session, and nothing beyond.
- Nothing visible fits: do the whole job here as far as it honestly goes. No library needs another one.

## 2. Divide the work
| The part | Its owner |
| --- | --- |
| Knowledge of one field, and what is right or allowed there | the entry skill whose description covers that field |
| Languages, translation, markets | the entry skill whose description covers them |
| General method: research, flows, screens, review, specification | the entry skill for general design |
| No visible owner | whoever took the request does what it can and names the rest as open |

- **One lead.** The entry skill that took the request leads: it divides, collects and answers. When the whole request belongs to another one, pass all of it on once; that one leads from then on.
- **One owner for each part**, and each part is made once.
- **One step out and back.** Who receives a part does it, or gives it back as `blocked` or `left out` with the reason. It passes nothing on and sends nothing back to be routed again. If it finds work for a third owner, it says so under `open`, and the lead hands that out.
- Parts that need nothing from each other can run side by side. A part that needs another one's result waits for it.
- Handing over inside the conversation needs no question to the user. Writing, sending or publishing outside it does, as always.

## 3. Hand over
Give the receiver everything it would otherwise have to ask or guess. In one conversation keep this in mind and load the skill; make a file only when the work goes to another chat, person or tool.

```json
{"contract": "handoff/1", "id": "H1", "goal": "Guests can pay without an account",
 "requirements": [{"id": "REQ-004", "text": "A failed payment says that nothing was booked", "version": "2", "source": "M1"}],
 "parts": [{"id": "P1", "want": "The three error texts in German and French", "kind": "texts", "requirements": ["REQ-004@2"], "owner": "language"}],
 "context": [{"part": "P1", "place": "Message above the button Pay, phone", "state": "The bank refused; the basket is kept", "reader": "Somebody who fears to pay twice",
   "time_to_read": "about three seconds", "space": "two lines of 38 characters", "must_stay": "The amount and that nothing was booked"}],
 "material": [{"id": "M1", "what": "Error texts", "version": "v2, 3 May", "where": "errors.csv"}],
 "facts": [{"text": "The payment is not booked when this appears", "kind": "given", "source": "M1, row 4"}],
 "limits": ["The button label stays"], "language": "en", "depth": "deep"}
```

- `kind` of a fact: `given`, `observed`, `assumed` or `open`. An assumption never becomes a fact on the way.
- **Requirements keep their ID, their words and their version** through every step. A receiver changes none of them; a better wording or a new one is a proposal under `open`. No IDs yet: the lead gives them before the first handover (`REQ-001`, …), and they stay.
- **Texts take their situation along:** `context` says for each part with texts where they stand, in which state they appear, who reads them and what that person is doing at that moment, how long they may look, how much room there is, and what must not change. A field of knowledge adds what its own owner names, such as rank or a rule. What nobody knows is written as "not known".
- `needs`: the parts whose results a part takes. It shows later what a change reaches.
- `limits`: what the user ruled out or fixed. They hold for every receiver.
- A part whose owner has a file format of its own, such as a request for translation, uses that format. The file then stands under `material`.
- Only what the part needs goes along. Personal data, passwords and confidential names stay where they are.

## 4. Give back
```json
{"contract": "handoff-result/1", "for": "H1",
 "parts": [{"id": "P1", "outcome": "partial", "reason": "French has no approved terms", "result": "errors-de.csv", "requirements": ["REQ-004@2"], "checked_by": "AI", "confirm_by": "a native reader"}],
 "tests": [{"id": "T-011", "requirements": ["REQ-004@2"], "check": "Refuse a payment: the message says that nothing was booked", "state": "not run"}],
 "findings": [{"id": "P1-1", "code": "", "level": "Major", "where": "PAY-030, message", "problem": "Says 'booked'",
   "evidence": "errors.csv, row 4", "fix": "Say 'not booked'", "confidence": "Measured", "verification": "Confirmed"}],
 "open": [{"question": "Which French term for 'guest'?", "who": "market lead"}],
 "not_checked": [{"text": "Whether the texts fit the message on a phone", "required": true, "part": "P1", "who": "design"},
   {"text": "How it reads in a dark theme", "required": false}]}
```

- `outcome`: `done`, `partial`, `blocked` or `left out`. All but `done` need a reason. Every part asked for gets one.
- The ID of a finding begins with the ID of its part, so that no two are alike. `level` is Critical, Major, Minor or Best practice.
- **Every test names the requirement it proves,** and says what is checked. `join` lists requirements without a test.
- **Nobody overwrites the conclusion of another owner.** Who sees it differently writes a finding of their own that names the other under `contradicts`. Level, words and state of the other one stay.
- `confirm_by`: the person or role whose yes is needed. `checked`: what was done to call it passed.
- `checked_by`: `AI` when only an assistant, a model or a script looked, otherwise the person or role; a list when both did. **A part passes only with a person here.** Left out, empty or "unknown", it does not pass.
- `not_checked`: `text`, `required` (true or false), and if known `part` and `who`. **Required** is what the goal, a requirement, a rule of the field or the safety of people needs; it holds up its part, or the whole when it names none. **Optional** is shown and holds nothing up. Only what is marked `false` is optional: a plain text, as in older files, counts as required.
- `decisions` hold only what a person decided: `text`, `by`, `when`, `where_said`.

## 5. Make one answer
1. **Nothing gets lost.** Each part asked for is answered, or named as not done with its reason. Each finding is in the answer, alone or joined with its twin.
2. **The same problem stands once,** with all codes, evidence and sources, and the highest level. If two owners judged different conditions (another state, market or group), both stay, each with its condition.
3. **A contradiction is shown.** For the rules of a field its owner's word counts; for the wording of a language that owner's. What both may judge and see differently goes to a person, with both reasons.
4. **Nothing gets better by joining.** The whole is as far as its weakest needed part. A check of one owner says nothing about the subject of another. An approval comes only from a person.
5. **One voice:** the user's language and form, the result first, one list of what is open with who can answer, one next step.
6. **No names in what goes out.** Files, pages, designs, tickets and commit messages that other people read name no skill and no library, except when the user asks for it.

**When a requirement changes:** the lead gives it the next version, finds everything that rests on it (parts, the parts that need those, tests, findings, decisions), says so before anything is made again, and hands out only that. The rest stays as it is.

**When an owner is not there:** the work goes on. Its parts stand in the table as `left out` with what was therefore not made or not checked, in plain words and by part 1, never as passed.

Where Python can be run: `python scripts/together.py check <file>` tests a handover or a result, and `python scripts/together.py join <handover> <result> ...` joins results, counts that nothing was lost, and lists what does not fit, among it a requirement that was reworded, is out of date or has no part. `--report` prints one table with the state of every part and who closes it. `impact <handover> <result> ... --changed REQ-004` lists what a change reaches. Two findings are joined when one names the other under `same_as`; that they are the same is your judgement, not the script's.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
