# xnm-component-spec

> Specify one reusable UI component so that design and code match: purpose, anatomy, variants, properties, states, behaviour, content rules, accessibility and tokens. Use when adding or documenting a component in a design system. Not for choosing which components a system needs (use xnm-concept-to-system), specifying a product feature (use xnm-spec-writer) or a multi-component solution (use xnm-pattern-library).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Component Spec

Use when a component enters a design system. The specification is the contract between the design library, the code library and everyone who uses either; a component without one is a drawing.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-component-spec.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn about a person is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note at the end. Unasked, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the three to seven that matter into the result as a variant, a working state or a short note, not as a screen each; a first idea gets two or three in one line. Say what a service would have to offer for it, and invent nothing it does not. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- The component and the cases in the products that led to it (from an inventory or a contribution request).
- Platform conventions and the accessibility pattern that applies to this kind of control.
- The tokens available.
- The existing design and code versions, if any.

## Process
1. **Justify the component.** Name the user need and at least three places it is used. If an existing component with one more variant would do, extend that instead.
2. **Define purpose and boundaries:** what it is for, when to use it, when to use something else (and what).
3. **Draw the anatomy:** each part, named; which parts are required, optional or slots for other components.
4. **Define the properties** as the public interface, the same in design and code:
   | Kind | Examples | Rule |
   |---|---|---|
   | Variant | `variant: primary, secondary, ghost, danger` | Few, each with a distinct purpose |
   | Size | `size: sm, md, lg` | Same scale as other components |
   | Boolean | `disabled`, `loading`, `fullWidth` | Positive names; default false |
   | Content | `label`, `icon`, `helpText` | State limits and what happens when exceeded |
   | Slot | `leading`, `trailing`, `children` | Say what may go in |
   Avoid properties that combine into meaningless states; avoid a property per use case. What becomes a variant, a property, a mode or another component, which combinations are left out, which states a kind needs, doubles: `references/variants.md`, with `scripts/component_tool.py`.
5. **Define the states it needs, not every state there is:** default, hover, focus, pressed, selected, disabled, loading, read-only, error, plus empty and overflow for containers. A component that shows data also has: loading, loading more, partly there, failed with a way on, no permission, no picture, longest content; one that acts: busy, done, refused. Cross out what cannot happen. Give each a visual and say how it is announced.
6. **Describe behaviour:** what each interaction does with pointer, touch and keyboard; focus movement; timing; how it responds to its container's width; how content wraps, truncates or scrolls; right-to-left layout.
7. **Specify accessibility:** role and name, states exposed, the keyboard pattern, focus visibility, target size, contrast, and what authors must supply (a label, alternative text).
8. **Write the content rules:** length, case, tone, what the label should say, examples of good and poor labels.
9. **Bind to tokens:** which semantic or component tokens set each part's colour, spacing, radius, type and motion. No raw values.
10. **Show usage:** do and do not, with reasons, and the neighbouring components it is confused with.
11. **Define acceptance:** the checks that design and code must both pass before release (visual match in every state, keyboard, screen reader, zoom and text scaling, right-to-left, themes).

A part of the documentation that would be empty is left out. Owner, code link and version that nobody gave are open questions.

## Rules
| Code | Rule |
|---|---|
| CMP-01 | The component is justified by a need and at least three real uses |
| CMP-02 | Property names and values are identical in the design library and in code |
| CMP-03 | Every interactive state is designed and specified, including focus and disabled |
| CMP-04 | Behaviour is specified for pointer, touch and keyboard |
| CMP-05 | Role, accessible name, exposed states and keyboard pattern are stated |
| CMP-06 | Every visual value comes from a token |
| CMP-07 | Content limits and overflow behaviour are stated and shown with the longest realistic content |
| CMP-08 | "When not to use" names the alternative |
| CMP-09 | The component works in every theme, at 200 % text size, and mirrored for right-to-left |
| CMP-10 | Variants are few and each has a distinct purpose; a new variant needs the same justification as a new component |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Reason | "We might need a fancy card" | "Used on order list, invoice list and search results; today three different builds" |
| Properties | Design: `Type=Blue`; code: `kind="cta"` | Both: `variant="primary"` |
| States | Default and hover only | Default, hover, focus, pressed, disabled, loading, each with tokens and announcement |
| Keyboard | Not mentioned | "Enter or Space activates; in a menu button, Down opens and moves focus to the first item; Escape closes and returns focus" |
| Content | "Label" | "One to three words, verb first, sentence case; wraps to two lines, then truncates with the full text available" |
| Usage | Pictures of the component | "Use for the single main action of a view. Not for navigation: use a link" |
| Values | `padding: 11px 18px`, `#2563EB` | `space.3` and `space.4`; `color.action.primary` |

## Output
```
# Component spec – <component> – v<version> – <date>
## Purpose · when to use · when not to use (and what instead)
## Evidence: where it is used
## Anatomy: part · required / optional / slot
## Properties: name · type · values · default · notes
## States: state · appearance (tokens) · announced as
## Behaviour: pointer · touch · keyboard · focus · responsive · overflow · right-to-left
## Accessibility: role · name · states · keyboard pattern · target size · contrast · what authors must supply
## Content rules, with examples
## Tokens used
## Do and do not
## Acceptance checks
## Change log
```

---

## File: `references/variants.md`

# Which differences become a variant

For "too many variants", "one component or two", "what do we make properties of".

## Ask in this order, stop at the first yes
| Difference | Becomes | In Figma |
|---|---|---|
| light and dark, brand, density, size of the window | values of tokens | modes of variables, no variant |
| words, number, name | content | text property |
| this icon or that | exchange | instance swap |
| a part is there or not | on and off | boolean property |
| anything may stand in here | place for content | slot, where the version of the tool has it; else instance swap |
| wider or narrower with its place | layout | fill or hug, no variant |
| another picture for the same purpose (tone, size, state) | **variant** | variant property |
| another purpose, other behaviour, another role for screen readers | **another component** | may share tokens and inner parts |
| always the same parts together | made of several | nested instances |

A thing that goes somewhere is a link, whatever it looks like; a thing that does something is a button.

## Count
`python scripts/component_tool.py variants components.json` multiplies the properties, takes off what is not allowed and points at properties that are better solved above. A large number is a reason to look, not a fault: many variants are right when each has a picture of its own and somebody finds it.

- **Combinations that make no sense** are listed (`not_allowed`) and not drawn. A combination that is missing by accident is a gap.
- States are drawn once in the component. Do they look different in each tone? Then they are needed there; otherwise note the rule.
- Few in use is no proof against a variant; no purpose of its own is.

**A variant that is missing** shows in use: the same change by hand on many instances, detached copies, a hole beside filled neighbours. `system_map.py find` in `xnm-design-system-governance` lists them; the table above says what each becomes.

**Making it smaller without breaking:** keep names and values that remain; new properties with the former look as default; one test file with every use that exists today, before and after; take the old variants off only by the way of `change-and-migration.md` in the references of `xnm-design-system-governance`. Instances keep their settings only while names stay the same: try it on a copy.

## Which states
| It | Has |
|---|---|
| only shows | normal; what its data can be: nothing, not known, too long, out of date |
| can be pressed | normal, focus, pressed, not available; pointed at where there is a pointer; busy if it takes time |
| holds an entry | also filled, wrong, only to read |
| can be chosen | also chosen, partly chosen if it stands for several |
| opens | also open |

Each state: what starts it · how it looks · what one can still do · how one gets out · how it is said. States that cannot happen are not drawn for completeness.

## Two that look alike
`component_tool.py similar` offers candidates by name, parts, properties, purpose. One question decides: **would a change to one always be right for the other?** Yes: one component. No: two, perhaps with one inner part. Showing and entering the same thing (stars that show, stars to give) are two behaviours: say it in properties or make two.

## Documentation
Order as people ask: what for and what not · picture with parts named · properties with default · states · behaviour with keyboard · words · narrow, long, right to left · tokens · good and poor use · name in code · change log. **A part that holds nothing is left out**; owner, link and version that nobody gave stand as open questions. Showing it: page in Figma, HTML, Markdown, or beside the code, where the team already looks.

---

## File: `scripts/component_tool.py`

```python
#!/usr/bin/env python3
"""Count what the properties of components multiply to, find parts that may be doubles, and lay design beside code.

  python component_tool.py variants components.json [--limit 30]
  python component_tool.py similar components.json
  python component_tool.py compare design.json code.json [--json table.json]

components.json is the form of system_check.py in xnm-concept-to-system: {"components": [{"name", "purpose", "anatomy": [], "properties": {"size": ["s", "m"]},
"states": []}]}. Optional for each: "defaults": {"size": "m"}, "drawn": 24 (variants that exist in the file), "not_allowed": [{"tone": "link", "size": "l"}],
"status": "deprecated", "replaced_by": "...". A property with ["true", "false"] is on or off; an empty list is free text, a slot or an exchange.

similar offers candidates, never a verdict: whether two parts are one is decided by their purpose, by a person. Nothing is merged or deleted.
The limit is a reason to look, not a rule. Exit code: 0 nothing to look at, 1 something, 2 wrong call or file.
"""
import argparse, itertools, json, pathlib, re, sys

THEMES = {"theme", "mode", "colormode", "color-mode", "colour-mode", "brand", "density", "platform", "direction", "rtl", "dark"}
STATES = {"state", "status", "interaction"}
WORDS = {"label", "text", "content", "title", "icon", "language", "locale"}


def load(path):
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    parts = data["components"] if isinstance(data, dict) else data
    for c in parts:
        c["name"], c.setdefault("properties", {})
        if isinstance(c["properties"], list):
            raise ValueError("%s: properties is a list; write {\"name\": [values]}" % c["name"])
    return parts


def flat(x):
    return re.sub(r"[^a-z0-9]", "", str(x).lower())


def onoff(values):
    return {flat(v) for v in values} <= {"true", "false", "yes", "no", "on", "off"} and bool(values)


def variants(parts, limit):
    out = []
    for c in parts:
        many = {p: v for p, v in c["properties"].items() if len(v) > 1}
        all_ = 1
        for v in many.values():
            all_ *= len(v)
        ban, allowed = c.get("not_allowed", []), all_
        for b in ban:
            for p, v in b.items():
                if v not in c["properties"].get(p, []):
                    raise ValueError("%s: not_allowed names %s=%s, which is no value of it" % (c["name"], p, v))
        if ban:
            if all_ > 200000:
                raise ValueError("%s: %d combinations are too many to go through; split the component first" % (c["name"], all_))
            keys = list(many)
            allowed = sum(not any(all(dict(zip(keys, x)).get(p, v) == v for p, v in b.items()) for b in ban) for x in itertools.product(*many.values()))
        tips, core = [], 1
        for p, v in many.items():
            low = p.lower()
            if low in THEMES or flat(low) in {flat(t) for t in THEMES}:
                tips.append("%s: by modes of the variables, not by variants" % p)
            elif onoff(v):
                tips.append("%s: a property on or off, unless the picture is built otherwise" % p)
            elif low in WORDS:
                tips.append("%s: words or an exchange of the icon, not a variant for each" % p)
            else:
                core *= len(v)
                if low in STATES and len(v) > 4:
                    tips.append("%s: %d states; draw those that look different, say where they hold" % (p, len(v)))
        out.append({"component": c["name"], "multiplied": all_, "allowed": allowed, "left_after_the_hints": core, "drawn": c.get("drawn"), "hints": tips, "look": allowed > limit or bool(c.get("drawn") and c["drawn"] > allowed)})
    return out


def similar(parts):
    out = []
    words = lambda c: {w for w in re.findall(r"[a-z]{4,}", (c.get("purpose") or "").lower())}
    for a, b in itertools.combinations(parts, 2):
        why = []
        na, nb = [re.sub(r"(v?\d+|new|old|copy|legacy|default|base)$", "", flat(x["name"])) for x in (a, b)]
        if na == nb or len(min(na, nb, key=len)) > 4 and (na in nb or nb in na):
            why.append("names")
        pa, pb = set(map(flat, a.get("anatomy", []))), set(map(flat, b.get("anatomy", [])))
        if len(pa) > 1 and len(pa & pb) / len(pa | pb) >= 0.75:
            why.append("same parts: " + ", ".join(sorted(pa & pb)))
        qa, qb = ({(flat(p), flat(v)) for p, vs in x["properties"].items() for v in vs} for x in (a, b))
        if len(qa) > 2 and len(qa & qb) / len(qa | qb) >= 0.75:
            why.append("same properties")
        wa, wb = words(a), words(b)
        if len(wa) > 2 and len(wb) > 2 and len(wa & wb) / len(wa | wb) >= 0.5:
            why.append("purposes sound alike")
        if len(why) >= 2 or why == ["names"] and na == nb:
            out.append({"pair": [a["name"], b["name"]], "why": why})
    return out


def compare(design, code):
    d, k, rows = {flat(c["name"]): c for c in design}, {flat(c["name"]): c for c in code}, []
    say = lambda c, what, text: rows.append({"component": c, "what": what, "text": text})
    for n, a in d.items():
        b = k.get(n)
        if not b:
            say(a["name"], "only in design", "")
            continue
        if a["name"] != b["name"]:
            say(a["name"], "name", "%s in code" % b["name"])
        pa, pb = {flat(p): p for p in a["properties"]}, {flat(p): p for p in b["properties"]}
        for p in pa:
            if p not in pb:
                twin = [pb[q] for q in pb if q not in pa and {flat(v) for v in b["properties"][pb[q]]} == {flat(v) for v in a["properties"][pa[p]]} and a["properties"][pa[p]]]
                say(a["name"], "property only in design", pa[p] + (", perhaps %s in code" % twin[0] if twin else ""))
                continue
            va, vb = [{flat(v): v for v in x} for x in (a["properties"][pa[p]], b["properties"][pb[p]])]
            if set(va) != set(vb):
                say(a["name"], "values of " + pa[p], "; ".join(x for x in ("only in design: " + ", ".join(va[v] for v in va if v not in vb) if set(va) - set(vb) else "", "only in code: " + ", ".join(vb[v] for v in vb if v not in va) if set(vb) - set(va) else "") if x))
            da, db = a.get("defaults", {}).get(pa[p]), b.get("defaults", {}).get(pb[p])
            if da and db and flat(da) != flat(db):
                say(a["name"], "default of " + pa[p], "%s in design, %s in code" % (da, db))
        for q in pb:
            if q not in pa:
                say(a["name"], "property only in code", pb[q])
        if a.get("states") and b.get("states"):
            sa, sb = set(map(flat, a["states"])), set(map(flat, b["states"]))
            if sa != sb:
                say(a["name"], "states", "; ".join(x for x in ("only in design: " + ", ".join(sorted(sa - sb)) if sa - sb else "", "only in code: " + ", ".join(sorted(sb - sa)) if sb - sa else "") if x))
        elif a.get("states") or b.get("states"):
            say(a["name"], "states not compared", "one side does not list them")
        if (a.get("status") or "") != (b.get("status") or ""):
            say(a["name"], "status", "%s in design, %s in code" % (a.get("status") or "none", b.get("status") or "none"))
    rows += [{"component": k[n]["name"], "what": "only in code", "text": ""} for n in k if n not in d]
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("variants"); a.add_argument("file"); a.add_argument("--limit", type=int, default=30)
    a = sub.add_parser("similar"); a.add_argument("file")
    a = sub.add_parser("compare"); a.add_argument("design"); a.add_argument("code"); a.add_argument("--json")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "variants":
            rows = variants(load(o.file), o.limit)
            for r in rows:
                print("%-6s %s: %d if multiplied, %d allowed%s, %d after the hints%s" % ("LOOK" if r["look"] else "ok", r["component"], r["multiplied"], r["allowed"], "" if r["drawn"] is None else ", %d drawn" % r["drawn"], r["left_after_the_hints"], "".join("\n         " + h for h in r["hints"]) if r["look"] else ""))
            print("%d components, %d to look at" % (len(rows), sum(r["look"] for r in rows)))
            return 1 if any(r["look"] for r in rows) else 0
        if o.job == "similar":
            rows = similar(load(o.file))
            for r in rows:
                print("PERHAPS ONE  %s and %s: %s" % (r["pair"][0], r["pair"][1], "; ".join(r["why"])))
            print("%d pairs to look at. A person decides by purpose" % len(rows))
            return 1 if rows else 0
        rows = compare(load(o.design), load(o.code))
        for r in rows:
            print("%-24s %s%s" % (r["component"], r["what"], ": " + r["text"] if r["text"] else ""))
        print("%d differences. Names, properties, values, defaults, states and status were compared; behaviour, look and access were not" % len(rows))
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return 1 if rows else 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        print("cannot do this: %r" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
