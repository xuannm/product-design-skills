# The life of a topic

Read this when a topic is to be led to its released documents and looked after from there, when somebody comes back to it with comments or feedback, or when issues in designs or released documents have to be corrected. The user calls one entry and answers; the skills are loaded from here. The method stays in them.

**Contents:** The way · One topic, one card · The loop with comments · To align · Feedback and the next version · After the release · Coming back

## The way
| Part | What happens | Runs | The user |
|---|---|---|---|
| 1 Ground | A rough wish and its surroundings become a brief, research and a strategy | `journey.md`, stages 1 to 3 | answers the forms, comments on the strategy, decides |
| 2 Demo | The main path as screens in the design file, then as a prototype | `journey.md`, stages 4 and 5 for the main path; `xnm-figma-production`; the loop below | comments until it is right |
| 3 Align | The people concerned see it and decide | "To align" | presents, brings back what was said |
| 4 Next version | Feedback is sorted, answered and worked in; again from part 2 or 3 | "Feedback and the next version" | decides what is taken in |
| 5 Documents | All screens and states, then the official documents | WF-13, WF-05, `official-documents.md` of `xnm-spec-writer` | releases them |
| 6 Languages | The texts go out and come back, the screens are tried with them | `localization.md` of `xnm` | has them confirmed by people who speak the language |
| 7 Corrections | A fault is mended in the released documents, and everybody sees where | "After the release" | releases the correction |

Parts that exist are taken over, and a part nobody needs is left out and named. Work that belongs whole to one field: its own entry skill leads, with its own stages, and this page gives the parts it does not have.

**Strategy before screens.** The strategy is a page that can be commented on: the problem and for whom, how others solve it, two or three ways with what each gives up, the one advised, what is left out, what has to be true technically. It changes when the demo shows that it was wrong; say so then, do not bend the screens around it.

## One topic, one card
The card of `session.md`, with its tables for versions and feedback. Begin it when the brief holds, and bring it up to date at the end of each part without being asked: this work always goes on another day. It lives where the user keeps the topic: a file, or a page in the design file when they named one. Say in one line where it is.

## The loop with comments
1. Show the version and say what it is meant to answer. One question at most.
2. Comments come in the talk, in the design file, or on a picture. In the file: read the open ones without being asked, tell the new ones from the old and find what stands at each pin (`review-deck.md` of `xnm-figma-production`), and name how many there are; a comment nobody can place is asked about.
3. Give each comment a line: **done** · **done another way**, with the reason · **advised against**, with what it would cost; the user decides · **question**. Never leave one out in silence.
4. Change only what the comment reaches (`changing.md` of `xnm-figma-production`). The same fault elsewhere in this topic: mend it too and say so.
5. Show it again with the lines. Resolve a comment in the file, or answer there, only when the user wants it.
6. The third round on the same place: the disagreement is about the strategy or the need, not about the screen. Say that, and go back one part.

An earlier version is kept before a larger change, under its number.

## To align
What the people concerned need in order to decide, not everything that was made: the decision asked for · the problem and how we know · the strategy and what it gives up · the demo, main path first · what it asks of engineering, with the questions · risks and what is not known · what happens after a yes. Six to eight pages and the prototype: `journey.md`, "the deck", and `xnm-findings-presentation`. Engineers, management and customers look for different things: one page of each kind, not three decks. Prepare the five questions most likely to come, with honest answers.

## Feedback and the next version
1. **Write down what was said,** by whom, in their words, in the table of the card. Notes of a meeting and chat count; what nobody wrote down is asked for.
2. **Sort it:** a fact that was not known · a limit (technology, law, time) · a wish · a taste · a question. Two people who want opposite things stand side by side with the one who decides.
3. **Answer each:** taken in, in part, not, or to be found out, with the reason in a sentence that can be sent. A limit that kills the way goes back to the strategy.
4. **The user decides,** then the next version is made, only where the decisions reach.
5. **Hand over with a list of what changed** and why, and who asked for it: the next meeting begins there.

The version number goes up when something is shown outside the team: V1, V2. Rounds between are V1.1, V1.2.

## After the release
A released document is not changed in silence. Issues in a design that is not released yet go the same way, without the new number and the marks of step 3, unless they are wanted.
1. **Look at the issue:** is it there, is it the design, the document or the software, what else has the same fault? Not the design: back with the reason. What is affected: WF-10.
2. **Mend** the screens and the documents together; IDs stay.
3. **Show the place:** the change log by `xnm-design-change-log`, marks on the frames and before beside after by `xnm-design-release-notes`, small corrections too. A reader sees without searching what changed, why, and what they have to do.
4. **A new number, a new date, a line in the history.** Who has the old version is told. Released is said by the person who may.
5. **Languages:** a changed text is open again in every language.

**A list of issues,** from a review, a test or a tracker: first one table with an ID, place, what is seen, whose it is (design, document, software, requirement), what lies behind it, and state. Doubles become one with all their sources. Correct by cause and not row by row: one wrong part may be ten rows. Worst first; agree on the order before the first change. Each row ends as corrected, not an issue (why), not ours (whose), or open (what it waits for), and the numbers add up to the number that came in.

Several small issues go into one correction; one that misleads people or stops the building goes out alone, today.

## Coming back
With the card: "Resume" in `session.md`. Without it: read what there is (the file and its comments, documents, notes), make the card from it, and say in three lines what stands, what was guessed and what comes next. Ask only for what none of it says. Then go on; no part begins anew because the talk is new.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
