# What nobody said: getting requirements out of people

Read when requirements are still in people's heads, work habits or old systems; when something seems to be missing; or when those involved want different things. How users live with a product: `xnm-user-interviews`. The plan of a workshop: `xnm-workshop-plan`. A heap of requests: `customer-requests.md`.

**Contents:** whom · which way · four kinds of silence · questions · written sources · hand it back · when they disagree · enough? · checks · answer

## 1. Whom, and who decides what
List by what they give, not by rank: who **decides**, who **knows** how it is done, who **has to live with it**, who can **stop** it (law, security, operations, a partner), who **was not asked**. For each open question one name decides, and up to which limit (money, scope, risk). Two names, or none: settle that first, it is cheaper than the requirement. Who decides is seldom who knows; ask both, apart.

## 2. The way follows from what is unknown
| Not known | Take | Not enough by itself, because |
|---|---|---|
| Goal, limits, what must not happen | One-to-one with those who decide | In a group they show unity |
| How the work is really done | Watch it: `contextual-inquiry.md` of `xnm-user-interviews` | People tell the rule, not the detour |
| Exceptions, rare cases | Go through 5 to 10 closed cases, odd ones among them, with those who handled them | Nobody recalls them in the abstract |
| Rules and duties | The text, then those who decide the doubtful cases | Text and practice drift apart |
| Something nobody has yet | A sketch or a rough model to react to, after the need is known | They then discuss the sketch. Show two that differ |
| Handovers, who does what | Both sides at one table, after talks one by one | Before that, the louder side writes the result |
| How many, how often | Records; a survey (`xnm-survey-design`) | Counts what is known; finds nothing new |
| Only the old system knows | Its screens, lists, reports, data and tickets | It also holds what nobody needs any more: ask what breaks without it |

In doubt start with a prepared one-to-one talk and add one way that does **not** rely on what people say. Change the way when: somebody fears for their job or the boss is there (alone, without names) · the subject is personal or dangerous (own time, no group) · nobody with the knowledge can be reached (a stand-in, marked as such, with the date by which a real one is asked).

## 3. Four kinds of silence
| Why it is not said | You notice | Do |
|---|---|---|
| **Goes without saying** for them | A word used as if everybody knew it; steps that jump | Play the newcomer: "What would I get wrong on my first day?" Ask what happens just before and after |
| **Cannot be put into words** | "You just see it" | Let them do it, or sort real cases into two heaps; then ask what parts them |
| **Is not said on purpose** | Sudden short answers, a look at the boss, "officially…" | Ask alone, about "other places", without names. Never press; note that something is open |
| **Is not known to them** | A quick guess, a wish instead of a case | Do not ask further. Try something, or look at data |

What nobody mentions although every such system needs it (cancel, correct, stand in for somebody, end of the year, leaving staff, evidence for an audit) goes to the gap list **as a question**, never as a requirement.

## 4. Questions that lead further
- "Tell me about the last one." Then: "And the last one that went wrong?"
- "What do you do when that is missing?" · "Who calls you when it is late?"
- "What would happen if we left this out?" If nothing: a wish or a habit.
- "What does it have to make possible?" for every solution they name. The solution is noted; it may be a real constraint.
- "How would you see that it is right?" gives the criterion.
- "Who would disagree with you?" gives the next talk.

Not: "Would you use…?", "Do you agree that…?", two questions in one.

## 5. Written sources
A document shows what somebody wanted at its date. Note version, owner, whether it is in force. **Rule, practice and system** side by side: where they differ, do not choose; the difference is the finding, and its owner says which one is meant.

## 6. Hand it back
Within a day or two, in your words with one worked example, asking **"what is wrong or missing here?"** and not "is this all right?". Keep apart: said (who) · seen · concluded by you. No answer is no yes: it stays `not confirmed`, with the date and what is built on it meanwhile.

## 7. When they disagree
First find out what kind it is; most disagreements are not about interests.

| Kind | Test | Way out |
|---|---|---|
| Word | Let each give an example of the term | Two terms; `xnm-domain-model` |
| Fact | "What would show who is right?" | Look it up; do not vote |
| Situation | "When is it like that?" | Both hold, each with its condition |
| Interest | What does each lose if the other gets it? | Ask for the reason behind the position; look for a way that serves both reasons, or trade: this now, that later |
| Value or power | The reasons are clear and still exclude each other | The one entitled decides |

Law, safety and people's rights are not traded, and not outvoted. A middle way that serves nobody's reason (21 days between 14 and 30) is no solution. **Taking it upwards** is a normal step: the question in one sentence, both positions so that each side would sign them, what each costs, what happens if nobody decides, until when. The loser's objection is recorded: `xnm-design-decision-record`. A side that is absent or weak has to be named by you; agreement in the room is no agreement of theirs.

## 8. Enough?
Go on while new talks bring new kinds of case, new roles or contradictions. Stop when every group that matters was heard, two in a row only repeat, the odd cases can be told from start to end, and what is open is either cheap to change later or has an owner. Hard to undo, or people can be harmed: one more source of another kind first.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-25 | Every open question has one person who decides it; those who have to live with the result were asked, or are named as missing | M |
| REQA-26 | What matters rests on two ways of finding out, one of them not a statement (seen, records, cases); else it is marked | M |
| REQA-27 | Said, seen and concluded are apart; nothing counts as confirmed because nobody answered | C |
| REQA-28 | A disagreement has its kind, both positions and who decides; no middle way was made up | C |

## Answer
Plan: `| Not known | Matters because | Who | Way | What it cannot show | By |`. Result: requirements as in `SKILL.md`; differences between rule, practice and system; disagreements `| Question | A says, because | B says, because | Kind | Who decides, until |`; who was not heard.

**Example** (invented). Three leads say returns are checked by two people. In 7 of 9 closed cases one person signed twice, at night. Rule and practice differ: nobody is on duty for the second check. Not written: "the system shall enforce two signatures", which would stop returns at night. Asked: "Is the second check meant for every return, or above an amount?" Head of operations, until Friday.

**Sources:** interviews among the most effective ways, methods such as sorting and thinking aloud less so, from few and unrepeated studies, so a hint and no law: Davis, Dieste, Hickey, Juristo and Moreno (2006), a systematic review of elicitation techniques. Watching finds what talks and workshops miss: Sporsem, Hatling, Tkalich and Stol, "Knowns and Unknowns" (arXiv 2301.10211), one case. Reasons behind positions: Fisher and Ury, *Getting to Yes*. The kinds of silence, the tables and the checks are our own arrangement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
