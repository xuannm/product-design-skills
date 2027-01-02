# Changing a file that exists

1. **Say what will change,** as a list of layers with before and after, and what else will move. For a wish such as "shorten the title" this is one line. Go on when the user asked for exactly this; ask when the change reaches a component used elsewhere, a library, or more than was named.
2. **Way back first.** A named version, or a copy of the frame beside it, or the old values in the answer. Say which. Without any of them: only small changes whose old values are listed.
3. **Read before:** `scripts/figma_read.js` for the frames, kept as `before.json`. Compare its date with the last look: others may work in the file. What changed since is not overwritten.
4. **Change the layers by their IDs.** Text: load its present font first and keep mixed formats. A value that hangs on a variable stays on it. No detaching of instances to get a change through: set the property, or say that the component does not allow it.
5. **Read after** and compare:
   `python scripts/figma_qa.py compare before.json after.json --allowed 12:30,12:41`
   When a reading came in several answers, put them together first: `python scripts/figma_qa.py join before.json part-1.json part-2.json`.
   What is `outside` and more than moved is put right or told.
6. **Look at the picture** of each frame that changed, and of one that uses the same component.

## From comments in the file
Read the open comments of the page with their place, also without being asked when the talk comes back to a file that was handed over; each gets a line: done, done another way, advised against, question. What is new, what stands at the pin and what has no line yet: `scripts/figma_comments.py` and `scripts/deck_look.js`, steps in `review-deck.md`. Resolving or answering in the file needs the user's yes. The whole loop: `topic-life.md` of `xnm-design-workflows`.

## Summary for the owner
| Layer | Before | After | Moved with it |
|---|---|---|---|

Then: not touched, how to go back, open questions. "Everything else is as before" only with the number of layers compared.

## When it is not a change but a repair
Broken links, missing fonts, detached parts found on the way are listed, not mended on the side.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
