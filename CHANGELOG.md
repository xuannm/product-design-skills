# Changelog

Versions have three numbers: the last for corrections, the middle when something is added that you can call or fill in, the first when something is removed, renamed or answers differently on purpose.

## 1.0.1 (2026-12-29)

**Checking a build, recommendation for acceptance:** two corrections in the workbook and in `qa_book.py`.

- **Every open S0 now blocks.** Before, one that was entered as a place of a milder or closed defect, or whose Root named itself, went round in a circle or was missing from the list, could be left out, and the result could read "Ready for acceptance". Such a Root is now reported by name.
- **The workbook and the script say the same.** The first sheet did not look at a missing design or build, a retest without evidence, a failed gate and other entries to put right. Now it does, and shows them.

**What to do:** a workbook made before this version keeps its old formulas. Move the rows into a new one, or take the recommendation from `qa_book.py summary`. The result can be stricter than before: a place counts by itself when it is worse than its cause or when the cause is closed, and Root has to name the cause itself.

## 1.0.0 (2026-12-29)

First release under this address: one plugin, `xnm-product-design`, for the whole of product design, from research and requirements through strategy, interface and visual design, design systems, Figma files and prototypes to product texts, review, specification, handover and the check of a build.

- **One start:** `xnm` takes a request in plain words, in any language, and chooses the skill. Alone it shows a short menu.
- **Your own files:** voice, research, design system, technical facts and open defects can stay in Excel, CSV or JSON of your project. Nothing is written without your yes.
- **Packs** for fintech, e-commerce, health, SaaS, law and privacy, used on top of a general skill.
- **Translation** is a library of its own, optional: [Texts in several languages](docs/localization.md).

Numbering started again at 1.0.0 with this repository, on 29 December 2026. Higher numbers in stored reports, up to 1.3.1, belong to a private repository before it.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
