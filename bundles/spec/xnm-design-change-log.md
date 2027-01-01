# xnm-design-change-log

> List what changed in a Figma design between two baselines and record, for each change, what, where, why, who asked and what it affects. Use after a new baseline, before release notes. Not for freezing the design itself (xnm-design-baseline), the reasoning behind one design choice (xnm-design-decision-record), interface text changes for translators (xnm-change-detection) or a build compared with the design (xnm-design-build-parity).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Change Log

Use when a design has a new baseline and everyone downstream asks the same question: what is different, and do I have to do anything? The change log answers it once, for all of them, with facts read from the file and reasons supplied by people.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-change-log.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- The inventories of the previous and the new baseline (see `xnm-design-baseline`). Without a previous inventory there is nothing to compare: record the new baseline as the first one.
- Where reasons live: comments in the file, tickets, review findings, meeting decisions, requirement changes.
- The specification and its requirement IDs, if one exists, and the translation file if the product is localised.

## Process
1. **Compare the inventories** with `scripts/inventory_diff.py old.json new.json changes.json`. It matches frames by node ID and lists frames added, removed, renamed, moved or resized; texts added, removed or changed; components added or removed; links added or removed; and frames whose picture differs although no text, component or size does. A frame with such a change can hide a second one that is only seen, such as a colour: look at both pictures of every changed frame. What one inventory did not record is not compared. A check that could not run is printed under "Not checked" with the reason: copy those lines into the report, never count them as passed. Without a tool that runs code, compare the two inventories by hand in the same order.
2. **Look at every reported frame,** before and after side by side. The comparison finds that something differs; a person, or the assistant looking at both images, says what the difference is to a user.
3. **Group the raw differences into changes.** One change is one decision, however many nodes it touched: "Added a saved-card option" is one change covering a new checkbox, a new text and a taller frame. Give each change an ID that is never reused: `CHG-001`, `CHG-002`, continuing across baselines.
4. **Classify each change:**
   | Type | Meaning |
   |---|---|
   | Added | A screen, state or element that did not exist |
   | Removed | Something taken out |
   | Flow | The order of screens or where an action leads |
   | Behaviour | What happens on an action, a rule, a state |
   | Layout | Position, size, spacing, structure |
   | Content | Wording, labels, images |
   | Visual | Colour, type, icon, style with no change of meaning |
   | Housekeeping | Renames, moves, component swaps with no visible effect |
5. **Record the reason** for each change, with its source: a requirement (`REQ-`), a review finding, a test result, a decision with date and decider, a defect. The reason is taken from a source or asked from the designer; it is never inferred from the picture. A change with no reason found is recorded as `Reason: not recorded`, and listed for the designer to complete.
6. **Record the impact:**
   | For | Question |
   |---|---|
   | Development | Does built or planned work change? |
   | Test | Which test cases are new or outdated? |
   | Specification | Which requirements or use cases must be updated? |
   | Translation | Which strings are new or changed? |
   | Other designs | Which other screens or platforms share this and must follow? |
   Give each change a size: `major` (flow, scope or behaviour changes; work already done is affected), `minor` (contained in one screen), `none` (housekeeping).
7. **Check completeness:** every difference the comparison reported belongs to a change or is listed as housekeeping; nothing is dropped because it looked small.
8. **Have the designer confirm** the list: reasons, groupings and anything changed on purpose that the comparison could not see (a prototype interaction, a variable value).
9. **Hand the log** to `xnm-design-release-notes`; update the specification with `xnm-spec-writer` and the traceability with `xnm-spec-traceability` where changes touch requirements.

Rules, branches and criteria of flow boards are compared from the file of the flows, with the tests to run again: `flow-specs.md` in the references of `xnm-figma-production`. This skill compares the drawn screens.

## Rules
| Code | Rule |
|---|---|
| DCL-01 | Changes are found by comparing two inventories, not from memory |
| DCL-02 | Every reported difference is accounted for: in a change or as housekeeping |
| DCL-03 | Each change has a permanent ID, a type, the frames and node IDs concerned, and before and after |
| DCL-04 | Each reason has a source; a missing reason is written as not recorded, never invented |
| DCL-05 | Impact is stated for development, test, specification and translation, even when it is none |
| DCL-06 | One decision is one change; unrelated edits are not merged into one entry |
| DCL-07 | Removed screens and elements are listed as prominently as added ones |
| DCL-08 | The designer has confirmed the log before it is published |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Source | "I think we changed the payment screen" | Comparison of two inventories: 11 differences in 5 frames |
| Entry | "Updated checkout" | "CHG-014 · Added · Payment (12:34): option to save the card for next time" |
| Grouping | One row per node: checkbox added, text added, frame resized | One change, with the three differences listed under it |
| Reason | "Improved UX" | "Usability test of 3 March: 4 of 6 participants asked to save the card. Decision by product owner, 5 March" |
| Unknown reason | A plausible reason made up | "Reason: not recorded. To be completed by the designer" |
| Impact | Not stated | "Dev: new field and API call. Test: 2 new cases. Translation: 1 new string. Spec: REQ-PAY-012 added" |
| Removals | Not mentioned | "CHG-016 · Removed · Gift wrap screen (1:30). Reason: dropped from scope, decision of 1 March" |

## Output
```
# Design change log – <previous baseline> → <new baseline>
## Summary: counts by type and size · what a reader must do
## Changes
| ID | Type | Size | Where (page · frame · node ID) | What changed (before → after) | Reason and source | Requested by | Impact: dev · test · spec · translation |
## Housekeeping (no visible effect)
## Reasons not recorded (for the designer)
## Not detectable by comparison, confirmed by the designer
## Follow-up: specification, traceability, translation
```

---

## File: `scripts/inventory_diff.py`

```python
#!/usr/bin/env python3
"""Compare two baseline inventories and list what changed.

Usage:  python inventory_diff.py old.json new.json [changes.json]

The inventories follow the format of the xnm-design-baseline skill (references/inventory-format.md). Frames are matched by node ID.
The script prints a Markdown table and, with a third argument, writes the same list as JSON. It reports facts only: what was added,
removed or altered. What one
of the inventories did not record for a frame is not compared: it is listed under "Not checked". Why something changed, and what it affects, is for people to add.
Only the Python standard library is used.
"""
import json
import sys
from collections import Counter


def load(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data, {f["id"]: f for f in data.get("frames", [])}


def diff(old, new):
    changes = []

    def add(kind, frame, detail, before="", after=""):
        changes.append({"kind": kind, "frame_id": frame["id"], "frame": frame.get("name", ""), "page": frame.get("page", ""),
                        "detail": detail, "before": before, "after": after})
    for i, f in new.items():
        if i not in old:
            add("frame added", f, "new frame")
    for i, f in old.items():
        if i not in new:
            add("frame removed", f, "frame no longer in the baseline")
    for i in sorted(set(old) & set(new)):
        a, b = old[i], new[i]
        if a.get("name") != b.get("name"):
            add("frame renamed", b, "name", a.get("name", ""), b.get("name", ""))
        if (a.get("page"), a.get("section")) != (b.get("page"), b.get("section")):
            add("frame moved", b, "page / section", "%s / %s" % (a.get("page", ""), a.get("section", "")),
                "%s / %s" % (b.get("page", ""), b.get("section", "")))
        if (a.get("width"), a.get("height")) != (b.get("width"), b.get("height")):
            add("frame resized", b, "size", "%s × %s" % (a.get("width"), a.get("height")), "%s × %s" % (b.get("width"), b.get("height")))
        both = lambda key: a.get(key) is not None and b.get(key) is not None          # recorded on both sides
        ta, tb = (a["texts"], b["texts"]) if both("texts") else ({}, {})
        for n in sorted(set(ta) | set(tb)):
            if n not in ta:
                add("text added", b, "text node %s" % n, "", tb[n])
            elif n not in tb:
                add("text removed", b, "text node %s" % n, ta[n], "")
            elif ta[n] != tb[n]:
                add("text changed", b, "text node %s" % n, ta[n], tb[n])
        ca, cb = (Counter(a["components"]), Counter(b["components"])) if both("components") else (Counter(), Counter())
        for name in sorted(set(ca) | set(cb)):
            if ca[name] != cb[name]:
                add("component added" if cb[name] > ca[name] else "component removed", b, name, "× %d" % ca[name], "× %d" % cb[name])
        la, lb = (set(a["links"]), set(b["links"])) if both("links") else (set(), set())
        for target in sorted(lb - la):
            add("link added", b, "leads to %s" % target, "", target)
        for target in sorted(la - lb):
            add("link removed", b, "no longer leads to %s" % target, target, "")
        touched = any(c["frame_id"] == i and c["kind"].split()[0] in ("text", "component") or c["frame_id"] == i and c["kind"] == "frame resized" for c in changes)   # a new name or link does not change the picture
        if not touched and a.get("image_hash") and b.get("image_hash") and a["image_hash"] != b["image_hash"]:
            add("visual change", b, "the picture differs and no text, component or size does: compare the two images")
    return changes


def not_compared(old, new):
    """What could not be compared, because one of the inventories does not record it, and for which frames."""
    out = []
    for key, what in (("texts", "texts"), ("components", "components"), ("links", "links"), ("image_hash", "picture (image_hash)")):
        ids = [i for i in sorted(set(old) & set(new)) if old[i].get(key) in (None, "") or new[i].get(key) in (None, "")]
        if ids:
            out.append("%s of %d frames, not recorded in both inventories: %s%s"
                       % (what, len(ids), ", ".join("%s (%s)" % (new[i].get("name", ""), i) for i in ids[:5]), " …" if len(ids) > 5 else ""))
    return out


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    old_data, old = load(sys.argv[1])
    new_data, new = load(sys.argv[2])
    changes = diff(old, new)
    print("# Changes from %s to %s\n" % (old_data.get("baseline", "old"), new_data.get("baseline", "new")))
    print("%d frames before, %d after, %d differences in %d frames.\n"
          % (len(old), len(new), len(changes), len({c["frame_id"] for c in changes})))
    print("| # | Kind | Page | Frame | Node ID | Detail | Before | After |")
    print("|---|---|---|---|---|---|---|---|")
    for n, c in enumerate(changes, 1):
        print("| %d | %s | %s | %s | %s | %s | %s | %s |" % (n, c["kind"], cell(c["page"]), cell(c["frame"]), c["frame_id"],
                                                         cell(c["detail"]), cell(c["before"]), cell(c["after"])))
    unchecked = not_compared(old, new)
    if unchecked:
        print("\n## Not checked\n")
        for line in unchecked:
            print("- not checked: " + line)
    if len(sys.argv) == 4:
        with open(sys.argv[3], "w", encoding="utf-8") as fh:
            json.dump({"from": old_data.get("baseline"), "to": new_data.get("baseline"), "changes": changes}, fh, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    try:
        main()
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as why:
        print("The file cannot be read: %s" % why)
        sys.exit(2)
    except (KeyError, TypeError, AttributeError) as why:
        print("The file does not have the expected form: %r" % why)
        sys.exit(2)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
