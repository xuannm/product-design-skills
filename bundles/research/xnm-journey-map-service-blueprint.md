# xnm-journey-map-service-blueprint

> Build a customer journey map (one actor, one scenario, across channels and time) and a service blueprint on top of it, and redesign the service behind them. Use when an experience spans several touchpoints or teams. Not for who the users are (xnm-persona-jtbd) or how work flows across roles and systems with decisions and exceptions (xnm-business-process-model).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Journey Map and Service Blueprint

Use when the problem is not one screen but the whole experience, or when a fix needs several teams. The journey map shows the experience from the person's side; the blueprint shows what the organisation does to produce it.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-journey-map-service-blueprint.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and add no content nobody asked for. The template is for a report (asked for, shared, or due as a page), without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `analysis`: the form of the same result, with nothing added for it; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The actor (persona or segment) and the scenario with its goal and expectations.
- Research to base it on: interviews, diary entries, support data, analytics. Without research, the map is a hypothesis map and is labelled so.
- For a blueprint: people who know the internal work (support, operations, engineering).

## Part 1: Journey map
1. **Actor and scenario.** One actor, one scenario, one goal, with the expectations the actor brings.
2. **Phases.** The high-level stages of the journey, in the actor's terms.
3. **Per phase:** actions, thoughts and questions, emotions (a line that rises and falls), touchpoints and channels.
4. **Opportunities:** pain points and gaps, each with an owner and a way to measure improvement.
5. Mark each cell as researched or assumed.

## Part 2: Service blueprint
Draw it under the same phases, in four lanes:
| Lane | Content |
|---|---|
| Customer actions | What the person does, taken from the journey map |
| Frontstage actions | What the person sees and interacts with: staff, screens, messages |
| Backstage actions | What staff and systems do out of sight to make the frontstage happen |
| Support processes | Internal steps, systems and third parties everything depends on |

Three lines separate the lanes: the line of interaction (customer and organisation meet), the line of visibility (what the customer can see), and the line of internal interaction (contact staff and those who support them). Add evidence (the physical or digital things at each step), time taken, rules and policies, and metrics where known.

Then mark: steps where a failure reaches the customer, waits, hand-offs between teams, duplicated work, and steps with no owner.

**The service itself is to change** (too many calls, repeat visits, a tool already chosen as the answer, a channel to close, several partners serving together): read `references/redesign-the-service.md`.

## Rules
| Code | Rule |
|---|---|
| MAP-01 | One actor and one scenario per map; a second actor gets a second map |
| MAP-02 | Every cell is labelled researched or assumed |
| MAP-03 | The map ends in opportunities with owners, not in a picture |
| MAP-04 | The blueprint describes how work is really done, checked with the people who do it, not how the process document says it is done |
| MAP-05 | Emotions come from what participants said or did, not from the team's guess |
| MAP-07 | A redesign parts wanted contacts from those a failure caused, with the count, and names what staff gain and lose |
| MAP-06 | Where people went different ways, the map shows both ways or names the exception; it does not draw an average person |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Scope | "The customer journey" for everyone | One actor, one scenario: "A first-time customer returns an item bought online" |
| Step | "Customer is happy with delivery." | "Opens the parcel, cannot find the return label, searches the confirmation email." (an action, with its evidence) |
| Emotion curve | Drawn by the team from belief | Each high and low tied to a quote, a rating or a support contact; the rest marked as assumed |
| Pain point | "Returns are hard." | "The label is only in an email sent three days earlier; 4 of 7 interviewees could not find it." |
| Blueprint lane | Backstage left empty | What staff and systems do at that step, including the hand-over that fails and who owns it |
| Opportunity | "Make returns delightful." | "Put the return label in the order page; owner: fulfilment; measure: contacts about returns." |

## Output
A table per map (phases as columns, lanes as rows) in the report, the map as a picture in the overview. Asked for in Figma: the same drawn as pages: slides or A4, the feelings as a line, touches as icons, the lines of the blueprint between its lanes, letters that can be read. More than five phases go onto a further page. How: `document-pages.md` in the references of `xnm-figma-production`, kinds `journey` and `blueprint`. FigJam only for working on it together in a session. Then:
```
## Opportunities (ranked): pain point, phase, evidence, owner, measure
## Assumptions to validate, and with which method
## Failure points and hand-offs (blueprint)
```

**Sources:** the parts of a map and the lanes and lines of a blueprint: Nielsen Norman Group, "Journey Mapping 101" and "Service Blueprints: Definition". Marking each cell as researched or assumed is our own rule.

---

## File: `references/redesign-the-service.md`

# Redesign the service

After the map and the blueprint of today, in the same phases and lanes.

1. **What do people come for, and what only because something went wrong?** Count contacts, visits and repeats by reason and part the two; what cannot be told apart is a third group. The second kind is removed at its cause, not answered faster. A solution already chosen (a chatbot, an app, more staff) is held against this first.
2. **Follow the cause back** through the lanes: what was not asked at the start, whose cut-off time lies before the information arrives, which target or bonus rewards the wrong act. Records made under such a target are doubtful evidence.
3. **Draw the service as it shall be** in the same lanes, with what staff do more and what they stop doing, and one owner per change. Each promise to the customer has a step behind it that can keep it. The way without an app is as good as the app.
4. **At the busiest hour, not on average:** what comes in against what can be served, today and again with the removed contacts gone. Still tight: what gives way, and what those waiting are told. A promise that fails then is not made. New and borrowed staff count from the day they work alone.
5. **Another channel or team midway:** what was said or entered goes along, unfinished too; nobody tells it twice. One role has the case until it is solved, and the customer knows who.
6. **When it goes wrong:** who tells the customer, before they ask; what the person in front of them may decide at once; the next date fixed before parting.
7. **Try it by hand** in one area for a few weeks before anything is built: a measure before and after, a limit at which it stops, and one for what must not get worse (staff load, pay, another channel).
8. **Once it runs:** the time from first contact to really solved, a case that comes back being the same case, with the slowest tenth beside the middle. Who looks at it (a role still there after the project), on which fixed day, and from which value on what is done.

**Only if it applies**
- **A channel is closed, or people are moved to another.** Contacts × the difference in cost for each is no saving, and no estimate of yours starts from it. `| Cost (lease, contract, posts) | a year | ends when |`: only these lines save, less what grows elsewhere. An earlier move shows that: all contacts for one matter, in all channels together. Before anything closes, the channel that receives holds at its busiest hour, and who cannot follow, by reason and group, has a way as good. One at a time. What nobody needs is simply closed.
- **Several parties serve together** (partners, volunteers, a platform, the customer who orders, washes, types). `| Party | Gives | Gets | Stops because | New exchange |`, one line for each, who pays included. Who gives more than they get will leave: change the exchange or do without them. Then the money of one case through all steps: a step with nobody paid or willing is the gap, and growth widens it.
- **Does it pay?** One customer or order: `price-and-unit.md` of `xnm-ux-strategy`. An investment: `business-case.md` of `xnm-requirements-analysis`.

**Sources:** contacts caused by a failure to do something or do it right for the customer: John Seddon, *Freedom from Command and Control* (2003), "failure demand". Waits that are explained and have a known end feel shorter: David H. Maister, "The Psychology of Waiting Lines" (1985). People who move to the web can call and come more, not less: Campbell and Frei on a bank (Management Science, 2010); Kumar and Telang on a health insurer, where calls fell only on matters the web explained clearly (Information Systems Research, 2012). The lanes: `SKILL.md`. The steps and their order are our own practice.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
