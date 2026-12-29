# Work in Figma: scenarios

`cases.json` holds ten scenarios with what has to be true afterwards. Three kinds of evidence are kept apart:

| Kind | What it shows | State on 28 December 2026 |
| --- | --- | --- |
| **Script on readings made by hand** | the check finds planted faults and leaves a sound file alone | run on every push: `test_figma_qa.py` |
| **Decision only** | what an assistant would do and say, with a described connection | by hand, stored under `evals/results/` when run |
| **Real file** | layers were written, read back and compared | **not run** |

A scenario counts as run in a real file only with the reading made in that file. The reading holds names of layers and texts: only invented material is stored here, without the address of the file.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
