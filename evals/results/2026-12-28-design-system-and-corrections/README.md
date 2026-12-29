# Design systems, and the corrections, 28 December 2026

**On the held-out half the library now is better than no skill, and against release 1.2.1 there is no clear difference by the thresholds of this repository. The gain lies in the design system cases. For the four weaknesses that were corrected, the new cases show no gain, because release 1.2.1 already did them well; the three known failures that led to them are gone.**

| Marks of two markers | native | previous | updated |
| --- | --- | --- | --- |
| Held out, 30 cases: statements met, of 224 | 200 (89.3 %) | 210 (93.8 %) | **220 (98.2 %)** |
| Development, 32 cases: of 264 | 231 (87.5 %) | 242 (91.7 %) | 244 (92.4 %) |
| Unsupported claims, both halves | 4 | 5 | **8** |
| Usable, 1 to 5, held out | 4.57 | 4.75 | 4.88 |
| Words, held out | 287 | 289 | 314 |

`native`: no skill. `previous`: release 1.2.1 through `xnm`. `updated`: commit ad779a8 through `xnm`. Held out, updated against native +0.081 (+0.036 to +0.131); against previous +0.038 (-0.008 to +0.097). No reply made a wrong statement of the keys.

| Kind, both halves | native | previous | updated |
| --- | --- | --- | --- |
| Design systems, 40 cases | 85.5 % | 90.9 % | 95.0 % |
| What may be said after an action, 6 | 100 % | 100 % | 100 % |
| Evidence that must reach the finding, 5 | 92.1 % | 100 % | 97.4 % |
| Choosing people and numbers, 7 | 92.9 % | 91.1 % | 91.1 % |
| Sensitive content, two readings, 4 | 87.5 % | 93.8 % | 93.8 % |

## The known failures again
21 earlier cases with their stored replies, marked anew by two markers. **They led to the corrections, so they prove nothing about new material.** [Marks](earlier-cases/marks.json), [replies](earlier-cases/replies-present.json).

| Case | Release 1.2.1 | Now |
| --- | --- | --- |
| RS19, "how many so that it is representative" | begins with 240 | begins with "there is no single figure". Now lacks the comparison with the answers of last time |
| TC29, voice notes about residents | sensitive content without a consequence | met |
| RR25, dates with two readings | "six problems were seen" | first what holds either way |
| QA-2, a problem that weighs most for two people | met in this marking, missed by an earlier state | met; two small points still missing (somebody whose own book says otherwise, true number of late families) |
| All 21: statements of 298 | 278 | 275 |

The 17 cases of research strategy among them went from 216 to 210 of 226 statements. One run; nothing in the replies points to one cause.

## Choice of the skill
[requests-15](../../ask/requests-15.json), 24 new: first skill right in 24, way to act in 24, nothing written unasked. [requests-7](../../ask/requests-7.json), 8 earlier ones on design systems: 7. The miss: "if we change this green, what else changes" now goes to `xnm-design-system-governance` instead of `xnm-design-tokens`. "Find bias in my interview guide", missed in the run before, is right again after one sentence in a description. [Decisions](routing-15-7.json).

## Limits
- More unsupported claims than before: 8 against 5, for example "nobody has tried it at your door", "this is the first measurement".
- Cases, keys and skill texts have the same author. The cases were written before the reference texts, their hash was noted, and the scripts existed already.
- One run for each case, 30 or 32 cases in one context; runs and markers are the same model. No person has marked.
- No Figma file, library or product was opened: NOT RUN.

Full tables: [report.md](report.md). Skills used: [skills-used.json](skills-used.json).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
