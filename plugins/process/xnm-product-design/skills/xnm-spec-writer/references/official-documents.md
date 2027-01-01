# The official documents: UX and UI

Read this when an agreed design is to be released as documents that other teams build, test and translate from. The screens are finished first (WF-13 of `xnm-design-workflows`); a document does not settle what the design left open.

**Contents:** Two documents · What stands in both · Before the release · Releasing · Form

## Two documents, one truth
| | UX document | UI document |
|---|---|---|
| Answers | What happens, when and why | What it looks like, exactly |
| For | Engineering, test, product, translation | UI production, front end, test |
| Holds | Purpose and scope · who and when · the flow with every branch · each screen with its states, rules, conditions and limits · what happens when something fails · texts with IDs · what is locked or hidden when | Each screen in every state and theme · parts used, with variant · styles and variables by name · sizes, spacing and behaviour where a part does not say them · pictures, icons, motion · what changes with size and language |
| Is the source for | behaviour, texts | appearance |

**Say each thing once.** The UI document names the screen ID and points to the behaviour; it does not tell it again. Where the two differ, the table says which one holds. A placeholder in the UI document is allowed for a text that lives in the UX document, with its ID: then nobody takes it for the text.

## What stands in both
- **First page:** name, version, date, status, who released it, what it holds for (products, markets, versions of the software).
- **History:** version, date, what changed, why, who. The newest first.
- **List of the screens** with IDs, and where each stands in the other document.
- **Open points** with the person who can close them. An official document may have open points; hidden ones it may not.

## Before the release
| Check | By |
|---|---|
| Every screen and state of the UX stands in the UI, and the other way round, under the same ID | `xnm-spec-traceability` |
| No placeholder, no draft, no "Label" left, except texts that point to their ID | search in both files, also inside components |
| Same words for the same thing; English without faults | `xnm-writing-review` |
| Parts and values come from the system | `xnm-design-system-lint` |
| Forgotten cases | `xnm-abnormal-case-finder` |
| Requirements that can be tested | the rules of this skill |

What fails is mended or stands under the open points. A rule of the market, the law or safety is confirmed by the people responsible, by name.

## Releasing
Freeze it (`xnm-design-baseline`), write what changed since the last one (`xnm-design-change-log`, `xnm-design-release-notes`), hand the texts to translation. "Released" is said by a person. After that: "After the release" in `topic-life.md` of `xnm-design-workflows`.

## Form
Where the team keeps its documents. In the design file: pages by `document-pages.md` and flows by `flow-specs.md` of `xnm-figma-production`. As a document: the templates of this skill. Parts that are only for work (trials, old versions, notes) do not stand in an official document.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
