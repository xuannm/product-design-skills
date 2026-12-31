# Design and code: one system in two forms

Read when both sides exist and part from each other, or before saying which one leads. Comparing files: `token_bridge.py compare` (`xnm-design-tokens`), `component_tool.py compare` (`xnm-component-spec`). Comparing pictures of a build: `xnm-design-build-parity`.

## 1. Who leads is decided for each kind of fact
"Figma is the source of truth" or "code is" are both wrong as a whole. Lead belongs where the fact is decided **and** can be checked.

| Fact | Usually leads | Not when |
|---|---|---|
| Values of tokens | one neutral file; both sides are written from it | a single team: the side that changes them daily, with an automatic way to the other |
| Names of parts, properties, values | the written contract (`component-contract.md` of `xnm-component-spec`) | the part already ships: code, since others build on its names |
| Look of each state | design | rendered text, native parts: the platform |
| Behaviour, keys, focus, timing | the contract, proved in code | |
| Role and name for assistive technology | the contract; design writes what is not visible | |
| What is in the product today | code that is released | |
| What is agreed for tomorrow | design marked with its version | |

One fact, one lead, one direction. **Both directions** only with a rule for the case that both changed. A lead nobody can check is a wish.

## 2. The table of names
One row for each part: name in design, name in code, lead, version on each side, properties (same word or "only here, because"), slots, status, last compared on. It holds the differences that are *intended*. Everything not in it that differs is drift. A link from a design part to its code shows people and tools the right part; **it does not check that both agree**.

## 3. They differ: which side is right?
Do not ask "design or code", ask what was decided last and why.

| Seen | Likely | Do |
|---|---|---|
| code differs, design newer | not built yet | plan with a version; until then design shows both |
| code differs, code newer | repaired in code: real text, accessibility, platform | look for the reason; often design has to follow |
| both changed since the last comparison | two decisions | bring both reasons to the owner; no mean value |
| only one value of a series differs | slip | repair |
| the same difference in all products | the contract is not buildable, or not known | change the contract |
| nobody knows | | decide anew by the need, and write it down |

**Never repaired silently towards design:** a difference in code that serves contrast, focus, larger text, a name for screen readers, or the platform's own behaviour.

**Severity by consequence,** not by distance in pixels: misleads or shuts out > other behaviour under the same name > breaks in a theme or language > visible beside its neighbour > only measurable.

## 4. What one side cannot say
| Design tools show badly | Say it as |
|---|---|
| behaviour over time, focus, keys | table in the contract |
| content that grows | shortest and longest case, rule for wrapping |
| values between two windows | least, greatest, what grows |
| order for reading | numbers |
| platform's own control | a stand-in, marked as such; never judged by its pixels |

| Code hides | Say it as |
|---|---|
| why a value is so | description of the token |
| which combinations are meant | list of those allowed |
| which old forms still work | status |

Do not force likeness where the tool cannot do it: a library in Figma with 300 variants, so that it "has everything the code has", is worse for its users.

## 5. Keep it from happening again
In rising cost; stop at the first that is enough:
1. **One source, written out** to both sides: values cannot part.
2. **Names compared by a script** before a release: only missing, extra, renamed.
3. **Pictures compared** for the parts in all states and themes, with the approved ones.
4. **"Done" includes both:** a change is finished when design, code, words and table of names agree, or the open side has a day.
5. **A look at the products** now and then: parts can agree and still be used wrongly.

A gate stops only for what is certain (name gone, role missing, contrast under the limit). What needs eyes is shown, not stopped, or people learn to switch the gate off.

**Tracing back:** from a released part one can reach its contract, its design with version and the decision behind it; from a decision one can reach where it is built. More links than somebody keeps up are worse than few.

## 6. Tools that build from the system
Assistants and generators take what is written, not what everybody knows. For them the gaps count double: names that agree, "when not to use" in words, a list of allowed values, examples of whole compositions, deprecated parts marked as such. Check what comes out like the work of a new colleague: parts invented, raw values, right part for the wrong purpose.

## Good when
For any fact somebody can say who leads · intended differences are written down, others are found before users find them · two people sort the same difference into the same row of part 3 · nobody edits a written-out file by hand.

**Example (invented).** The field has a grey border in design, a darker one in code. History: darkened in June, because the design had 1.9 : 1 against white. So: design follows, the role gets the darker value in the source, both are written anew, the table shows "compared", and the check of pairs gets this pair, so that it cannot come back.

Sources, read on 31 December 2026: what the link between part and code does: [Figma, Code Connect](https://developers.figma.com/docs/code-connect). Ready only when design, code, documentation and kit are complete: [Carbon, component checklist](https://carbondesignsystem.com/contributing/component-checklist). What design files leave out: [GitHub](https://github.blog/engineering/user-experience/design-system-annotations-part-1-how-accessibility-gets-left-out-of-components/). Leads, reading of differences and order of means: our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
