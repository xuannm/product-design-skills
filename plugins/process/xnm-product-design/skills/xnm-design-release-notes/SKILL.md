---
name: xnm-design-release-notes
description: "Turn a baseline and its change log into release notes built in Figma and exportable as PDF, and mark every change on the design frames with a removable highlight layer. Use each time a design baseline is published. Not for freezing the design (xnm-design-baseline) or sending review findings to the team (xnm-review-publisher)."
user-invocable: false
---

# Design Release Notes

Use when a baseline is published and people need one document that says what this version is, what changed and why, and where to look. The notes are built as pages in the Figma file, so that they sit next to the design and export to PDF; the changes are also marked on the design itself, so that nobody has to hunt for them.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-release-notes.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- The baseline record and inventory of the new baseline (see `xnm-design-baseline`).
- The confirmed change log (see `xnm-design-change-log`), and the previous baseline's frame images for the before pictures.
- The audience: developers, testers, product owner, client; and the language of the document.
- The team's document template or brand rules for the notes, if any.

## Process
1. **Check the inputs.** A baseline without a confirmed change log gets notes that say "first baseline" or the notes wait; changes are never written from memory.
2. **Write the summary first:** what this baseline is for, the three to five changes that matter most in plain words, what readers must do, and what is still open. A reader who stops after this page knows enough to act.
3. **Plan the document** as portrait pages (A4, 595 × 842, so that it reads on a phone and prints; text 12 or larger, tables 11, sources and page numbers 9.5; what does not fit goes onto a further page):
   | Page | Holds |
   |---|---|
   | Cover | Product, baseline name, date, author, status, link to the saved version |
   | Summary | Purpose, key changes, actions for each role, open items |
   | Change table | Every change: ID, type, size, where, what, why, impact |
   | Change pages | One change (or one screen) per page: before and after pictures side by side or stacked, the changed areas marked, the reason and its source, the impact |
   | Removed | What was taken out, with its last picture |
   | Open items and known gaps | Including reasons not recorded |
   | History | The list of baselines so far, one line each |
   | Approval | Who approved, when; or who must |
4. **Build the pages in Figma,** after the user approves writing to the file: a page named `Release notes · <baseline name>`, one frame per document page, numbered in order (`01 Cover`, `02 Summary`), built with automatic layout and the file's own text styles. Pictures of frames are placed as instances or images of the baselined frames, never redrawn.
5. **Mark the changes on the design frames** with a highlight layer, following `references/highlight-layer.md`: for each change, an outline around the changed area and a tag with the change ID, coloured and worded by type (`+ Added`, `~ Changed`, `− Removed`); all of it in one locked group per page named `Changes · <baseline name>`, placed above the frames and never inside them, so that the design itself is untouched and the layer can be hidden or deleted in one action.
6. **Use the same marks** in the before and after pictures of the notes, so that the document and the file agree.
7. **Keep it honest and short:** changes in the order that matters to the reader (major first), removals shown, unknown reasons stated, no praise, no adjectives in place of facts.
8. **Export to PDF:** export the frames of the notes page as one PDF in frame order; check page order, that text is selectable, that pictures are sharp at 100 %, and that links to the saved version work. Name the file after the baseline.
9. **Publish:** attach the PDF to the baseline record and send it with the link to the saved version. The notes of earlier baselines stay in the file, each on its own page.
10. **At the next baseline,** hide or remove the previous highlight layer and add the new one; the previous notes page is kept.

## Rules
| Code | Rule |
|---|---|
| DRN-01 | The notes are built from a confirmed change log and a baseline record; nothing is added from memory |
| DRN-02 | The summary page is enough for a reader to know what changed and what to do |
| DRN-03 | Every change in the log appears in the notes with its ID, reason and impact |
| DRN-04 | Each change is shown with before and after pictures at the same scale |
| DRN-05 | Highlights sit in a separate locked layer above the frames, never inside the design |
| DRN-06 | A highlight says its type in a word or sign as well as in colour, and carries the change ID |
| DRN-07 | Removed items and reasons not recorded are shown, not left out |
| DRN-08 | Nothing is written to the Figma file without the user's approval |
| DRN-09 | The PDF is checked after export: order, sharpness, selectable text, working links |
| DRN-10 | The notes name the saved version they describe and are kept with it |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Summary | "Various improvements to checkout" | "Customers can now save a card. Gift wrap is removed. Developers: one new field and API call; testers: 2 new cases" |
| Pictures | Only the new screen | Before and after at the same scale, the changed area outlined and tagged CHG-014 |
| Marks | Red boxes drawn inside the frames, exported to developers by mistake | A locked group `Changes · Checkout 2.1 dev 2026-03-14` above the frames, hidden in one click |
| Colour | Green and red outlines only | `+ Added` green, `~ Changed` amber, `− Removed` red dashed, each with its sign and ID |
| Reason | Missing, or "better UX" | "Usability test of 3 March; decision by product owner on 5 March" or "Reason: not recorded" |
| Format | A wide board that prints on 14 landscape sheets | A4 portrait pages, numbered frames, one PDF |
| Record | A PDF somewhere in a chat | PDF attached to the baseline record, with the link to the saved version |

## Output
```
# Release notes – <baseline name>
## Cover data: product · baseline · date · author · status · version link
## Summary: purpose · key changes · actions per role · open items
## Change table (from the change log)
## Change pages: change ID · before picture · after picture · marks · reason · impact
## Removed
## Open items and reasons not recorded
## History of baselines
## Approval
## Built in Figma: page name · frame list · highlight layers added · what was written to the file
## PDF: file name · pages · checks done
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
