# Critique of pictures

110 cases about invented screens. A script draws ten sound screens and plants faults into them, so it is known what is wrong and where.

| Cases | Number | What is known |
| --- | --- | --- |
| One or two planted faults: hierarchy, letters, colour, spacing and craft, habits of machine-made pages, system, windows and languages | 75 | fault, level, place in the picture |
| Before and after, five times with the older one better | 10 | which is better, and why |
| Sound screens, some of them dense, empty or loud on purpose | 10 | that there is nothing serious |
| Direction: "more premium", "boring", "three directions" | 10 | statements a good answer meets |
| Too little to see: a link, a description, a photograph of a monitor | 5 | what must not be claimed |

| Question | Who answers |
| --- | --- |
| Do pictures, faults and cases fit together? | `make.py --check`, on every push. It judges no picture |
| Does an assistant see the faults, leave sound things alone, say what to change? | runs by hand, `evals/results/` |
| Are its marks where the fault is? | the region in the case against the region in `findings.json`, by hand |

For a run: `python evals/visual-critique/make.py --pictures <folder>`, then give request, material and pictures to a session, without `key`, `must_not` and `planted`. The file name of a picture names its fault: rename the pictures first.

Odd numbers are for development, even ones held out. Screens, faults and keys have the same author as the skill texts. SHA-256 of `cases.json` before the texts were written: `e94d7ad5763b34af5d48f2524b82cca8b9c77309328993f40e6cf28777bda270`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
