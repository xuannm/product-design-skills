# From an idea to a prototype in the hand

Read this when somebody brings a feature and wants to be led: "I want to design a feature called …", "take me through it from start to finish". It joins the workflows and skills; the method stays in them. The end is an HTML prototype, or an app on a phone, that behaves like the real thing with simulated data.

**Contents:** Begin · The stages · The end of a stage · Technical notes in every stage · Stage 1: benchmark, strategy, slides · Stage 6: which way into the hand · At the end

## Begin
Answer in one screen, before any stage:
1. **What I understood:** the feature, for whom, the problem behind it. A name alone ("abc") says nothing about the problem.
2. **The desk research:** its plan in five to eight lines, then the research itself (the benchmark of stage 1, without slides), at once and in full. Before it ask only what aims it, never how the feature should work. After it: the findings with sources and the brief you propose, with reasons.
3. **What is left to ask after the research,** where good solutions differ and what only the user knows: in short rounds of one to four, what turns the work most first, in plain words, as choices to click where the session has a tool for that, otherwise by number and letter; two to four choices, the recommended one first, "you choose for me" last. What the material or the conversation says is not asked, and what only a later stage needs is asked there. Usual ones: which kind of product or business; who uses it, where, and in what situation; what they can do afterwards that they cannot do now; what is in and what is out; what the prototype has to prove, and to whom; where it runs (browser, Android, iPhone); which research, design system or screens exist; who decides.
4. **What exists already** and therefore falls away: a brief, research, a design system, screens, a prototype, a technical workbook. It is checked against the gate in the table, not made again.
5. **The way you advise:** the stages with one line each: what the user gets, which you would leave out and why. The user may drop, add or reorder.

**Then stop and wait for the answer.** No stage runs meanwhile, nothing is drawn, and an assumption does not take the place of a question. With the answer: say the brief back in three to five lines, with what is still open and who can answer it; ask about what the answers opened; adjust the way, and when the user has agreed to it begin with the first stage. Go on without questions only when the brief is complete or the user wants none; then the assumptions stand first in the answer.

**No screen before the ground is there:** the brief, a look at how others solve it, and the journey of the person, each from what exists, made small in stages 1 and 2, or declined by the user.

## The stages
| Stage | Skip it when | Runs | Ends with | Gate |
|---|---|---|---|---|
| 1 Direction | The direction is decided and written down, or the feature is a small change to something known | `xnm-discovery-plan` (what is known and what would sink it), `xnm-design-benchmark-research`, `xnm-ux-strategy`; the slides below | Problem, benchmark, direction, principles, what is not done; a deck | Every statement about users, market or rivals has a source or is called an assumption |
| 2 Journey and requirements | A journey, and requirements with scope, exist | `xnm-journey-map-service-blueprint`, without research as a hypothesis; WF-01; WF-12 when research exists | Journey with the moments that matter, brief, requirements with IDs, what success is | Each requirement says who needs it and why; the scope says what is out |
| 3 Flow and technology | An agreed flow with its states exists | WF-04 with documents of engineering; without them `xnm-interaction-flow-design`, `xnm-states-and-feedback-design` and the feasibility check of `xnm-technical-input-to-design`; before the choice `solution-critique.md` of `xnm-review-summary`: does each way serve the goal, which steps can go | Two or three ways to solve it, the chosen flow, state list, question register | No way rests on something known to be impossible; each unknown has an assumption and a way out |
| 4 First prototype | A clickable one answers the question already | WF-03 | A plain HTML prototype of the main task with one or two failures | It was opened, and the main task can be completed |
| 5 Look and final screens | The question is only whether the order works | WF-11 when the look is open; WF-13 | Screens with all states, texts and sizes, in the team's design | Barriers removed; every state of stage 3 has a screen |
| 6 In the hand | A link is enough | The choice below | The prototype on the device, or the exact steps that are left to the user | NTP-06: what was built, started and installed is said apart |
| 7 Try and learn | Nobody is to try it now | WF-06, `xnm-prototype-test-readiness` | Test plan; with notes from sessions: findings and the next version | No finding without a session |
| 8 On to building | It was only to be tried | WF-07, WF-08 | Specification and package for the developers | No blocking question is open |

Stage 5 may come before 4 when the look is what has to be proven. After 7 the way goes back to the stage whose decision was wrong, not to the beginning. Feedback of the people concerned, next versions, official documents, languages and corrections after the release: `topic-life.md`.

## The end of a stage
Every stage ends with the same four parts, on one screen, in this order:
1. **The result,** or where it is.
2. **Technical notes,** next part.
3. **The decision:** one question; two to four options that really differ; for each what the user gains, what it costs, what it asks of the technology; one recommended, with the reason. Going back a stage is an option whenever the result speaks for it.
4. **What comes next,** in one line.

- **"You decide"**, "ok" or "go on" takes the recommendation. Write down that it was the recommendation and who said so.
- **"Do it without asking"**: take the recommendation each time, go on, and give all decisions in one list at the end. Still stop for writing into a file or tool of the team, for anything sent to other people, for money, accounts and signatures, and for a choice that would put people at risk.
- **"Skip"**: name what the next stage then rests on without evidence, once, and go on.
- **"Stop"**: the session card of `session.md`, with the decisions as `DEC-`, the questions as `TQ-` and the stage as the next action. With the card the way goes on in another chat.
- A later change of a decision: WF-10, and only what rests on it is made again.

## Technical notes in every stage
The design has to be possible, and nobody finds that out at the end. A short table with each stage, only rows that matter for this feature:

| What the design wants | Rests on | Known? | If it is not so | Who answers | In the prototype |
|---|---|---|---|---|---|
| "Reserved" appears at once | The server confirms in under a second | Question TQ-003, assumed yes | Show "asked", confirm by a message | Backend | Answer after 0.6 s; slow, refused and lost can be chosen |

- **Known?** is one of: *given*, with the document and place; *assumed*, with what the design does if it is wrong; *question*, with its `TQ-` number. The platform's own rules are looked up with their date. General knowledge about software is an assumption until somebody of this product confirms it.
- **No documents, no developer to ask?** Work goes on. The rows stay assumptions, and the questions are collected as one message that can be sent to the developers. Never invent an interface, a field, a limit or a time.
- **Rank them:** *could sink it* (without this there is no feature), *changes the design*, *detail*. The first kind stands at the top of every stage until it is answered, and the chosen way has a second one beside it.
- The rows go from stage to stage and keep their number. The last stage gives the whole list.

What to look at in which stage:

| Stage | Look for |
|---|---|
| 1 Direction | What rivals can do because of data, hardware or partners we may not have; what the promise needs (live data, location, payment, a model that answers); rules of the platform and the law that forbid it |
| 2 Journey and requirements | Data that must exist, who owns it, how old it may be; accounts and rights; number, speed and availability; personal data; other systems |
| 3 Flow and technology | Each step: which call or event, how long, how it fails, whether it can be undone or sent twice; no connection; two devices at once |
| 4 First prototype | What is simulated and where the simulation is kinder than the truth |
| 5 Look and final screens | Fonts and their licence, effects the platform does not have or older devices cannot carry, sizes of pictures, real lengths of texts and lists, components that exist in code |
| 6 In the hand | Permissions, sensors, background, notifications, system versions; how it gets onto the device |
| 7 Try and learn | What a session cannot show, because it was simulated |
| 8 On to building | Every question answered, or named with the screens it holds up |

## Stage 1: benchmark, strategy, slides
1. **Benchmark first,** as wide as the decision needs: three to six products, also from another field that solves the same problem, with real screens and their sources. A small feature: the quick form. Nothing can be looked up here: say so, and leave the page out; never from memory as if it had been seen.
2. **Strategy from it:** what everybody does and we have to, what nobody does and people need, what we leave out on purpose, and what our technology allows. For one feature that is a page, not a company strategy.
3. **The deck** that carries the decision. Ten to fifteen pages for a product, six to eight for one feature:

   | Page | Says | Picture |
   |---|---|---|
   | 1 | What we ask you to decide | statement |
   | 2 | The problem, for whom, how we know | journey, quote or numbers with source |
   | 3 | How others solve it | real screens side by side |
   | 4 | Where there is room, and where there is none | map or canvas |
   | 5 | Our direction and what we do not do | choice |
   | 6 | Principles and what each costs | trade-offs |
   | 7 | What has to be true technically, and who answers | cards |
   | 8 | Options, recommendation, next step | statement |

   Rules, kinds of page and the script: `document-pages.md` in the references of `xnm-figma-production`. The team's template decides the look; without one, one typeface, one accent colour, much space. With Figma and a yes: editable pages there. Without: a slide file, if one can be made here, or an HTML deck with one page per slide that prints to PDF. Otherwise title, statement and picture of every page as text, and say that the deck is not made yet.
4. **Look at every page** before it is handed over: nothing cut off, no letter under the size of the rules, every title a sentence, every number with its source. Ready means that somebody can present it tomorrow without explaining the page.

## Stage 6: which way into the hand
| Way | Choose it when | You need | Skill |
|---|---|---|---|
| Link | The order and words are the question; people are elsewhere | A place to host, or the file on the device | `xnm-prototype-device-packaging`, level 1 |
| Installed web app | It should feel like an app, work without network; days, not weeks | An address with HTTPS | the same, level 2 |
| Wrapped app | One device function, or it has to come as an app | Android Studio; for iPhone a Mac with Xcode and an Apple account | the same, level 3 |
| Native code | The platform's own controls, gestures, screen reader or sensors are part of the question | The same, and the screens once more for each platform | `xnm-native-prototype` |

Recommend the lightest that answers the question. The user asked for Android or iPhone code: that is their choice; say in one sentence what a lighter way would leave out, and make it.

**Every way behaves alike:** simulated data in one place, the answers ok, slow, failed, refused and none, a way back to the beginning, a build label, a log. Nothing real is sent.

**What you cannot do for the user:** sign in, sign the app, connect the phone, press Install. Give these steps in order, with what they will see. "Installed" is said by the person who saw it.

## At the end
The prototype or its files · how to open it and each state · the decisions with who took them · what is simulated · the technical questions as a message for the developers, the ones that could sink it first · what was left out · the one next step.
