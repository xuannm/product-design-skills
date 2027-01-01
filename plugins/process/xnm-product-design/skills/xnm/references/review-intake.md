# What is asked before a review

Read this before a review of more than one screen, when the aim, the material, the part, the depth or the place of the result is open. **The first form is the first thing the person sees:** no method, plan, schedule or advice before it, also when no file is there yet and a plan was asked for. The plan comes out of the findings.

**Contents:** 1. The rounds · 2. How to ask · 3. While the work runs · 4. The order · 5. A report in a design file

## 1. The rounds
One subject a round, in this order. What is known is left out.

| Round | Asked | Form |
|---|---|---|
| **0. Whose** | Work somebody of the team handed in, to be answered · our whole product, to find what to improve · one thing of my own. Handed in: aim and place are settled by `member-review.md` of `xnm-review-summary`; ask only for the task it was made for, the files and the stage | One answer |
| **1. Aim** | Faults in the design itself (values, words, states) · what is missing or different against another source (UX against UI, specification) · how it looks · ideas for improvement | Several may be picked |
| **2. Material** | All sources the aim needs, together in one form; "later" is an answer. Two sources that differ: which one leads? | A text field for each |
| **3. Part** | The page in the link, or all pages? Which are out (drafts, rejected)? | One answer |
| **4. Depth** | `depth.md` of `xnm` | One answer |
| **5. Place** | An HTML report or a design file? Material in a design file: advise the design file | One answer, a field for the link |

"Review" alone does not answer round 1. Safety, accessibility and law are aims only when the person names them; a risk met on the way is named and does not take over the review.

## 2. How to ask
- **Call the tool, do not write the questions as text:** `AskUserQuestion`, or the one the app has for it; if it has to be loaded first, load it. One to three questions, the advised choice first, in the person's words. Nothing beside the form but one line saying what it is for. Only when no such tool exists or the call fails: numbers and letters.
- **A field for a link:** a question of the kind `text` where the tool has it. Where it has only choices: "I paste the link in the field" · "Later" · "There is none"; the free answer of the form takes the link.
- Rounds 1 and 2 may stand in one form when no file is there yet: three questions at most, aim, then the two main sources.
- Wait. Nothing is read, drawn or planned on a guess. A round without an answer is asked again in its place, never dropped.
- Never ask how you do your work (whether you may look at screens, which skill), what was said already (a link given for the result settles round 5), or what the material answers.
- Then say back in three to five lines aim, sources, part, depth, place, and what comes later. Choose the skills by `review-chains.md` and begin, without a further yes.

**Invented example,** a library app:
1. "What do you want to know?" ☐ faults in the UI ☐ what it lacks against the UX ☐ how it looks ☐ ideas
2. "Where is it?" UX [link] · UI [link] · Texts [link, or later]
3. "Your link opens Search. Only that, or all 24 pages?" ○ all, without 3 drafts ○ only Search
4. "How closely?" ○ quick ○ standard ○ deep
5. "Where shall the result go?" ○ a Figma file [link], after our template [link] if there is one ○ an HTML report

## 3. While the work runs
- **No finding before the skill for its aspect is loaded;** your own look does not count. Keep the table *Aspect · Skill · Loaded · Ran on · Findings* and hand it over with the result; an aspect without a skill stands there as not checked.
- **Say which skills run,** in one line, at the start and at each change.
- **Read in the source file.** Texts, sizes, colours, states and components come as data, returned as totals. Fetch a picture into the conversation only when a finding hangs on looks. The person wants none: fetch none, mark the point "needs a look" with its link, judge no looks.
- **Conventions are no faults:** look for a note of the team (placeholder text, wording kept in another file) first.
- **Something added to a system that is there** is checked for what was added. Contrast, text and target sizes of its unchanged parts are not measured again; look only whether they are its parts, with its styles and variables. Measured are: what is new, a part on a ground it was not made for (a photo, a map), and all of it when the system itself is the subject.
- **Missing is proved twice:** under its name, then under other words, in components and neighbouring pages. Else "to verify". In Figma a script leaves out what lies inside components unless it sets `figma.skipInvisibleInstanceChildren = false`; try the search first on a text you know is there.

## 4. The order
1. Look through the whole agreed part and only collect. Show nothing yet.
2. Prove, join and weigh the findings with `xnm-review-summary`, then the ideas.
3. Present: only screens that show a finding.
4. Figures and dashboards, counted from the finished list.
5. **Problems, not a project plan.** A review says what is wrong, what it does to people, how it can be repaired, what has to be decided and by whom, and what waits for what. It sets no dates, weeks, sprints, hours or people, also when the request names a month or says "with a plan": then the order of repair and the open questions are given, and the dates are asked for. Only dates and people the team gave are written down.

## 5. A report in a design file
- Real screens, brought straight from the source file, not through the conversation. The place is marked, the wanted state stands beside it, a short caption says what and why. No page of text alone.
- **Into a Figma file:** `review-deck.md` of `xnm-figma-production`, read before the first frame, and built with its `review_deck.py`: order, look and way of writing are settled there. A template or deck of the team gives colours, faces, logo and the mark in the foot.
- Frames stand out from the canvas: a dark canvas with light frames, or the reverse.
- Frames about twice as wide and high as the screen shown, so that text stays small beside it.
- Make one frame, look at it, correct it, then the others.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
