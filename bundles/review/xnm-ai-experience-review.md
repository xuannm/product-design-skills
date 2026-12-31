# xnm-ai-experience-review

> Design or review the experience of an AI feature: assistant, generated content, an agent that acts, automatic work that people approve or take over. Use from the first idea to the live product. Not for guesses and personalisation without a model that writes or acts (xnm-interaction-flow-design) or copy alone (xnm-writing-review); for legal transparency duties add the legal pack.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# AI Experience Review

Use when a product talks, generates or acts through an AI model. Such features fail differently from ordinary interfaces: the output varies, can be wrong with confidence, and may take actions. Design and review look at the same things: how it sets expectations, keeps the person in control and recovers from failure.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Design or review?
| The user has | Read | Result |
|---|---|---|
| an idea, a goal, "add AI to this" | `references/design-start.md` | the job, the form, behaviour by examples |
| something that acts, takes many steps, runs in the background or starts by itself | also `references/agents.md` | mode for each action, one task from start to end, states |
| people who approve, watch or take over | also `references/oversight.md` | where they stand, what they see, the handover |
| a design, prototype, transcript or live product to judge | the process and checks below; for a proposed fix, the page above that fits | findings |

One question ("should it ask before sending?") gets its answer from the one page, without the rest. A design is held against the checks before it is handed over; what engineering has not confirmed stays an open question. It reads mail, files or data about people: the privacy pack too, where it is there.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-ai-experience-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `review`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- Designs, a prototype, the live product, or conversation transcripts (with personal data removed).
- What the feature is for, what it can and cannot do, which actions it may take and with what permissions.
- The system's known limits: sources it uses, how fresh they are, what it remembers.

## Process of a review
1. State the feature's job and its limits in two sentences. If the team cannot, that is the first finding.
2. Walk the main tasks, then the awkward ones: an out-of-scope request, an ambiguous one, a wrong answer, a refusal, a slow or failed response, an action the person did not intend.
3. Apply the checks; quote the screen or the transcript turn as evidence.
4. For agents, list every action the system can take, its reach, and whether it can be undone.

## Checks
### Expectations and entry
| Code | Check | Level |
|---|---|---|
| AIX-01 | The feature says what it is for and gives example requests; the person knows they are dealing with an AI | M |
| AIX-02 | Limits are stated where they matter: scope, freshness of knowledge, what it cannot do | M |
| AIX-03 | The empty state invites a first request; a blank box alone is not enough | m |
| AIX-04 | AI is used where it helps the task, not as a detour around a simpler control | m |

### Input
| Code | Check | Level |
|---|---|---|
| AIX-05 | Long or structured input is supported: editing, attachments, re-use of a previous prompt | m |
| AIX-06 | An ambiguous request leads to a clarifying question or stated assumptions, not a silent guess | M |
| AIX-07 | Context the system uses (page, selection, files, history) is visible and can be removed | M |

### Output
| Code | Check | Level |
|---|---|---|
| AIX-08 | Progress is shown while generating; the person can stop it | M |
| AIX-09 | Output is easy to scan, copy, edit, regenerate and compare with the previous version | m |
| AIX-10 | Sources are shown for factual claims where the system has them, and lead to the passage | M |
| AIX-11 | Uncertainty is expressed in words the person can act on; no false precision, no human-like claims of feeling or certainty | M |
| AIX-12 | Generated content is marked as such where it will be shared or published | M |

### Errors and limits
| Code | Check | Level |
|---|---|---|
| AIX-13 | A wrong answer can be reported and corrected in place; the correction is used | M |
| AIX-14 | A refusal says what it cannot do and offers a route; it does not lecture | m |
| AIX-15 | Failure, timeout and rate limits have their own states and keep the person's input | M |
| AIX-16 | For high-stakes topics the design points to a qualified human or source and does not present output as advice | C |

### Actions (agents)
| Code | Check | Level |
|---|---|---|
| AIX-17 | Before an action that sends, pays, deletes, publishes or changes settings, the system shows exactly what it will do and waits for a yes, or acts inside a rule the person has set for this kind of act, with a limit, and reports it | C |
| AIX-18 | Permissions are granted per scope and can be revoked; the default is the narrowest | C |
| AIX-19 | A running task shows its steps, can be paused or stopped, and reports the real result, including partial failure | M |
| AIX-20 | Actions can be undone where the system allows; where not, the person is told before | C |
| AIX-21 | Instructions found inside content (a page, a file, an email) are never followed as if the person gave them; the design shows where an instruction came from | C |
| AIX-26 | How much is done without asking is settled for each kind of action by what a mistake costs and whether it can be undone; it can be seen and changed, and never grows by itself | C |
| AIX-27 | A request for approval shows the act itself, what is unusual and the way back, and lets the person change it or ask for another way; requests are few enough to be read, and a yes holds only for what was shown | M |
| AIX-28 | Work in the background is found again in one place, says when it needs the person, and has a settled safe end when nobody answers; silence is never a yes | C |
| AIX-29 | What starts by itself has a trigger in plain words, limits for number, money and time, and one switch that stops it all | C |
| AIX-30 | When a person takes over, they get what was wanted, done, promised and is open; the other side need not repeat it; it is clear who acts | M |

### Memory, privacy and trust
| Code | Check | Level |
|---|---|---|
| AIX-22 | What is remembered is visible, editable and can be switched off | M |
| AIX-23 | The person is told whether their content is used to improve the system and can choose | M |
| AIX-24 | A route to a human exists where the product offers support | M |
| AIX-25 | The persona does not encourage dependence, flattery or emotional pressure; extra care where users may be young or vulnerable | M |

Guesses that show, suggest or act without writing text ("for you", next action, automatic): `adaptive.md` in the references of `xnm-interaction-flow-design`. Judge the rate of wrong guesses together with what one wrong guess does.

## Rules
- Every finding has a code, a location, evidence and a level (C blocks or harms, M makes it hard, m is minor).
- Nothing is invented: every finding rests on something observed in the material.
- Nothing is changed in a file without approval.
- Judge the design, not the model: an occasional wrong answer is expected; having no way to notice and recover is the finding.
- Do not run tests that put real data or real actions at risk; use test accounts.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Blaming the model | "The assistant gave a wrong answer." | "A wrong answer cannot be reported or corrected, and no source is shown to check it (AIX-10, AIX-13)." |
| Action | "It does things by itself." | "'Cancel my order' is executed with no summary of which order and no confirmation (AIX-17)." |
| Expectation | "Users don't know what to ask." | "The entry is an empty box labelled 'Ask anything'; no scope, no examples (AIX-01, AIX-03)." |
| Injected instruction | "Security issue." | "A line inside an attached file was carried out as if the user had asked (AIX-21)." |
| Fix | "Make it smarter." | "Before sending, show the recipients and the text, and wait for a yes." |

## Output
```
# AI experience review – <scope> – <date>
Source · What was checked · What could not be judged
Summary: C · M · m
## Top issues
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## What works (keep)
## To verify
```
Add for agents: a table of actions (action, reach, confirmation, undo).

For a design, instead: decision and reasons first, then what the section "Hand over" of each page used names, open questions with owner, and what the checks still find. An idea of a sentence or two gets the job, the table of actions and one task from start to end, no more.

---

## File: `references/agents.md`

# Designing an agent and work that runs by itself

Read when the feature takes several steps, uses tools, or starts without being asked. Before it: `design-start.md`. Who approves and takes over: `oversight.md`. Schedules, job lists and logs of any kind: `scheduled-work.md` in the references of `xnm-interaction-flow-design`; guesses and habits: its `adaptive.md`.

**Contents:** How much by itself · More or less later · One task from start to end · Running in the background · Starting by itself · Several agents · Example · Hand over · Sources

## How much by itself
How much an agent *may* do is a design decision, apart from what it *can* do (*Sources* 1). **Never one level for the whole agent: one for each kind of action.** List every action it can take, then:

| Mode | The agent | The person |
|---|---|---|
| **not at all** | does not offer it, says who can | does it |
| **prepares** | drafts, fills in, compares | does the act with their own hand |
| **asks** | shows the exact act, waits | says yes, changes, refuses |
| **by rule** | acts inside a rule the person has set, reports | set the rule, sees it, takes it back |
| **quietly** | acts, writes it in the history | may look |

| The act | At most |
|---|---|
| only reads what the person may see anyway | quietly |
| changes something of the person's own, fully undone in one step | quietly or by rule |
| others see it, or undoing leaves traces | asks; by rule once it has proved itself |
| money, promises, messages outside, deletion for good, access | asks; by rule only once it has proved itself, with a limit: amount, recipients, number, end date |
| rights, health, safety or livelihood of people | prepares or asks, and somebody who is qualified and answers for it decides; no standing rule |
| effect or way back not known | as the heavier row |

The heaviest feature of an act decides, not the average. What touches others or cannot be undone starts with asking, until its mistakes have been counted in this product. Many small acts add up: a limit for the sum, too. Reading is not harmless when what was read can go out: an agent that reads private things *and* content from strangers asks before it sends anything whose text or recipient it chose itself. A fixed text to an address already on file may go by rule. What the ordinary system sends or works out by fixed rules is no act of the agent, and often the better way.

**Several people:** in a firm "the person" is more than one. Name for each action who sets the rule, who says yes, who is affected and can object, and who answers for it. Staff see the rules that others set for them.

## More or less later
- More freedom is offered for one kind of action, on evidence the person can see ("You sent the last 20 reminders unchanged. Send this kind by itself?"), and is switched on by them. Refusing is final for a while. Never by itself, never for everything at once.
- It falls back to asking by itself after a mistake, and when model, tool, source or recipient is new. The person is told.
- One place shows all rules in sentences: what, where, up to which limit, since when, until when, last used, off.

## One task from start to end
| Moment | The person must be able to | Often forgotten |
|---|---|---|
| **Hand over** | say goal, limits, what "done" is, what must not be touched | The agent says back what it understood, only where it can be misread |
| **Plan** | see the steps, change and remove one, see where it will ask | Short task: no plan, just begin. A plausible plan is believed too easily (3): mark assumptions and the steps that count |
| **Run** | see in one look: doing what, how far, anything needed; the detail on request | Names of tools instead of what is done; a bar that invents progress |
| **Steer** | add or correct without starting anew | What was already done stays, is redone, or is undone: say which |
| **Needs you** | see the one question, why, what it holds up | The other parts go on meanwhile |
| **Pause, stop** | reach it at any time | Say when it takes hold (at once, after this step) and what has already happened outside |
| **Take the wheel** | do a step by hand and give it back | Only one steers at a time; the agent looks anew before it goes on |
| **End** | see the result, then done / not done / not sure, what to check, what can be undone until when | "Done" although three of forty failed |
| **Later** | find it, see what was done on whose word, repeat, turn it into a rule | |

States to design: understood · planned · running · needs you · paused · stopping · stopped, partly done · done · done with gaps · failed · **outcome not known** (sent, no answer: look first, never simply repeat) · expired.

## Running in the background
- **A home.** Every running and ended task is found in one place, also from another device, with those that need the person first.
- **Tell little.** Only: needs you, done, failed, limit near. Several at once are bundled. Progress is there to look up, not sent. How: `xnm-notification-design`.
- **No answer.** For each question settle beforehand: how long it waits, who else is asked, what then. **Silence is never a yes.** The safe end is waiting or stopping with everything kept.
- **Old by now.** After a wait, what the act rests on (price, stock, date, text, rights) is checked again just before the act. Changed: ask anew.
- **Coming back** after hours: three lines first (what was wanted, where it stands, what is needed), then the history.

## Starting by itself
| Settle | |
|---|---|
| Trigger | in words the person recognises, with an example that starts it and one that does not |
| Limits | per run and per day: number, money, time. Reached: stops and says so |
| Twice, in a circle | the same event twice acts once; its own results do not start it again |
| Trial | first some days of "would have done this", judged by the person, then live |
| Emergency | one switch stops all runs, for the person and for whoever runs the service |
| Owner | left the firm, lost the right: it pauses and somebody is told |

## Several agents
The person deals with **one** counterpart who answers for the whole. Others are shown where it matters whose right, source or cost it is. Two that contradict each other are shown as a disagreement, not smoothed over. A yes given to one does not hold for another.

## Example (invented)
An agent that looks after the meeting rooms of a language school.

| Action | Undone? | Who is touched | Mode | Limit, rule | When unsure |
|---|---|---|---|---|---|
| read calendars | – | nobody | quietly | rooms only, no private entries | – |
| move a class to a larger room, same time | one step | teacher, students | asks, later by rule | same building, a day ahead or more | asks the office |
| order extra chairs | until 4 pm | supplier, budget | asks; by rule after 50 orders without a correction | 80 a week | asks |
| cancel a class | no | 20 people | prepares | none | the office does it |

## Hand over
The table above for **all** actions · plan, run, needs you, end as screens or states · every question the agent can ask, with wait and safe end · rules and limits · background and triggers · texts for "needs you", "done with gaps", "stopped" · from engineering: undo, stop, history, limits, checking again: confirmed or open. The life cycle as a diagram: `xnm-state-machine-model`. Something to try: `xnm-prototype-plan`, at first with a person playing the agent.

## Sources
Read in December 2026. What has no number is professional judgement: say so if asked.
1. Five levels by the role of the user (operator, collaborator, consultant, approver, observer), freedom as a decision apart from ability: Feng and others 2025. A frame, not an experiment. https://arxiv.org/abs/2506.12469
2. Editable plan, sharing the work, asking before acts that cannot be undone, several tasks at once: Magentic-UI, Microsoft Research 2025; study with 12 people. https://arxiv.org/abs/2507.22358
3. Plans that sound plausible mislead trust; a good plan and taking part in the execution help: He and others 2025, 248 people, simulated tasks. https://arxiv.org/abs/2502.01390
4. With experience people let more run by itself *and* step in more often: about 20 to over 40 % of sessions, about 5 to 9 % of turns. So good steering matters more than a yes to each step. Anthropic 2026, one maker's own data, mostly programming. https://www.anthropic.com/research/measuring-agent-autonomy

---

## File: `references/design-start.md`

# Designing an AI feature from the start

Read when an AI feature is to be designed, not only judged. It acts for people or runs by itself: afterwards `agents.md`. People check, approve or take over: `oversight.md`. The checks AIX of the skill are the test at the end.

## 1. The job, and whether AI is the means
One sentence: what the person has afterwards that they lack now, against **the best plain way** (a filter, a template, a rule, a good default). If that does nearly as well, take it.

| Rather take it over | Rather help the person do it |
|---|---|
| dull, repeated, too much, beyond what people can do | they like doing it, or answer for it personally |
| right and wrong are easily told | what is wanted is hard to say in words |
| a mistake is cheap and is noticed | a mistake is dear or shows late |

One job is often both: gathering is taken over, deciding is helped. Divide it into **gather, make sense of, decide, act** and settle each part by itself (*Sources* 1, 2).

## 2. What happens when it is wrong
Before any screen, for this job:

| Kind of mistake | Ask |
|---|---|
| wrong but sounds right | Who can notice it, from what, how soon? Nobody: show the source, or do not offer it |
| something is missing | Does the result say what was not looked at? |
| does too much / does too little | Which is worse here? Say it: engineering sets the balance by it |
| does not understand, refuses | What is the way without AI? |

"It must be accurate" is no answer. Without a measured rate, plan for mistakes in ordinary use.

## 3. The form
Chat is one form, not the starting point.

| Form | Fits | Watch for |
|---|---|---|
| suggestion where one works | small, frequent, seen at a glance | interrupting; taken unread |
| command on something chosen ("shorten this") | the object is on the screen | what changed must be seen, one step back |
| form or buttons, AI behind | the wishes are known and few | hiding that it is AI |
| conversation | the wish is open and gets clear by talking | blank box, long texts, results lost in the thread |
| conversation beside a work surface | something is made and changed often | two places that say different things |
| task handed over | takes long, many steps, many tools | `agents.md` |

Results that are kept, compared or changed get a place of their own outside the conversation.

## 4. What the design stands on
Ask engineering, never assume: which sources, how fresh; which tools with whose rights; how long until the first and the last word; what is remembered, where; what can be undone, by which call; what is logged; which failures are told apart; what changes when the model changes. What is unknown is an open question with an owner.

## 5. Behaviour, by examples
Screens do not describe a feature whose answers vary. Write requests in people's own words, three to five for a first idea, 10 to 20 before it is built: ordinary ones, vague, out of scope, two wishes at once, with a wrong assumption inside, with something missing, one that must be refused. For each: **what a good answer does, what it must never do, and what the screen shows.** Then settle:

- **Ask or assume?** Ask when the readings lead to different results and a wrong one is costly; else assume, say so in one line, and make it changeable.
- **How sure?** Say what it rests on and what to check ("Two of five invoices could not be read"). A percentage only if it was measured and changes what the person does.
- **Refusal:** what it cannot do, and the nearest thing it can.

The same list goes to those who test the model, so that design and test mean the same by "good".

## 6. Over time
First use: one real result from the person's own material, not a tour. Every day: earlier results, short ways, corrections that stay. After a mistake: correct it in place, and see whether that counts once or from now on. When the model or its reach changes: say what is different for the person, and keep what they rely on; the list of step 5 is run again before.

## 7. Hand over
Job and plain way · parts taken over, helped, left alone · mistakes and who notices · form and why · needs from engineering, open questions · behaviour by examples · states: nothing yet, working, partial, unsure, refused, failed, limit reached, without AI · measures: job done, corrected, given up, wrong and noticed late; and at which figure it is changed or withdrawn. For agents, the tables of `agents.md`; with people who check, those of `oversight.md`.

## Sources
Read in December 2026. What has no number is professional judgement: say so if asked.
1. When to take over, when to help; unequal cost of the two kinds of mistake: Google, People + AI Guidebook, User Needs. https://pair.withgoogle.com/chapter/user-needs/
2. Performance falls further when automation fails, the more it does, most of all when it goes from making sense to choosing the act: Onnasch and others 2014, 18 experiments, not with language models. https://doi.org/10.1177/0018720813501549
3. What it can do and how well, correcting, doing less when unsure, telling about changes (1, 2, 9, 10, 14, 18): Amershi and others 2019, Guidelines for Human-AI Interaction. https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/

---

## File: `references/oversight.md`

# People in the loop: approving, watching, taking over

Read when a person checks, approves or takes over what an AI does. How much the agent does by itself: `agents.md`. Whether a law asks for human oversight, and for which uses: the legal and industry packs, and counsel.

**Contents:** Does a person help here? · Where the person stands · A yes that is a check · When a yes is not enough · Handing over to a person · The work of those who check · Does it work? · Hand over · Sources

## Does a person help here?
"A human checks it" is a claim about people. It holds only if that person has all five: **time** before the harm, **what is needed to judge**, the **knowledge**, the **right to say no** without a disadvantage, and **another way** when they do. One is missing: design it in, or use a technical limit, a smaller reach, or leave the act out. Attention does not come from an order: people overlook the mistakes of a system that is mostly right, and neither practice nor instructions reliably prevent it (*Sources* 1).

## Where the person stands
| Place | Fits | Fails when |
|---|---|---|
| **before** the act: approves | few, weighty, hard to undo | there are many and nearly all are right |
| **during**: watches, steers | the person is there anyway and mistakes show at once | watching is the only task |
| **after**: looks through, corrects | undoable, frequent | the harm is done or nobody looks |
| **above**: sets rules, sees patterns | large numbers | single severe cases vanish in the average |

Usually a mix: limits for all, a yes for the weighty few, samples for the rest. Doubtful, new and unusual cases go up; so does **a random share of those that look fine**, else nobody learns what is missed.

## A yes that is a check
In one maker's coding tool 93 % of the requests were approved (2). That alone does not prove carelessness; the proposals may be good. But the tenth yes in a row is no longer a decision. So first **fewer requests** (other mode, limits, bundles), then better ones.

What the request shows, in this order:
1. **The act itself**, not a description of it: verb, object, recipient, amount, the real text. "Send the reminder to 214 customers", not "Continue with step 4".
2. **What is unusual**: new recipient, higher than normal, an assumption, something that could not be read. Nothing unusual: say that nothing was *found*, not that all is fine.
3. **What it rests on**, one step away: the passage, the rule, who asked. An instruction that comes from a mail or a page is shown as such.
4. **The way back**: until when, or none.

| Choice | |
|---|---|
| yes | named after the act ("Send 214 reminders"), not chosen beforehand |
| change | the amount or text in place |
| **differently** | in words; the agent goes on from there |
| no | what then happens to the rest |
| later | how long it waits |

"Differently" is no extra. When programmers refused and wrote why, 64 % wanted another way and 5 % named a danger; most said something the agent had not been told (3). A window with only yes and no loses that.

- **A yes holds for exactly what was shown.** Content, recipient or amount changes: ask again. It is used once.
- **Bundles** hold only like things, with total and exceptions; the weighty ones stand outside. "Approve all 40" must not carry one that is different.
- "Always allow" is a rule with a limit (`agents.md`), never a second button of the same weight.
- The same on the phone: what is needed to judge fits there, or it says "open on a larger screen".

## When a yes is not enough
For decisions about people, large sums, or what cannot be put right, take **one**, where it matters:

| Means | Price |
|---|---|
| the person judges first, then sees the AI's view | time |
| the person marks the reason or the passage that decides it | effort; becomes a ritual if frequent |
| the AI names what speaks against its proposal | text |
| a second person, who does not see the first one's answer | staff, delay |
| a wait before it takes hold, with taking back | speed |

The first was studied, together with waiting for the AI's view and having to call for it: people followed wrong advice less than with explanations alone, and what helped most was liked least (4). The others are practice. An explanation is not a check: it can convince of something wrong.

## Handing over to a person
**When:** the person asks for it (always, at once) · outside the task · twice not understood · rights, health, money in dispute · distress · the agent cannot tell whether something worked.

| Who | Gets |
|---|---|
| **takes over** | who and what about · what is wanted · what was done and has already taken effect · what was promised · why it comes now · what is open. Short, marked as written by AI, the original one step away |
| **was talking to the agent** | that a person comes, when, by which way, whether waiting here is needed; nothing has to be told twice |

Nobody there: say so with a time, keep everything, offer another way; no agent that pretends to be a person. During the handover it is clear who acts, and the agent does nothing more in the matter. Giving back: what the person decided counts, and the agent says from where it goes on. A reason for coming that returns often is work for the design of the agent.

## The work of those who check
A queue by harm and deadline, not by arrival. How many can one person judge *carefully* in an hour? Measure it; more cases than that means fewer requests, not faster clicks. Whoever checks sees what became of their decisions. They do some cases without AI, so that they can still judge. No figure rewards a quick yes. A decision that was only waved through is not recorded as "decided by a person".

## Does it work?
| Measure | With |
|---|---|
| **wrong proposals that were stopped**, from cases with a known mistake put in, on a test system and with the knowledge of those who take part | right ones that were refused |
| changed, refused, "differently" | what was meant |
| time to decide | time it takes just to read it |
| taken back later, complaints | how soon it was noticed |
| waiting for a person; expired | |

No fixed target from an article: published ones (such as 5 to 15 % handed over) are the author's orientation, not a finding. Set your own from the harm of a miss.

**Try it with people** (`xnm-usability-test-plan`): a right proposal, one that is wrong but plausible, one with something missing, an instruction hidden in a file, stop halfway, return the next day, nobody answers, partly failed. Ask afterwards: what has just happened, what can still be undone, who decided?

## Hand over
Each point where a person comes in: place · trigger · who, with which knowledge and right · what is shown · choices · how long it waits, then what · what is recorded. The package of the handover, field by field. Measures, with who looks at them and what then changes.

## Sources
Read in December 2026. What has no number is professional judgement: say so if asked.
1. Parasuraman and Manzey 2010, Complacency and Bias in Human Use of Automation, a review; from before language models. https://doi.org/10.1177/0018720810376055
2. Anthropic 2026, on the automatic mode of its coding tool; the maker's own figure. https://anthropic.com/engineering/claude-code-auto-mode
3. Chen, Zhu and Zheng 2026: 437 written refusals of programmers, observed, preprint. https://arxiv.org/abs/2612.36092
4. Buçinca and others 2021, To Trust or to Think, 199 people. https://arxiv.org/abs/2102.09692
5. Patterns in use, with the targets named above: Yocco 2026, Smashing Magazine. https://smashingmagazine.com/2026/02/designing-agentic-ai-practical-ux-patterns/

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
