# Work in Figma: scenarios

`cases.json` holds ten scenarios with what has to be true afterwards. Three kinds of evidence are kept apart:

| Kind | What it shows | State on 28 December 2026 |
| --- | --- | --- |
| **Script on readings made by hand** | the check finds planted faults and leaves a sound file alone | run on every push: `test_figma_qa.py` |
| **Decision only** | what an assistant would do and say, with a described connection | by hand, stored under `evals/results/` when run |
| **Real file** | layers were written, read back and compared | **partly run** on 30 December 2026, see below |

## The real file of 30 December 2026
Made for this test with invented content: three pages, five booking screens with a component set, variables in two modes and links, one page of 60 rows. Thirteen faults were planted and written down before the first check.

| Tried | Before | After the correction |
| --- | --- | --- |
| Read a whole page (`figma_read.js`) | stopped: 91 218 bytes, 64 000 are allowed | in parts; six parts together give the same layers as one pass |
| Read five screens | a text of two styles was reported as "no style" | right |
| Judge them (`figma_qa.py`) | screens moved on the canvas counted as changed; one careless screen disappeared among good ones | the reading is stored as `readings/booking.json` and judged on every push by `check_real.py` |
| All variables with their modes | no script; the tool at hand gives one mode | 23 of 23; the pair that fails only in dark was found once the pairs were named |
| Inventory, comparison of two versions, flow | written by hand; a colour changed together with a new name was not reported | taken by script; every change made was reported |

**Not run:** writing a token plan into the file, a review page with copies, libraries used from another file, a link to a frame that was deleted (deleting through code took the link along), playing the prototype. An assistant other than the one that wrote the corrections has not used them.

A scenario counts as run in a real file only with the reading made in that file. The reading holds names of layers and texts: only invented material is stored here, without the address of the file.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
