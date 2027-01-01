# Designing an agent and work that runs by itself

Read when the feature takes several steps, uses tools, or starts without being asked. Before it: `design-start.md`. Who approves and takes over: `oversight.md`. Schedules, job lists and logs of any kind: `scheduled-work.md` in the references of `xnm-interaction-flow-design`; guesses and habits: its `adaptive.md`.

**Contents:** How much by itself · More or less later · One task from start to end · Running in the background · Starting by itself · Taking it back, and why · Several agents · Example · Hand over · Sources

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

## Taking it back, and why it did it
- **Several steps, one undo.** List beforehand for each step: taken back, put right by a new act (a correction, a refund), or stays. Steps that stay come last. Undoing runs backwards, shows each step, and can fail itself: then "partly taken back", with what is left for the person. Not undone without asking: what the person has changed since.
- **The reason comes from the record,** not from asking the model afterwards: which rule, which source, whose word, what was left aside. What a model tells about its own reasons can leave out the real one (5). No record: say "not recorded".

## Several agents
Also one from another firm: `several-agents.md`. Before that, whether one is enough.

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
5. Two reasoning models named the hint they had used in about 25 and 39 % of the cases: Anthropic 2025, contrived quiz questions. https://www.anthropic.com/research/reasoning-models-dont-say-think

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
