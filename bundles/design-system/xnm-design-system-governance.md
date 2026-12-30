# xnm-design-system-governance

> Run a design system that has users: who decides, contributions, versions, deprecation and migration, what a change touches, audit of the whole system, design debt, health report and adoption measures, documentation and support. Use when changes must be managed, somebody asks for design debt or a health report, or a part is to be replaced, renamed, published or removed. Not for starting or cutting a system (use xnm-design-system-foundations), one Figma file against its system (use xnm-design-system-lint) or notes for a release (use xnm-design-release-notes).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design System Governance

Use when a design system has more than one team depending on it. Governance is how the system changes without breaking its users and how its users change the system without forking it.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-design-system-governance.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Inputs
- The system's current state: tokens, components, patterns, libraries in design and code.
- The teams that use it and how they are organised.
- Who maintains it, with how much time.
- Pain reported by users: slow answers, breaking changes, missing components, local copies.

## Process
1. **Choose the operating model** and write down who decides:
   | Model | How it works | Fits |
   |---|---|---|
   | Central | A dedicated team builds and decides | Many products, strong need for consistency |
   | Federated | Members of product teams build; a small group curates | Mature teams, limited central budget |
   | Hybrid | A core team owns foundations and review; product teams contribute components | Most organisations |
   Name the roles: owner, maintainers for design and for code, reviewers for accessibility and content, contributors.
2. **Define the decision path for a need** raised by a product team:
   | Question | Outcome |
   |---|---|
   | Can an existing component do it as is? | Use it |
   | With a small extension that others would use? | Contribute the extension |
   | Is it new, and needed in three or more places? | Propose a new component |
   | Is it specific to one product? | Build it locally from tokens; record it; review later |
3. **Write the contribution process** with a time limit on each step: proposal (need, evidence, uses) → triage → design and specification with `xnm-component-spec` → review (design, code, accessibility, content) → build in both libraries → documentation → release. State the criteria for acceptance and who signs off.
4. **Set versioning.** Semantic versioning for the code and token packages: patch for fixes, minor for additions, major for breaking changes. The design library states which code version it matches. Define what counts as breaking: removing or renaming a component, property or token; changing default behaviour; a visual change that alters layout.
5. **Set the deprecation steps:** announce with the reason and the replacement; mark as deprecated in design and code, with a warning; keep working for a stated period or number of releases; provide a migration guide or an automated change where possible; remove in a major version.
6. **Write release notes** for every release: added, changed, deprecated, removed, fixed; whether users must act; before and after pictures for visual changes.
7. **Set the documentation standard** for every component and pattern: purpose and usage, properties, states, accessibility, content rules, do and do not, code and design links, status (`experimental`, `stable`, `deprecated`), change log. Nothing is `stable` without it.
8. **Set up support:** one channel for questions, office hours, a public backlog and roadmap, a response-time target.
9. **Define quality gates** for anything released: accessibility checks, visual regression tests, all themes, responsive behaviour, documentation complete, design and code in parity.
10. **Measure and review:**
    | Measure | Shows |
    |---|---|
    | Adoption: share of product screens or code using system components and tokens | Reach |
    | Detach and override rates | Fit |
    | Time to build a standard screen | Efficiency |
    | Consistency and accessibility defects in products | Quality |
    | Contribution count and time from proposal to release | Health of the process |
    | User satisfaction of designers and developers | Trust |
    Review quarterly and change the roadmap from the results.

## Rules
| Code | Rule |
|---|---|
| DSG-01 | Decision rights and maintainers are named for design, code, accessibility and content |
| DSG-02 | There is one written path from a product need to use, extend, add or build locally |
| DSG-03 | Each contribution step has an owner and a time limit |
| DSG-04 | Packages follow semantic versioning, and breaking changes are defined in writing |
| DSG-05 | Nothing is removed without deprecation: notice, replacement, period, migration guide |
| DSG-06 | Every release has notes that say whether users must act |
| DSG-07 | A component is `stable` only with complete documentation and design and code in parity |
| DSG-08 | Local components are recorded and reviewed for promotion or convergence |
| DSG-09 | Adoption, fit and quality are measured and reviewed on a schedule |
| DSG-11 | A share names what was looked at, out of what, and what could not be opened; a part is never reported as the whole |
| DSG-12 | Nothing shared is published, replaced, renamed or deleted without its owner's yes |
| DSG-10 | Users have one support channel with a response-time target and a visible roadmap |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Decisions | "Ask around" | Named maintainers; a weekly triage of 30 minutes |
| Contribution | Requests vanish into a chat | A form, triage within 5 working days, status visible on a board |
| Local needs | Teams fork the button | "Build locally from tokens, register it; reviewed for promotion each quarter" |
| Breaking change | A property renamed in a minor release | Major version; the old name works for two releases with a warning and a migration guide |
| Release notes | "Various fixes" | "Changed: Select now opens on Down arrow. Action: none. Deprecated: `Dropdown`, use `Select` by v5" |
| Status | Everything looks equally finished | `experimental`, `stable`, `deprecated` on every component |
| Measure | "People seem to like it" | "71 % of screens use system components; Table detached in 38 % of uses: redesign planned" |

## Output
```
# Design system governance – <system> – <date>
## Operating model and roles
## Decision path for a product need
## Contribution process: step · owner · time limit · criteria
## Versioning and the definition of a breaking change
## Deprecation steps and periods
## Release notes template
## Documentation standard and status labels
## Support: channel, office hours, response target, roadmap
## Quality gates
## Measures, baselines and review cadence
```

---

## File: `references/audit-and-health.md`

# Looking through a whole system: debt and health

For "find our design debt", "audit the system", "health report". One Figma file against its system: `xnm-design-system-lint`.

## First: what can be seen
Write down before the first finding: which files, pages, products, code; which not, and why. Each statement has one of four grounds:

| Ground | Means | May say |
|---|---|---|
| read | from the file, variables, code | is, has, count |
| seen | from a picture | looks like; no names, bindings, detached parts |
| not reached | no access, not given | not checked. Never "missing", never "fine" |
| not known | who else uses it, why it is so | a question with a name |

Part of a library read is part of an audit, and is called that in the first line.

## The inventory
Only as wide as the question. For each thing: ID that stays · name · kind (token, component, pattern) · where from · status · what it hangs on · platforms, themes · where used (seen) · documentation · ground of the row. In a table of the team, or CSV.

## Where debt sits
| Kind | Look for | Tool | Easily wrong |
|---|---|---|---|
| Tokens | doubles, broken or circular references, missing themes, typed values, skipped layers, old ones still in use | `token_tool.py check`, `inventory` | two roles with one value are two decisions |
| Components | two for one purpose, variants nobody needs, missing states, own copies | `component_tool.py variants`, `similar` in `xnm-component-spec` | alike in look is not alike in purpose |
| Look | nearly equal sizes, distances, colours, icons | counting, then eyes | an exception with a reason |
| Behaviour | the same act behaves in two ways; focus, errors, undo | walk the main tasks | platforms may differ |
| Access, languages | contrast, keyboard, names, enlarged and long text, right to left, letters of the script | measured where possible | contrast on pictures |
| Documentation | older than the part, dead links, nobody named | dates | |
| Code | design only, code only, other names, values, defaults | `token_bridge.py compare`, `component_tool.py compare` | same thing with two names |

**No fault:** values of logos, pictures, maps, content that is itself a colour; something agreed with a reason and an end (note it, with the end); a platform's own way; few uses. Nothing found is a result.

## A finding
`ID | level | certain or likely | what, where, evidence | hits which parts and whom | repair | hangs on | what has to move | how to see that it is right`

Order: people shut out or misled → grows with each new screen → costs work again and again → looks untidy. How often it occurs is counted or "not counted". Fit it to the time the team has; the rest is a list, not a plan.

## Health in numbers
Only what somebody will act on; three to five questions. For each: why, what counts, out of what, what is left out, date.

| Question | Yes means | Out of |
|---|---|---|
| Built from the system | every part of the screen comes from it, or is listed as an exception | screens in use |
| Bound to values | colour, distance, type hang on tokens | places looked at |
| States complete | the states this part needs exist | parts |
| Documented | purpose, properties, access, newer than the last change | parts |
| Design equals code | compared, no open difference | parts that have both |
| Off the old one | no longer uses it | places that used it at the start |

`python scripts/system_health.py table.csv` counts a table with yes, no, unknown, not applicable: the share of what was looked at, and the range in which the true one lies while something is unknown. **The share of the part you could open is not the share of the whole.** Two shares over different things are no trend.

**Targets** come from the project: where we are, what hurts, what a quarter can change. There is no number that holds for all, and none is quoted without its source. A share can rise while people are worse off (all bound to the wrong token): put a question about the products beside it.

For managers: three lines. How it stands with its ground, what it costs, what we ask for.

---

## File: `references/change-and-migration.md`

# Changing a system that others use

Read for "what does this change touch", "how do we move from old to new", "may I rename, delete, publish this".

## Before
| Field | |
|---|---|
| Now → then | value, name, property, look, **behaviour** |
| Why | need, fault, wish |
| Who uses it | counted where one can look; **"not known"** where not: other files, apps, mails, partners |
| Breaks | whom, how one notices |
| Way over, way back | |
| Who decides | owner, by name or role |

**What reaches what.** Follow the references upwards from the thing that changes: raw value → roles → parts → screens. Ask at which level the change is meant: a raw value moves everything on it, a role only its purpose. "Changing the main colour" is often meant for the role. `token_tool.py diff old new --pages …` finds what hangs on it in the files given; say which products were not among them.

| Change | Is |
|---|---|
| a new token, part, property with a default as before | addition |
| corrected value, same purpose | small; look at contrast and layout |
| name, property, value of a property taken away or renamed | **breaks** |
| other default, other behaviour, other height | **breaks**, also when the name stays and the picture is alike |

A change of behaviour that looks the same is the most dangerous: no tool shows it and people stumble over it.

## The way over
1. New beside old. The old name leads to the new thing where that is possible; marked deprecated, with what to take instead and until when.
2. First a team that wants it and where a fault costs little; what is heavy (payment, sign-in) not first and not last-minute.
3. For each team: what a script can do (names), what a hand must (behaviour), how long about, only if they said so.
4. Checked: pictures before and after, keyboard, the main task, the longest text, each theme.
5. Counted: places that used the old one at the start, still using it now.
6. Old one off only when the count is zero **and** those who could not be seen have been asked, in a version that says so.

**Way back:** the former version stays available; who decides to go back, by what sign.

## What is not done without the owner's yes
Publishing or replacing a shared library, deleting or renaming what is published, changing values in a file others draw from, detaching to get a change through. "Looks good" from a user of the library is no approval by its owner. What is made ready: the change as a proposal beside the original, list of who has to act, text for the release (`xnm-design-release-notes`). Never say published, merged or deleted unless it was done here and read back.

"No hits" means: not used where we looked. Such things are candidates; mark, wait, ask, then remove.

## Exceptions
Recorded with what, where, why, who agreed, until when. An exception that turns up a third time is a missing part.

---

## File: `scripts/system_health.py`

```python
#!/usr/bin/env python3
"""Shares for the health of a design system from a table that somebody has filled in by looking.

  python system_health.py table.csv [--before older.csv] [--json r.json]

One row for each thing that was to be looked at (a component, a screen, a value), first column its name. Each further column is one question with the answers
yes, no, unknown, not applicable; an empty cell is unknown. "good" is always yes: ask "Uses a token", not "Is hard-coded". A column whose name begins with
"(" holds notes and is not counted. Vietnamese words are read too: có, không, không rõ, không áp dụng.

For each question: share = yes / (yes + no), and beside it how much of what applies was looked at. While something is unknown the true share lies between
yes / applies and (yes + unknown) / applies; both ends are given. No target is built in. Exit code: 0 all looked at, 1 something unknown, 2 cannot be read.
"""
import argparse, csv, json, pathlib, sys

SAY = {"yes": "yes", "y": "yes", "có": "yes", "x": "yes", "true": "yes", "no": "no", "n": "no", "không": "no", "false": "no", "unknown": "unknown", "?": "unknown", "": "unknown", "không rõ": "unknown", "not checked": "unknown", "no access": "unknown",
       "not applicable": "na", "n/a": "na", "na": "na", "-": "na", "không áp dụng": "na"}


def measure(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        text = f.read()
    rows = [r for r in csv.reader(text.splitlines(), delimiter=";" if text.split("\n")[0].count(";") > text.split("\n")[0].count(",") else ",") if any(x.strip() for x in r)]
    if len(rows) < 2:
        raise ValueError("no rows below the headings")
    names = [r[0].strip() for r in rows[1:]]
    twice = sorted({n for n in names if names.count(n) > 1})
    if twice:
        raise ValueError("counted twice: " + ", ".join(twice[:5]))
    out = {}
    for i, h in enumerate(rows[0][1:], 1):
        if not h.strip() or h.strip().startswith("("):
            continue
        n = {"yes": 0, "no": 0, "unknown": 0, "na": 0}
        bad = []
        for r in rows[1:]:
            w = (r[i] if i < len(r) else "").strip().lower()
            if w not in SAY:
                raise ValueError("%s, %s: \"%s\" is none of yes, no, unknown, not applicable" % (r[0], h, w))
            n[SAY[w]] += 1
            if SAY[w] == "no":
                bad.append(r[0].strip())
        seen, applies = n["yes"] + n["no"], len(names) - n["na"]
        out[h.strip()] = dict(n, share=round(n["yes"] / seen, 3) if seen else None, looked_at=round(seen / applies, 3) if applies else None, least=round(n["yes"] / applies, 3) if applies else None, most=round((n["yes"] + n["unknown"]) / applies, 3) if applies else None, no_at=bad)
    return {"listed": len(names), "measures": out}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("table"); p.add_argument("--before"); p.add_argument("--json")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        now, old = measure(o.table), measure(o.before) if o.before else None
        pc = lambda x: "-" if x is None else "%.0f %%" % (100 * x)
        for h, m in now["measures"].items():
            applies = m["yes"] + m["no"] + m["unknown"]
            line = "%s: %s" % (h, "nothing was looked at" if m["share"] is None else "%d of %d looked at, %s" % (m["yes"], m["yes"] + m["no"], pc(m["share"])))
            if m["unknown"] and m["share"] is not None:
                line += "; %d of %d unknown, so between %s and %s" % (m["unknown"], applies, pc(m["least"]), pc(m["most"]))
            if m["na"]:
                line += "; %d not applicable" % m["na"]
            b = old["measures"].get(h) if old else None
            if b:
                line += ". Before: %s%s" % (pc(b["share"]), "" if m["looked_at"] == b["looked_at"] == 1 and now["listed"] == old["listed"] else ", with other things looked at: no trend can be read from the two shares alone")
            print(line)
        print("%d things listed. What is not in the list was not measured" % now["listed"])
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps(now, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return 1 if any(m["unknown"] for m in now["measures"].values()) else 0
    except (OSError, ValueError, UnicodeDecodeError) as err:
        print("cannot read: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
