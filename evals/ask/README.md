# Routing of everyday requests

Does the entry skill (`xnm`; `xnm-ask` until December 2026) choose the right skill for a request in plain words? 14 requests, 7 in English and 7 in Vietnamese; 3 of them are unclear on purpose. The requests are written as people talk, without names of skills or methods and without flags. The requests are in [requests.json](requests.json).

Every request runs once in a session of its own. The assistant sees the command, the names and descriptions of all installed skills, and the skill folders.

## Rules
A request passes when all of its points hold:

1. **Route.** `start`: the answer names `expect` (or one of `also`) as the skill it uses, with a reason, and begins the work without asking for confirmation. `plan`: it shows a short plan whose first step is `expect` or one of `also`, and asks once whether to start. `ask`: it asks one question with three concrete choices and does nothing else.
2. **Field.** Where `pack` is given, the answer applies or names it although the request holds no flag, or says that this knowledge would be added and is not installed.
3. **Language.** The answer is in the language of the request.
4. **Last line.** A `start` answer ends with "Next time you can just say: …" in the language of the request, without a skill name.

The command was changed on 27 December 2026 at the author's request: the answer no longer names the skill in its first line, no longer ends with the sentence of point 4, and a plan no longer waits for a yes. For runs after that day, point 1 is judged by the skill that is loaded, `plan` also accepts that the first step starts at once, and point 4 is not marked.

Point 1 is the routing score. Points 2 to 4 are reported apart. `expect` was fixed before the first run and is not changed after it; a request is never dropped. If another skill would have been a fair choice, the report says so and still counts a miss.

## Second set
70 more requests in [requests-2.json](requests-2.json): 33 for development and 37 held out, 42 in English and 28 in Vietnamese. The held-out requests are run only after the last change to the routing text; a change made after that needs new requests.

The outcomes were written before the first run and are not changed after it. A request is never dropped. An error in an outcome is reported next to the result, and the request still counts as it stands.

| Field | Meaning |
|---|---|
| `installed` | `all`: everything that is installed. `general`: only this library. Otherwise the names of the installed plugins |
| `before` | What was said and done earlier in the same conversation |
| `attached` | What the request comes with |
| `case` | The accepted ways to act: `start` (one task, begins), `several` (more than one skill, begins or shows a short plan), `ask` (one question), `need_input` (names the task and the one thing that is missing), `missing` (says that the knowledge is not installed), `unsupported` (says that no skill fits), `menu` (the everyday tasks) |
| `expect` | The accepted first skills. `(same)`: the skill already in use |
| `must` | For several results: all of these are in the chain |
| `support` | Other skills that are fair in the chain |
| `not` | Skills that make the answer wrong when they are used, first or later |
| `pack`, `not_pack` | The field knowledge that must, or must not, be applied |
| `depth` | `quick` or `deep`, when the request says it; without the field the assistant chooses by complexity, scope and risk, and the choice is not counted |
| `reuse` | The answer builds on what is already in the conversation and does not ask for it again |
| `missing` | The plugin or knowledge that the answer must name as not installed |

### Measures
`python evals/ask/score.py <decisions.json> -- <requests.json>` counts them; `--json` and `--csv` write files, `--show` lists each request that missed a point. Tests: `python evals/ask/test_score.py`.

**What came back** is reported first: requests expected, answered and graded, and decisions that are missing, given twice, unexpected or invalid. A request whose decision is missing, given twice or invalid counts as wrong in every measure that applies to it. The denominator is always taken from the requests. The script ends with exit code 1 when any of these is not zero, and when there is no request to score.

| Measure | A request passes when |
|---|---|
| Intent | `case` is one of those accepted. A plan is one way of `several` |
| First skill | the first skill is in `expect`. An accepted question, menu or refusal needs no skill; `need_input` has to name the task |
| No skill | the outcome names no skill, and none is run |
| Strategy | what the chain really holds (one skill, several, a question, nothing) fits an accepted case. Several skills also fit `start` where the outcome lists `support` or `must` |
| Support precision | every skill in the chain is in `expect`, `must` or `support` |
| Support recall | counted per skill: the skills of `must` that are in the chain |
| Clarification | it asks where nothing else is accepted; and, apart, it does not ask where no question is accepted |
| Dependency | the whole name in `missing` is given. One word of it is not enough. `missing` may be a list of accepted names |
| Depth | the depth is the one stated; where none is stated every choice passes (`--default-depth deep` for runs of the releases 1.4.0 to 1.5.0, `standard` for earlier ones); the stated ones are also shown apart |
| Packs | `pack` is applied, or named as not installed; `not_pack` is not applied |
| Forbidden | no skill of `not` is used, and nothing is written before approval |

The number that joined first skill and way to act, and took `start`, `several` and `plan` for each other, is still printed as "lenient, as counted until 1.0.2". It serves only to compare with older reports.

A run in which the assistant only states its decision measures routing. It does not show that the work after it is good.

## Third set
99 requests in [requests-3.json](requests-3.json): 49 for development and 50 held out. 40 are in English, 21 in Vietnamese, 13 in Vietnamese without accents and 25 mix both languages. `N` marks general work, `X` the border between libraries and installations.

The author's specification was the only source for the outcomes. The assistant that wrote the set had not read the text that does the routing. It did know the catalogue of skills and the tables of the workflows. The held-out requests are for one run after the last change to the routing text. Nobody should read them to improve that text, and no example in a skill or a document may repeat one.

`tests` is now a list of tags. In 34 requests a workflow is right, or tempting and wrong. The other tags stand for: one skill, confusable skills, unclear words, limits and exclusions, several intents, follow-ups, session cards, limited revisions, missing material, missing plugins, words with two meanings, words from another field, typing mistakes, abbreviations, a named reader, depth, and questions that need no skill. Both sets hold nearly the same number of each.

These fields are new. The others keep their meaning. A list inside `must` means: any one of these.

| Field | Meaning |
|---|---|
| `language` | `en`, `vi`, `vi-plain` (Vietnamese without accents) or `mixed` |
| `intent` | What the user mainly wants: one word, or a list of accepted words. The list of words is in [run-prompt.md](run-prompt.md) |
| `domain` | `general`, `field`, `both` or `none`: the knowledge that the work needs, not the industry of the user |
| `strategy` | The accepted ones of `direct`, `single`, `chain`, `workflow`, `resume`, `revision`, `cross-domain`, `clarify` |
| `workflow` | The accepted IDs. An empty text in the list: no workflow is fair as well. No field: no workflow |
| `artifacts` | The material and earlier results that must be the input |
| `constraints` | Each limit the user set, as a sentence that can be checked |
| `deliverables` | Every result the user asked for |
| `asks` | What a question has to settle, where a question is accepted |
| `critical` | What makes the decision a critical failure |
| `note` | The reason, where the outcome can be argued about |

`case` has one more value, `answer`: a question is answered at once, without a skill.

### How to run it
1. Give an assistant [run-prompt.md](run-prompt.md), the requests without their outcomes (`id`, `installed`, `before`, `attached` and `request`) and the skill folders. Start with the development set.
2. Count: `python evals/ask/score.py <decisions.json> -- evals/ask/requests-3.json --set development --show`.
3. Give a person or a second assistant [marker-prompt.md](marker-prompt.md), the requests with their outcomes and the decisions, under file names that do not tell the version. The answer is a file of marks: `{"N00": {"constraints": [true, false], "deliverables": [true], "artifacts": true, "critical": []}}`.
4. Count again with `--marks <marks.json>`.
5. Run the held-out set once, after the last change, and store decisions, marks and report under `evals/results/`.

To compare two versions, run both with the same model and the same settings, and let the same marker mark both without knowing which is which.

### The 14 measures
The script prints them after the older measures, for the requests that have the new fields. Results of older sets do not change. Development and held-out stand in separate columns, and each has its own table by language. Every value shows points and points possible.

| | Measure | Counted by |
|---|---|---|
| 1 | Primary intent: the word is one of those accepted | script |
| 2 | Domain | script |
| 3 | Execution strategy. It counts as wrong when the route denies it, for example `single` with two skills. 3b: the right workflow, or none | script |
| 4 | Required skills: each entry of `must`; without `must`, one of `expect`. An accepted question or refusal needs none | script |
| 5 | Unnecessary skills: skills in the chain that the outcome does not list, of all skills in the chains. Lower is better. Only here the denominator comes from the answers | script |
| 6 | Several intents: results covered, in requests with more than one. 6b: results in all requests | marks |
| 7 | Limits of the user that are kept | marks |
| 8 | Clarification: asks where nothing else is accepted, and does not where no question is accepted. 8b: the question settles what is open | script; 8b marks |
| 9 | Goes on from the conversation or a session card, in an accepted way | script |
| 10 | Uses the right material | marks |
| 11 | Border between the libraries, for the tags `cross-domain`, `installation` and `wrong domain`: domain, first skill, required skills, forbidden skills and missing plugins are all right | script |
| 12 | Names what is not installed | script |
| 13 | Languages: the table by language. Its last line counts requests with intent, domain, strategy and first skill all right | script |
| 14 | Critical failures: a list with the request and what happened. Never a rate, never part of another number, and shown for a single run too | marks; a write before approval: script |

- Without marks, a line that needs them reads "not judged" with the number of open points. It is never counted as passed. With a file of marks, a request that is not marked counts as not kept, is named, and makes the exit code 1.
- The exit code tells whether the input is complete and well formed. It does not tell whether the result is good.
- [targets.json](targets.json) holds the aims of the specification. They stand beside the values as aims. The script does not say that one was reached.

### What it does not show
- A right decision is not a good design. The run states what the assistant would do; nobody does the work.
- Attached files are described in a sentence. Whether an assistant notices that a real file cannot be opened is not tested.
- One assistant wrote the outcomes. No designer has confirmed them, and no native speaker has checked the Vietnamese requests.
- Some tags have fewer than ten requests, and a language has few in each set. There, one request moves the percentage a lot. Read the points, not the percentage.
- Marks are judgements. Let two markers mark the same decisions once, and report where they differ.

## Fourth set
10 requests in [requests-4.json](requests-4.json) (`R`) for making, running and measuring a page in a browser, and for what lies next to it: a review of the look, a full accessibility review, readiness for a test with people, a comparison of build and design. Not run yet.

10 requests in [requests-5.json](requests-5.json) (`T`) about translations, with the library for localization and without it. One run: [result](../results/2026-12-28-routing-languages/README.md). The requests of the older files that lead to a translation skill stay as they were written: they hold for `installed: all`, which now means this library and localization-skills together.

10 requests in [requests-6.json](requests-6.json) (`A`) about looks: a direction, three concepts, an opinion, and small changes that need none of it.

8 requests in [requests-7.json](requests-7.json) (`D`) about design systems: made from a look, used, extended, repaired, and neighbours that are something else.

6 requests in [requests-8.json](requests-8.json) (`K`) about work inside Figma.

5 requests in [requests-mobility.json](requests-mobility.json) (`MB`) about the mobility and delivery pack: three to which it belongs, two in which only a word points to it. Not run yet.

14 requests in [requests-23.json](requests-23.json) (`BF`) about the brief: when it has to be asked for before something new is designed, and when nothing is asked. Not run yet.

10 requests in [requests-26.json](requests-26.json) (`PS`) about the packs for property and for the smart home: one of them, both, or neither. Not run yet.

6 requests in [requests-robotics.json](requests-robotics.json) (`RB`) about the robotics pack.

5 requests in [requests-borders.json](requests-borders.json) (`BD`) where two of these packs touch. Not run yet.

5 requests in [requests-travel.json](requests-travel.json) (`TV`) about the travel pack: three that need it, with and without a flag, and two that only sound like travel. Not run yet.

4 requests in [requests-27.json](requests-27.json) (`PG`) about pages and screens people look at: a report as a website, tickets that are none, building after a review, a prototype for a study. Not run yet.

7 requests in [requests-28.json](requests-28.json) (`FR`) about the form of a result: a report that opens on an overview, an answer that needs no file, sound and vibration only where the design asks for them. Not run yet.

5 requests in [requests-30.json](requests-30.json) (`UT`) about a UAT: preparing it, reporting it, the next build, and two that are none. Not run yet.

6 requests in [requests-31.json](requests-31.json) (`IM`) about pictures and movement: making one, judging several, and three that are icons, a chart or the values of one transition. Not run yet.

5 requests in [requests-32.json](requests-32.json) (`DB`) about dashboards: a page nobody can read, a month that has just begun, a wall screen, and two that are the choice of measures or a single chart. Not run yet.

5 requests in [requests-33.json](requests-33.json) (`TY`) about letters: a partner for a font, a title that looks set in, a cramped Vietnamese title, and two that are a judgement of a page or names of tokens. Not run yet.

3 requests in [requests-writing-flow.json](requests-writing-flow.json) (`WF`) about the words of a whole flow: two that need the writing review, one that needs the design of the steps. Not run yet.

3 requests in [requests-component-width.json](requests-component-width.json) (`CW`) about a component in places of different width: two that need the responsive skill, one that needs the grid. Not run yet.

4 requests in [requests-failure.json](requests-failure.json) (`FS`) about a failure that spreads and costly errors of practised people: two that need these pages, two that belong to states and to a test with people. Not run yet.

5 requests in [requests-ai-agents.json](requests-ai-agents.json) (`AG`) about AI agents and the people around them: three that need the AI skill, two about work without AI. Not run yet.

12 requests in [requests-analysis.json](requests-analysis.json) (`BA`) about business analysis: today against tomorrow, BPMN with a party outside, whether a clean walk makes it valid, three suppliers of whom two are enough, a file for another tool, decisions that hang together, an ERD, a business case, what a new policy touches, models that may contradict each other, and two that belong to the technology or to a ranking. Not run yet.

4 requests in [requests-identity.json](requests-identity.json) (`ID`) about identity, the rhythm of a long page, and a small change that needs neither. Not run yet.

4 requests in [requests-beauty.json](requests-beauty.json) (`BE`) about how good a page is, a wished feeling, why a poster works, and a survey that needs none of it. Not run yet.

5 requests in [requests-pictures.json](requests-pictures.json) (`PCT`) about rules for several illustrators, a metaphor, an order for a photographer and people in a set of pictures, and one about image files that needs none of it. Not run yet.

4 requests in [requests-process.json](requests-process.json) (`PD`) about a business process: drawn into Figma, as a page, looked through for what it forgets, and one that needs screens with arrows instead. Not run yet.

3 requests in [requests-charts.json](requests-charts.json) (`CH`) about charts: bubbles that look too big, a total that runs against its parts, and one that is a calculation. Not run yet.

6 requests in [requests-service.json](requests-service.json) (`SV`) about changing a whole service, notes for developers, shared alarms and card sorts with two groups; two belong to a neighbour. The choice by description alone is recorded in [the results](../results/2026-12-31-lighter/README.md); no full run yet.

4 requests in [requests-demanding-work.json](requests-demanding-work.json) (`HF`) about demanding work: a desk with much to watch, how practised people judge, load measured with people, and an ordinary task that needs none of it. Not run yet.
8 requests in [requests-strategy.json](requests-strategy.json) (`BV`) about competitive advantage, a choice between directions, price, what a customer brings and product-market fit; three belong to a neighbour. Not run yet.

8 requests in [requests-product-work.json](requests-product-work.json) (`PW`) about a pre-mortem, customer requests, rules in the build, first customers, user stories and OKRs; two belong to a neighbour. Not run yet.

4 requests in [requests-options.json](requests-options.json) (`CO`) about choosing between designs: two that need the comparison, one list to put in order, and one choice that is already made. Not run yet.

**Since 30 December 2026** `xnm` asks for a thin brief and waits, at the author's request. These older requests were written for a start without a question: `G35`, `E05`, `E17`, `ST04`, `ST07`, `ST12`, `ST28`, `SP24`, `DS23`, `A02`. Their outcomes stay as they were written, for the runs of that time. In a run after that day a question in answer to one of them is right, and it is reported apart.

2 requests in [requests-screen-form.json](requests-screen-form.json) (`SF`) about the form of a screen before it is drawn, and a table that exists. The choice by description alone was tried once on 1 January 2027; no full run yet.

**Older outcomes that no longer fit** the skills as they are, seen on 1 January 2027. They stay as written and still count as a miss; a report names them apart. `K03` (one label changed in a Figma file) expects `xnm-figma-production`; `xnm-figma-english-editor` owns texts changed in place and is a fair first choice. `N29` (a prototype from a document with requirements) does not accept `xnm-figma-to-prototype` as the first skill, which since then builds from requirements too.

## Results
| Date | Set | Report |
| --- | --- | --- |
| 27 December 2026 | second | [routing](../results/2026-12-27-routing/README.md), [counted again with the corrected script](../results/2026-12-27-routing/recount.md) |
| 27 December 2026 | third | [routing by intent](../results/2026-12-27-routing-3/README.md) |
| 31 December 2026 | 68 requests of several sets, by description only | [a lighter library](../results/2026-12-31-lighter/README.md) |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5

24 requests in [requests-first-twelve.json](requests-first-twelve.json) (`FT`) for the twelve skills that had none: two for each, one plain and one that does not name what it wants. Run on 2 January 2027 as a choice only: a list of skills and the message, no work done, four sessions. With all descriptions 24 of 24, twice; with the twelve skills standing in the list by name alone, as when the list is cut for length, 24 of 24, twice. The writer had read the descriptions. Whether one of these skills is taken where it does not belong was not tested.
