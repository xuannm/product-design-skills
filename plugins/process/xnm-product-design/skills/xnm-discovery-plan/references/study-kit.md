# The study kit: every file a study needs, from one description

Read with `xnm-discovery-plan` when somebody wants to run a study and needs the material: "prepare the interviews", "make the files", "write the consent form and the invitations". The result is a folder of Word and Excel files that share their IDs, so that the analysis can join them.

| File | For |
|---|---|
| `1-plan.docx` | The team: decision, research questions, which question asks what, method and its limits, participants, screener, sessions, roles, last checks |
| `2-guide.docx` | Whoever leads: opening, topics with probes, tasks with their rules, close |
| `3-messages.docx` | Participants: invitation, confirmation, reminder, thanks, "not this time" |
| `4-consent.docx` | Participants: information and a separate choice for taking part, recording, quoting, observers, an AI service |
| `5-task-cards.docx` | Participants, only with tasks: one card a page, without the rule for success |
| `6-observers.docx` | Colleagues who watch: what to do, what not, a sheet for notes |
| `study-book.xlsx` | The team: participants as codes, sessions, notes, coverage, questions, a few lines after each session |
| `contacts-keep-apart/contacts.xlsx` | The one place that joins codes and names. Kept elsewhere, seen by as few as possible |

## Steps
1. **Take what is there.** Goal, plan, guide, earlier studies. A study that has no decision or no research question yet: steps 1 to 5 of the skill first, on one page.
2. **Ask once, in one message,** only for what changes the material and cannot be assumed: who decides what and by when; whom to ask; how it takes place and how long; what is recorded; and for the consent form: who is responsible and can be written to, how long data is kept and where, which services handle it, and whether an AI service will. Offer a suggestion for each. No answer: go on and leave the place open.
3. **Write the content** with the skill that holds the method: questions and screener with `xnm-user-interviews`, tasks with `xnm-usability-test-plan`, a visit on site with its `contextual-inquiry.md`. Check it with `plan-check.md`: does every research question have something that asks it, and does each question serve one?
4. **Describe the study** in `study.json`. `python scripts/study_kit.py example` prints a pattern with every field.
   - IDs: `Q1` research question, `I1` interview question, `T1` task, `S1` screener, `A` group. The script gives participants `P01`, sessions `SES-01`, evidence `EV-001`. They stay the same to the end of the study. A second study in the same project counts on, since two people with one code would be counted as one: `"id": "ST-02"`, `"first_participant": 7`, `"first_evidence": 201`.
   - `topic_for_people` is what participants read. It names the subject in their words and gives away neither the suspicion nor the answer hoped for.
   - What nobody said stays empty. The script writes "[to fill: …]" in yellow. An address, an amount, a date for deletion or a legal ground is **never** filled in from what seems likely.
5. **Language.** Participants read their own. `python scripts/study_kit.py labels` prints every fixed text; translate them, keep the parts in braces, put them under `labels`. The consent form and the messages are read by somebody who speaks the language before they go out.
6. **Make it:** `python scripts/study_kit.py make study.json <new folder>`. It writes into a new folder only and lists what is still open.
7. **Hand over** in a few lines: the folder, what is open and who can fill it, what was assumed, and what comes next: legal check, pilot, first invitation.

Without Python: give the texts of the files one after another, as tables to paste, with the same IDs, and say that no files were made. A survey, a diary or a card sort has other material; plan, messages, consent and participants can still be used.

## The consent form
**It is a draft and no legal advice.** Its first line says that nobody has checked it. Only a person deletes that line, after a lawyer or the data protection officer has read the form for the countries concerned. Never call it "compliant".

- Read before the session, not at its beginning; explained again at the start in two sentences; asked again at the end, since only then people know what they said.
- Each choice by itself. Somebody may take part and refuse the recording: then notes only. A refusal of observers or of the AI service is entered in the study book and kept to.
- Other ways to agree: read aloud with a spoken yes that is recorded, large print, a helper of their choice. What to prepare for whom: `including-people.md`.
- Minors, and people who cannot decide alone, need a form of their own and the agreement of a parent or guardian. Employees whose boss invites them can hardly refuse: say to both sides that the boss does not learn who took part or said no.
- Somebody withdraws: status "withdrawn" in the study book, then recording, transcript, notes and contact are deleted. The code is not used again. Quotations already taken into a repository or a report: what happens to them stands in the form, and is done (REPO-02 of `xnm-research-repository`).
- The incentive is paid also to those who stop early. It is told as an amount in the invitation, not as a surprise.

## During and after
`python scripts/study_kit.py status study-book.xlsx` shows after each session who has spoken about what, what is thin, and what does not join. What to do with it: `during-the-study.md` in the references of `xnm-user-interviews`. Preparing recordings: `transcripts.md` in the references of `xnm-qualitative-analysis`. The notes sheet, saved as CSV, is an evidence register for that skill. Where the project keeps its research, `research_book.py check study-book.xlsx` (scripts of `xnm-research-repository`) reads the notes as evidence, with the study as their source, and leaves the other sheets alone; an insight names their `EV-` IDs.

**Sources:** what participants are told, separate records, withdrawal, other ways to agree: GOV.UK Service Manual, "Getting informed consent for user research" and "Managing user research data and participant privacy". What observers do and leave: Susan Farrell, "Observer Guidelines for Usability Research", Nielsen Norman Group (2016). The files and IDs are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
