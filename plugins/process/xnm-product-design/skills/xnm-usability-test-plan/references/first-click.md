# First-click test: where do people go first?

Read with `xnm-usability-test-plan` when the question is whether people start in the right place on a page or screen. They see a picture, get a task, and click once. It is quick, works on a sketch, and says nothing about what comes after the click.

| Question | Method |
|---|---|
| Do they start in the right place on **this layout**? | First-click test |
| Do names and structure work, without any layout? | `xnm-tree-testing` |
| Do they get to the end, and what stops them? | Usability test |
| Where do they click in the live product? | `xnm-behavior-analytics-review` |

It does not fit when the way in lies behind something a picture does not show: a menu that opens under the pointer, search results, scrolling, gestures. Show the open state as its own picture, or use a prototype that can be clicked.

## Plan
1. **Decision and questions.** "Do people who want to return an order start in Orders or in Help?" What will change if they do not?
2. **Pictures** at the real size and for the device people use. Real words, no placeholder text. For two versions: different people for each, or the same people with the order changed.
3. **Tasks**, about five or fewer for each picture. Each is a situation with an end, in words that do **not** stand on the screen.

   | Weak | Strong |
   |---|---|
   | "Where would you click to see your orders?" (the menu says Orders) | "The shoes you bought last week do not fit. You want your money back. Where do you click first?" |
4. **The right areas, before anybody clicks.** Mark every place that really leads there, also the second-best way and search, and write down why. Moving an area after seeing the clicks makes the result worthless. A click just beside a target is counted by a rule set now.
5. **People** from the real group. With a handful, moderated, you learn why; for a share that means something, about 30 or more is a common start for one picture; between two versions 30 each show only gaps of about 33 points (50% against 83%, at 80% power), and `xnm-ux-statistics` gives the number for the margin needed. Newcomers and those who know the product are looked at apart.
6. **Order** of tasks changed from person to person. One picture seen many times teaches itself.
7. **Pilot** with two or three people: is the task understood, does the picture load at full size, are the areas right?

**Say to them:** "You will see a page and a task. Click where you would go first. Only the first click counts, and nothing will open. We test the page, not you."

**After each click:** "How sure are you that this is the right place?" (1 not at all, 7 completely), "What did you expect to find there?" For a wrong one the answer is worth more than the click.

## Read it
| Measure | How |
|---|---|
| **First click right** | Count and share of all who saw the task, with interval (`python scripts/ux_stats.py rate 21 30` in `xnm-ux-statistics`). Those who gave up count as not right |
| **Where the others went** | Count for each area. Many in one wrong place: that place promises it. Scattered: nothing on the page does |
| **Time to the click** | The middle value, only to compare tasks or versions. Slow and right: found, but not seen |
| **Sureness** | Beside right and wrong |

| | Sure | Unsure |
|---|---|---|
| **Right** | Works | Found by guessing: make the name or the place clearer |
| **Wrong** | The most serious: they will look for a long time in the wrong place. Give a way across from there, or move the thing | They have no idea: the page lacks a clue |

- A heat map shows where, not how many. Give the numbers with it, and never colour alone.
- No general pass mark. Set the limit before the test by what a wrong start costs, or compare with the present version.
- Two versions: different people `ux_stats.py compare-rates`, the same people `paired-rates`. "Not shown" is not "the same".
- Look at the task before blaming the page: did a word in it lead there?

**Report** for each task: the task word for word, the picture with the right areas, n, share with interval, the two most frequent wrong places with what people expected there, one change, and what the test cannot say.

## Limits to state
- **A right first click is no success.** An often quoted study found 87 % of tasks done after a right first click and 46 % after a wrong one. This goes together; it does not prove that repairing the click repairs the task, since easy tasks have both. Do not promise these figures for another product.
- **A picture is not the product.** In a comparison of clicks on pictures and on five live home pages the shares differed by about 5 to 7 points on average, but for single areas by up to 40, mainly where the live page had menus that open under the pointer or changed its layout.
- It does not test people who use a screen reader or a keyboard: a picture gives them nothing. Test the way in with them on a working page.

**Sources:** the 87 and 46 per cent, and time and sureness as measures: Jeff Sauro, "Getting the first click right", MeasuringU, which quotes the study; the study itself was not read. Pictures against live pages: MeasuringU, "Do click tests predict live site clicks?" (130 people, 2023). Five tasks at most, about 30 people, asking what they expected: GitLab Handbook, "First click testing for navigation". The table of sure and unsure is our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
