# What can be compared, and with what

## Four questions, kept apart
| Question | Here? |
|---|---|
| Is the design good? | no: `xnm-visual-design-review`, `xnm-heuristic-evaluation`. A wish goes to the designer, never into the defect list |
| Is it built as approved? | yes |
| Does it do what it should? | what was tried, or what pictures and recordings show: `xnm-browser-check` for web pages |
| Can it be accepted? | `acceptance.md`. A recommendation; people accept |

## The baseline first
Which design, which version, approved by whom · which build · window, density, theme, language, role, state, data. Different window, theme, language, state: **not compared one to one**; say which picture is needed. What holds all the same (a wrong word, a missing part) can be told. Build ahead of the approved version, two documents that contradict each other: no defect and no pass, a question to the owner, with both sources. The same difference in many products, or no telling which side leads: `design-and-code.md` in the references of `xnm-design-system-governance`.

**No defect:** letters drawn a little thinner or sharper, another density, other names, amounts and dates, a deviation with a name under it and a date until when. An agreed deviation is told as agreed.

**The design says nothing** about a state the service has: a question to design, with what a person sees now. A picture that is missing is "not verified", not "missing in the build".

## With pictures
`python scripts/image_compare.py design.png build.png --out diff/ --mask masks.json --conditions conditions.json` refuses pairs that do not fit, leaves masks out, joins differences into places and writes a draft of findings. **Look at every place:** the script finds that something differs, not what and whether it matters. Then level, expected and actual are filled in, noise is thrown out, and `python scripts/annotate.py diff/findings.json --out report/` draws the numbers on a copy. No Pillow: side by side by eye, and say so. No percentage of likeness.

Values (size, colour, family) come from the page, the file or the script. From a picture "about". **A photograph** of a display: texts, order, missing parts. No colour, no size, no sharpness. **A recording:** count frames and say how long one lasts; the touch has to be seen. Start of the answer and length of the movement are two things. A curve is seldom to be seen.

**Phone apps by pictures:** bars of the system, keyboard over fields, larger letters, turned. Nothing was tried on a device unless it was.

**Live pages:** only test environments and test data. No order, payment, message or deletion on a real one. A sign-in is the user's to do.

## A finding
Number · screen, state, window · expected, with where that stands · actual · place in the picture · severity · what to change · how sure.
- **One cause, one finding,** with all its places. A wrong token on many screens is one. Things that may come from one cause (a font that did not load, and texts that overflow) are linked as "perhaps" and looked at again after the first is mended.
- **Severity** by consequence: S0 blocks, loses or endangers · S1 a main task is hard or misunderstood · S2 noticeable · S3 small · S4 a wish. In the levels of the other skills: S0 C, S1 M, S2 and S3 m, S4 no fault. When it is mended is another column.
- **Cause and owner** are guesses until somebody has looked at more than a picture. Say what would tell them apart.

## What belongs into the list of cases
Per screen: states the service really has (what it answers, not every code there is), longest and empty content, windows, theme, languages, keyboard, coming back, no right. All begin with "Not tested".

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
