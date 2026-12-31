# Choosing a method

Read with `xnm-discovery-plan`. Go through the four steps; most cases are decided after the second.

## 1. What kind of answer is needed?
| The question asks | Needed | First choice | Not enough alone |
|---|---|---|---|
| What happens, where, how often, in the live product | recorded behaviour | `xnm-behavior-analytics-review` | asking people |
| Why, what it is like, what they try to do | people telling a real, recent case | `xnm-user-interviews` | a survey, analytics |
| How it is really done, with what tools, interruptions, people | seeing it where it happens | contextual inquiry (watch, and ask while they work): `contextual-inquiry.md` in the references of `xnm-user-interviews` | an interview in a meeting room |
| How practised people judge a difficult case | one hard case, taken apart turn by turn | `expert-decisions.md` in the references of `xnm-user-interviews` | "how do you decide?" |
| Why people changed to a product, or left it | one real change, told from the first thought on | switch interview: `switch-interview.md` in the references of `xnm-persona-jtbd` | a list of reasons to tick |
| Which of many things matter most to people | a forced choice from many | MaxDiff: `maxdiff.md` in the references of `xnm-survey-design` | rating each one: all are important |
| Which needs are important and badly served | importance and satisfaction from many | `opportunity-score.md` in the references of `xnm-persona-jtbd`, after interviews | the loudest wishes |
| How a group speaks about it: words, norms, where they disagree | people talking with each other | focus group, 5 to 8 people who are alike, several groups: `focus-groups.md` in the references of `xnm-user-interviews` | single interviews: they miss what is said only among others. A group in turn shows neither what each person does nor how many think so (count groups, not heads), and is wrong where being heard by the others can harm somebody, or where a boss sits in |
| How it develops over days or weeks | entries close to the moment | `xnm-diary-study` | one interview: memory tidies up |
| How many think, know, own, prefer | an answer from many, chosen with care | `xnm-survey-design` | ten interviews |
| Can they use it, where does it go wrong | people doing tasks | `xnm-usability-test-plan`, qualitative | their opinion, expert opinion |
| How well, against a target or another version | the same, measured, more people | `xnm-usability-test-plan`, quantitative, with `xnm-ux-statistics` | five sessions |
| Is the idea understood and wanted, before it is built | concept test: show it, let them explain it back, ask about their last real case and what they would give up; `concept-test.md` | interviews with a sketch | "would you use this?" |
| How large, which groups, how is the brand seen | `market-studies.md` | registers and own data first | interviews |
| Which of two or three designs, and why | comparative test, order changed from person to person | `xnm-usability-test-plan` | a vote |
| Did this change cause that | an experiment | `xnm-ab-test-plan` | before and after |
| How people group and name things | `xnm-card-sorting` | | the team's own logic |
| Do they find it in this structure | `xnm-tree-testing` | | card sorting |
| Do they start in the right place on this screen | one click on a picture | `first-click.md` in the references of `xnm-usability-test-plan` | the whole way to the end |
| How they believe it works | mental model: let them explain, draw, predict what happens next | interviews with tasks | asking "is it clear?" |
| Can a newcomer work it out step by step; how long for an expert | `xnm-cognitive-walkthrough-goms`. GOMS only for practised, error-free routine | no users needed | proof about real people |
| How others solve it | `xnm-design-benchmark-research` | | whether it works for your users |

Terms that help: **exploring** (what is the problem) or **evaluating** (is this right); **said** or **done**; **few and deep** or **many and countable**. If a question needs both, split it: two questions, two methods, in an order in which the first makes the second smaller: `combining-studies.md`.

## 2. What is there already?
Logs, tickets, search words, sales calls, an old study, a colleague at the counter. An hour with them often answers the "where" and "how many" and leaves one "why". Check date, version and who is missing. Say which part of the question is then settled.

## 3. What do the limits allow?
| If | Then |
|---|---|
| Two or three days | Five or six short sessions with the right people, or existing data. Not a survey that nobody has piloted |
| Few people exist or can be reached (specialists, a rare condition) | Longer sessions, several contacts with the same people, people who work with them as second-hand source, marked so |
| No access to users | Say what cannot be learned. Support staff, logs, an expert walkthrough: hypotheses, not findings. Never invented users: in comparisons by Nielsen Norman Group answers made by AI were too favourable, shallow and too much alike, and showed differences between groups that people did not have |
| Only a sketch | Test understanding and order, not speed or taste |
| A realistic prototype | Tasks from start to end |
| Live product | Real behaviour first, then sessions on the step where it breaks |
| A mistake can hurt, exclude or cost much | More direct evidence, more varied people, a second method that does not share the weakness of the first |
| Easy to undo, cheap to build | Try it with a few, watch, take it back if wrong. A study may cost more than the mistake: `enough-evidence.md` |
| Sensitive topic | One to one is the safe start, their choice of place and channel, support ready. A group only of people who share the experience, and never where being heard by the others can harm somebody: `focus-groups.md` part 1 |

## 4. How to hold it
| Choice | Take the first when | The second when |
|---|---|---|
| Moderated or not | reasons matter, the prototype is rough, the topic is sensitive | the task is clear, many people, own time |
| Remote or in person | people are far apart, screens only | hands, paper, space, other people matter; connection or skill is a hurdle |
| In the field or controlled | the surroundings shape it | versions must be compared fairly |
| Once or over time | a state | learning, habits, wear |

Access for all: a way to take part without a camera, without fast internet, with a screen reader or a helper, in their language, outside working hours; travel paid. A panel or tool that shuts people out is a sampling fault. How to do it: `including-people.md`.

## How many people?
To understand, no number is a rule; to measure, it is calculated from what must be told apart. Ways to choose people, how many, and what each allows one to say: `choosing-people.md`.

## What to hand over
1. The way to go. 2. Why it fits this question. 3. The runner-up, and what would make it better. 4. What each costs in time and people, as far as known. 5. What it cannot show. 6. Whom to recruit, how, and who would be missed. 7. What to prepare. 8. How the material will be analysed, and which result leads to which decision.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
