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
- **How sure?** Say what it rests on and what to check ("Two of five invoices could not be read"). The words count: "I'm not sure, but …" made people follow wrong answers less, "It's not clear, but …" not reliably (5); try yours. A percentage only if it was measured and changes what the person does.
- **Refusal:** what it cannot do, and the nearest thing it can.

The same list goes to those who test the model, so that design and test mean the same by "good".

## 6. Over time
First use: one real result from the person's own material, not a tour. Every day: earlier results, short ways, corrections that stay. After a mistake: correct it in place, and see whether that counts once or from now on. When the model or its reach changes: say what is different for the person, and keep what they rely on; the list of step 5 is run again before.

**Memory** is designed, not switched on. Settle: what is worth keeping (said by the person, or only concluded: marked as a guess) · for which place, project or people it holds · how long · what is never kept. New and old contradict each other: the newer word of the person counts, and a heavy act asks. What a page, a mail or another person says becomes no memory about the person without their yes. Seen where it is used ("because you said …"), with change and forget beside it. Forgetting says what it reaches: also conclusions, copies, running tasks? In interviews people wanted a say at each of these points: making, keeping, using, updating (4).

## 7. Hand over
Job and plain way · parts taken over, helped, left alone · mistakes and who notices · form and why · needs from engineering, open questions · behaviour by examples · what is remembered · states: nothing yet, working, partial, unsure, refused, failed, limit reached, without AI · measures: job done, corrected, given up, wrong and noticed late; and at which figure it is changed or withdrawn. For agents, the tables of `agents.md`; with people who check, those of `oversight.md`.

## Sources
Read in December 2026. What has no number is professional judgement: say so if asked.
1. When to take over, when to help; unequal cost of the two kinds of mistake: Google, People + AI Guidebook, User Needs. https://pair.withgoogle.com/chapter/user-needs/
2. Performance falls further when automation fails, the more it does, most of all when it goes from making sense to choosing the act: Onnasch and others 2014, 18 experiments, not with language models. https://doi.org/10.1177/0018720813501549
3. What it can do and how well, correcting, doing less when unsure, telling about changes (1, 2, 9, 10, 14, 18): Amershi and others 2019, Guidelines for Human-AI Interaction. https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/
4. Interviews with 18 users on the memory of assistants, 2025, preprint. https://arxiv.org/abs/2508.07664
5. Kim and others 2024, 404 people, medical questions, an invented search engine. https://arxiv.org/abs/2405.00623

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
