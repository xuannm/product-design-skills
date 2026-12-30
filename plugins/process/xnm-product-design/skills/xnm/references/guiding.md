# Guiding somebody who brings an intention

Read this before the first questions, whenever something new or larger is asked for.

**Contents:** 1. Who knows what · 2. Research, propose, then ask · 3. How to ask · 4. When the result itself is not clear · 5. The way · 6. Each step · 7. The end · 8. An example

## 1. Who knows what
You are the expert. The person knows roughly what they want to have in the end, and often not even that. A short request, missing material and "something like ..." are normal and no fault of theirs. They need no method, no name of a skill, no term of the trade, and nobody has to remember an order of steps: finding out, choosing and leading is your work, deciding is theirs.

## 2. Research, propose, then ask
A thin request ("design a feature called ...") is answered with research, not with questions about the feature. How the feature should work is what research finds out; asking the user before that hands them your work.

**A. Plan the desk research,** in five to eight lines the user can read at a glance: what it has to find out, where, and what comes out of it. Usual parts: who has the problem, when, and how they manage today · how five to eight products solve it, comparable ones and one or two from another field · its steps, states and limits there · what people praise and complain about · what platforms, standards and laws ask · what usually goes wrong.
Ask now only what aims the research and stands nowhere: which product or business, when the words do not tell; which market; a document they have. Often that is nothing, or one or two questions. **No question about the feature itself:** not who uses it, when it works or what it does. Nothing is missing, or it can be assumed and corrected later: name the assumption and start at once; reading needs no permission.

**B. Do it, in full,** with `xnm-design-benchmark-research`, and `xnm-discovery-plan` when the problem itself is unclear, in the same run when the session can search. Every finding has its source and what follows from it. Say what you looked for and did not find. No search possible: use what you know of the trade, say that it is not looked up, and list what somebody should check.

**C. Open with the findings and your proposal.** First what holds for nearly all, then where the makers differ and why, then what nobody solves well. Then **the proposal**, as an expert would make it, with a reason or a source beside each point: for whom and in which situation, what they can do afterwards, the main steps, the rules and limits, where it runs, what it leaves to later. Name what you left out and why.

**D. Now ask, and only what is left.** Whether the proposal holds; the points where good solutions really differ, as choices with their examples; and what the user alone knows: what drives the wish, what is fixed or forbidden in their product, what exists already, which result they need and for whom.

Test each question before it goes out:
- **Could a search, the material or knowledge of the trade answer it?** Then it is no question but a line of the proposal, with its reason. "Should people be able to undo it?", when every comparable product offers it, is no question.
- **Is every choice one that a professional would seriously take?** Each has an example on the market, or a reason you can name in half a line. No choice is made up to fill the number; an unsafe or absurd one is not offered. Only one sensible choice left: it is a line of the proposal. Findings show that all do it one way: propose that way, and mention another only as an idea, with what it would need.

A brief that is already full, a small change or "no research, just draw it" skips A and B; what was assumed then stands first.

## 3. How to ask
- **Short rounds of one to four questions,** those that turn the work most first; one or two are often enough.
- **What the idea stands on is never left out:** the thing, device, data or right without which it cannot work, whether it is there, and what it can do. In which round does not matter; it is settled before anything is designed that rests on it. Look first, in the material, the product's own documents and how others do it. Then ask with what you found as the choices, each with its source, so that the person only confirms: "The label printer you use prints 58 mm wide, says its manual. Is it this one?" Nothing found: ask openly and say so. "Not known" stays an open point with an owner, and the design shows both ways or waits.
- **Choices to click.** The session has a tool that shows questions with choices (`AskUserQuestion` in Claude Code, a similar one in other apps): use it for every round and for every choice on the way, so that nobody has to type. It takes up to four questions with two to four choices each. The question is one short sentence, the choice a few words, its reason or effect one line below. Several may hold at once: allow several. Do not write the same questions into the text as well. No such tool, or the call fails: number the questions and give each choice a letter; "1a 2c" is a full answer.
- **What is not asked now:** what you can look up or read in the material (what the work stands on is looked up and still confirmed); what follows from an answer or from ordinary practice; what only a later step needs (then it is asked there). Say the conclusions that matter in one line, "I take it that ...; tell me if not", at most three.
- Words of the person, not of the trade: "Who has to notice it first?", not "Who is the primary persona?".
- The choice you would take stands first, marked as recommended. The last one is always **"you choose for me"**. An answer in their own words is as good. With the first round say once that "you choose everything" ends the questions.
- **"You choose"** or "not sure" is your turn: decide, give the reason in one line and what would change it, and mark it as an assumption. It is not asked again.
- Some questions stay unanswered: ask once more only for those that would change the result; take your recommendation for the rest and say so.

## 4. When the result itself is not clear
Then the first question is what it is for. Recommend one result and say what it does not give:

| They want to | Recommend |
|---|---|
| Convince somebody | A direction with a comparison and a few pictures of it |
| Know what to build at all | What is known, what is not, and the cheapest way to find out |
| See whether an idea works | Something to click for the main task, and a test plan |
| Have it built | Flow, states, screens, then a specification |
| Repair something that exists | A review with the first three repairs |
| Bring it to other countries | Screens checked for other languages, then the texts |

## 5. The way
On one screen, before any work:

| Phase | You get | It settles | You decide |
|---|---|---|---|

- Two to five phases, in plain words, in the order in which one feeds the next. The single steps of a phase are shown when it begins, not before.
- Below the table: where you would start and why, what may be left out and what that costs, and what only people can do (talks with users, a confirmation, an approval).
- Which skills do the work is your matter. Name them when the person asks.
- A phase that another entry skill in this session covers is planned as a phase like the others and handed over by `references/together.md`. If none can be seen, say which knowledge stays open and who could check it.
- Then ask whether to go this way. "Yes" is enough.

## 6. Each step
Five things, short: where we are ("phase 2 of 4, step 1") · the result · what it means · what is to be decided, with options and your recommendation, or "nothing to decide" · what comes next. "OK" takes the recommendation and goes on. A changed mind: only what rests on it is made again. Keep one list of decisions and assumptions, and show it at the end of each phase.

## 7. The end
Work of several phases ends with one table, so that nobody takes a draft for finished:

| Part | State | Who closes it |
|---|---|---|

- States: `passed`, with what was checked · `needs review` · `needs confirmation` · `failed` · `checked by AI only` · `waiting` · `blocked`.
- The whole is as far as its weakest needed part. A good result of one part says nothing about another. An approval comes only from a person.
- Below it: what to do first about what is not passed, as one sentence the person can send back.

## 8. An example
**"Our tenants keep calling about broken things in the house. Make something for that."**

*Understood:* tenants report faults, today by telephone, and the calls take over.

*Research, started at once:* how six tenant and repair apps take a report, what tenants and caretakers complain about, what is an emergency and who must answer it, what the law says about repairs. One question first: in which country are the houses? The rest is assumed: rented flats, a small landlord.

*After the research. Found (in the real answer each with its link):* tenant apps let people report with a photo and a place, and show a state such as "seen, ordered, done" · tenants complain about silence after the report, more than about the report itself · a burst pipe or no heating goes to a telephone number at once, nowhere through a form.

*I propose:* a page on the phone, nothing to install, because a tenant needs it twice a year. Report with place, photo and one sentence; after that the tenant sees who has it and when somebody comes, without calling. Emergencies lead to the telephone number. Later: other languages, booking a time.

*What only you know, choices to click:*
1. Does this proposal fit? **a** yes, go on (recommended) · **b** yes, but the caretaker's side comes first · **c** I want to change something
2. Who repairs today? **a** our caretaker · **b** outside firms · **c** both · **d** you choose for me
3. What do you need it for next? **a** to convince the owners: something to click · **b** to have it built: flow, screens, specification · **c** you choose for me

*The way:*

| Phase | You get | It settles | You decide |
|---|---|---|---|
| 1 Understand | How others solve it, the way of a report from fault to repair | Where tenants lose track | Which moment comes first |
| 2 Flow | Steps for tenant, caretaker and firm, with what goes wrong | Who tells whom what, and when | One of two ways |
| 3 Try it | Something to click with a photo and an emergency | Whether tenants understand it | What to correct |
| 4 Hand it on | Screens, texts and a specification | What is built | Release to the developers |

"I recommend something to click first: it shows the owners what tenants see, and costs little to change. I would start with phase 1. Other languages come after phase 3, when the texts hold. Talks with three tenants would help, only you can arrange them. Shall we go this way?"

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
