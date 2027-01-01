# xnm-information-architecture

> Design the structure of a product or site: categories, labels, hierarchy, navigation model. Use when starting or restructuring a product. The studies that feed and test it are xnm-card-sorting and xnm-tree-testing. Not for reviewing menus on screens (xnm-navigation-review), search (xnm-search-ux-review), which content should exist (xnm-content-strategy), business entities (xnm-domain-model) or the steps of one task (xnm-interaction-flow-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Information Architecture

Use when the question is how content and functions should be organised, named and reached. Information architecture is the structure and labelling of the content; navigation is the interface that exposes part of that structure. They are designed in that order.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-information-architecture.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project research
If the project keeps research (conversation, instructions, files), look up the few choices this work turns on, up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption, which is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job. No research: go on without a word about it. How: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Inputs
- The content and functions, or access to the existing product to inventory them. Content types and their fields come from `xnm-content-strategy`; use them as they are.
- Users, their roles and permissions, and their main tasks (`xnm-persona-jtbd`, analytics, search logs, support data).
- Constraints: platform, content system, languages, addresses that must stay valid.
- For a review: the current structure and the evidence that something is wrong.

## Process
1. **Inventory.** List every item: content or function, place, owner, use, who may see it. Mark duplicates, outdated and missing items. Sources that contradict each other are recorded as a conflict with an owner.
2. **Top tasks.** The few things most users come to do. Fix the list before drawing a structure. A high number of visits alone does not make a top task: check how people arrive.
3. **Criteria.** Write them down, with their weight, before the first structure exists: top tasks reached, support by evidence, room for growth, cost of the change. Add project criteria where needed.
4. **Two or three structures** that differ in the organising scheme (topic, task, audience, sequence, or facets). The same tree with other labels is not a second structure. One scheme per level.
5. **Compare and choose.** Fill in one table, criteria in rows, structures in columns, each cell with its evidence or "assumption". Choose one, and record for each other structure the criterion on which it lost and what would bring it back.
6. **Labels.** Users' words, from `xnm-card-sorting`, search logs and interviews. Keep a synonym list: preferred label, words users type or say, words not to use, source.
7. **Facets.** Where one item has several properties people choose by (size, date, place), do not build a deep tree: keep a short tree and define facets. For each facet: name, values, one or several values allowed, source of the value, what happens to items without a value.
8. **Roles and permissions.** One structure for all, with a table of item by role: sees, sees but locked, does not see. Hidden items leave no empty group. Decide what a person sees who follows a link to an item without permission.
9. **Languages.** Test labels in the longest language and at the narrowest width before they are fixed. A label may need another word, not a smaller font.
10. **Navigation model.** Read `references/navigation-models.md`. Decide which part of the structure is shown where: global, local, contextual links, breadcrumbs, footer.
11. **Cross-links** for items that belong in two places: one home, links from the others.
12. **Restructuring an existing product:** read `references/restructuring.md` and deliver the migration map.
13. **Test plan.** `xnm-tree-testing` for hierarchy and labels, with the tasks on which the structures differed; a first-click test (`first-click.md` in the references of `xnm-usability-test-plan`) or a usability test on the navigation design.

## Check the structure by calculation
Where code can run, put the sitemap into a text file (one item per line, indented) or a CSV (`id,label,parent`) and run `python scripts/ia_check.py sitemap.txt [tasks.txt]`. It prints depth, items per level and per group, duplicate and near-duplicate labels, groups with one child, items without a parent, and the depth of each top task. Numbers only, no verdict. Copy its "Not checked" lines into the report.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Category | "Resources", "Solutions", "More" | Labels that say what is inside: "Pricing", "Help with an order" |
| Alternatives | One tree, or three trees that differ in wording | "By task", "by topic" and "by topic with facets", compared on the same four criteria |
| Rejected structure | "We preferred option B." | "By audience lost on top tasks: 9 of 14 interviewees belong to two audiences. It returns if accounts are separated." |
| Mixed schemes | Top level: Products, For teachers, How to, 2024 | One scheme per level, the other offered as a facet or a second route |
| Evidence | "We think users expect…" | "11 of 16 card-sort participants grouped these; the search log has 'refund', not 'reimbursement'." |
| Conflict | The higher number wins | "Analytics and card sort disagree on Prices; both routes are kept until the tree test, tasks 3 and 4." |

## Review checklist
| Code | Check | Level |
|---|---|---|
| IA-01 | Categories at one level follow one organising scheme and do not overlap | M |
| IA-02 | Labels are in users' words, distinct, and free of internal jargon | M |
| IA-03 | Every top task of the fixed list has one named home in the structure, at level 1 or 2 (start page = level 0). A home at level 3 or deeper is a finding, unless level 1 holds a direct link to it. No fixed list: "Not checked" | M |
| IA-04 | Count each group. Finding: more than 10 items in one group without an order or sub-headings the user can see; a group with one child; a path deeper than 4 levels. Limits of the project replace these numbers when written down before the check | m |
| IA-08 | An item that fits two places has one home and is linked from the other | m |
| IA-09 | The structure rests on evidence; untested parts are marked | m |
| IA-10 | For each role it is written which items are seen, locked or hidden, and what a link without permission shows | M |
| IA-11 | Each facet has values from one source, a rule for several values and a rule for items without a value | m |
| IA-12 | Labels were checked in the longest language at the narrowest width | m |

IA-05 and IA-06 (location, same behaviour of the navigation) belong to `xnm-navigation-review`: NAVG-04, NAVG-05, NAVG-06. IA-07 (search) belongs to `xnm-search-ux-review`: SRX-04, SRX-07, SRX-08.

## Where the numbers come from
| Number | Label | Source |
|---|---|---|
| Home of a top task at level 1 or 2; path of at most 4 levels; 10 items without order | Judgement | Starting points. Greater depth made search on the web slower, and a middle course between depth and breadth did best in Larson and Czerwinski 1998, https://doi.org/10.1145/274644.274649 (summary read; its structures differ from these limits) |
| Two or three structures | Judgement | Enough to compare |

## Output
```
# Information architecture – <product> – <date>
## Inventory summary (kept, merged, removed, missing, conflicts)
## Top tasks and criteria, with the date they were fixed
## Structures compared (table) and the choice
## Rejected alternatives: criterion on which each lost, what would bring it back
## Proposed structure (indented sitemap) with the scheme and the evidence for each choice
## Labels and synonyms, with source
## Facets · Roles and permissions
## Navigation model
## Migration map (for a restructuring)
## Findings (for a review): code, level, location, problem, evidence, proposal
## Test plan
## Not checked
```

---

## File: `references/navigation-models.md`

# Navigation models

Choose after the structure is settled. The structure decides what exists; this file decides which part of it is always visible, and where.

## Inputs
Number of destinations at the first level · depth below them · devices and window sizes · how often people switch between destinations · one main task or many.

## Choice
| Model | Fits when | Does not fit when |
|---|---|---|
| **Tab bar** (bottom of a phone screen) | Few destinations of equal rank, switched often, on a phone | More destinations than the platform shows without a "More" entry; steps of one task; actions |
| **Side rail or sidebar** | Tablet and desktop; many destinations, or two levels that people switch between all day | Narrow windows; reading pages that need the full width |
| **Top bar** | Websites and tools on wide screens; short labels; a first level that rarely grows | Labels that grow in translation; more destinations than fit in one row at the smallest wide window |
| **Drawer** (behind an icon) | Destinations used rarely; the second place for what does not fit the tab bar | The main destinations: what is hidden is used less and says nothing about the content |
| **Hub** (start page with entries, back to the hub to change) | One task at a time, no switching; kiosks, set-up, settings | Work that moves between areas |
| **Local navigation** (inside a section) | A section with its own pages that people compare or read one after another | As a replacement for the global level |

Combine at most one global model with one local model per window size. The same destinations, in the same order, appear in every model a product uses (tab bar on the phone, rail on the tablet).

## Steps
1. Count the destinations of the first level per role. Use the role with the most.
2. Take the row by device and frequency.
3. Compare the count with the platform's number below. Too many: merge at the structure level, or move rarely used destinations to a drawer or a "More" entry. Do not shrink labels.
4. Check depth: from the third level on, add local navigation or breadcrumbs; the global model does not show it.
5. Check growth: which destinations are planned, and does the model still hold with them?
6. Record the rejected model and the reason.

## Numbers
| Number | Label | Source |
|---|---|---|
| Tab bar: 3 to 5 destinations on Android | Platform | Android Developers, Layouts and navigation patterns, https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns (extract read, December 2026) |
| Tab bar on iPhone: no fixed number; tabs that do not fit go behind "More" | Platform | Apple, Tab bars, https://developer.apple.com/design/human-interface-guidelines/tab-bars (extract read, December 2026) |
| Navigation rail: 3 to 7 destinations | Platform | Material Design 2, Navigation rail, https://m2.material.io/components/navigation-rail (extract read, December 2026; confirm for the current version) |
| Sidebar: no more than 2 levels | Platform | Apple, Sidebars, https://developer.apple.com/design/human-interface-guidelines/sidebars (extract read, December 2026) |
| Local navigation or breadcrumbs from level 3 | Judgement | Adjust to the product |
| One global and one local model per window size | Judgement | Adjust to the product |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Reason | "Tab bar, because apps have one." | "Four destinations, switched several times a day in the diary study, phone first: tab bar. The drawer lost because it hides Messages, the second top task." |
| Too many | Seven tabs with 9 pt labels | Two merged after the card sort; Settings moved to the profile |
| Devices | Another order on the desktop | Same five destinations and order in tab bar, rail and sidebar |

---

## File: `references/restructuring.md`

# Restructuring an existing product

A new structure moves things people have learned to find. Deliver the map and the way back together with the sitemap.

## 1. Old-to-new map
One row for every item of the inventory. The number of rows equals the number of items; no row "and the rest".

`Old place or address | Label | New place or address | New label | Action (keep, move, merge into, split, archive, remove) | Redirect | Reason | Owner`

- **Merge:** name the item that remains and which facts are taken over. Different facts in the two items go to their owner first.
- **Remove:** only after inbound links, a duty to keep the item and the owner have been checked (`xnm-content-strategy`, CST-02). Few visits alone are no reason.
- New items without an old place are listed separately.

## 2. Redirects, bookmarks and shared links
- Each old address leads to the new place of the same content, not to the start page.
- Permanent redirects for permanent moves; no chains of several redirects.
- List the addresses outside your control: printed codes, letters, e-mails already sent, partner sites, links between users, deep links from apps, saved searches and views.
- An item removed without a successor says so and offers the nearest route.
- In an app: old deep links, shortcuts, widgets and notifications open the new place.

## 3. Existing users
- Who loses a habit? Take the most used routes from analytics and name the change for each.
- Say what moved, where the person looks for it, once, and not during a task. A list of all changes stays available.
- Support, help texts and training are changed before the release, not after it.

## 4. Staged release
1. Test the new structure (`xnm-tree-testing`), old against new, with the same tasks.
2. Release to a small group, or one section first. Keep the choice stable: a person does not switch between the two structures from day to day.
3. Widen when the measures hold; set the limits beforehand.

## 5. Measures before and after
Measure the old structure first; afterwards it is gone.

| Measure | Source |
|---|---|
| Success and directness per top task | Tree test, old and new |
| Time or steps to a top task | Analytics, same period and days of the week |
| Searches for items that the navigation should offer | Search log |
| Requests for old addresses without a target | Server log |
| Support contacts that ask "where is …" | Support |

A drop in the first weeks can be loss of habit. Compare new users separately: they have no habit to lose.

## 6. Way back
- What is switched back, by whom, how fast, and until which date it is possible.
- The limit at which it happens, written before the release.
- What cannot be undone: merged items, addresses given to others, saved views. Keep a copy of the old structure and map.

## Numbers
| Number | Label | Source |
|---|---|---|
| Redirects stay at least 1 year | Platform | Google Search Central, Site moves with URL changes, https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes (extract read, December 2026). Keep them longer while the log shows use |
| Permanent redirect: status 301 or 308 | Platform | Google Search Central, Redirects and Google Search, https://developers.google.com/search/docs/crawling-indexing/301-redirects (extract read, December 2026) |

---

## File: `scripts/ia_check.py`

```python
#!/usr/bin/env python3
"""Count a sitemap.  Usage: python ia_check.py <sitemap.txt | sitemap.csv> [tasks.txt]

Sitemap as text: one item per line, children indented under their parent (spaces or tabs; "-", "*" or numbers in front are ignored).
Sitemap as CSV: columns id,label,parent. "parent" holds an id, or a label when there is no id column; empty means first level.
Tasks: one per line, "Task => Label" or "Task => Parent > Label" when a label occurs more than once.

It prints depth, items per level and per group, duplicate and near-duplicate labels, groups with one child, items without a parent
and the depth of each top task. The first level is level 1; the start page is level 0. Numbers and points to review only: whether a
structure works is shown by a tree test, not by a count. Only the Python standard library is used.
"""
import csv
import difflib
import re
import sys
import unicodedata

NEAR = 0.85   # similarity of two labels from which they are listed as near-duplicates; judgement


def plain(text):
    """The text without diacritics, so that "Cài đặt" and "Cai dat" meet."""
    return "".join(c for c in unicodedata.normalize("NFD", text.replace("đ", "d").replace("Đ", "D")) if not unicodedata.combining(c))


def norm(label):
    words = re.findall(r"\w+", label.lower())
    return " ".join(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in words)


def read_text(text):
    """Items as [label, index of the parent or None, problem or None]."""
    items, stack = [], []          # stack: (indent, index)
    for line in text.split("\n"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        line = line.expandtabs(4)
        indent = len(line) - len(line.lstrip())
        label = re.sub(r"^(?:[-*•+]|\d+(?:\.\d+)*[.)]?)\s+", "", line.strip())
        while stack and stack[-1][0] >= indent:
            stack.pop()
        problem = "indented, but no line above it is less indented" if indent and not stack else None
        items.append([label, stack[-1][1] if stack else None, problem])
        stack.append((indent, len(items) - 1))
    return items


def read_csv(text):
    rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k is not None} for r in csv.DictReader(text.splitlines())]
    if not rows or "label" not in rows[0]:
        sys.exit("The CSV needs a column 'label', and 'parent' for the hierarchy.")
    rows = [r for r in rows if r["label"]]
    key = "id" if "id" in rows[0] else "label"
    index, items = {}, []
    for i, r in enumerate(rows):
        index.setdefault(r[key], i)
    for i, r in enumerate(rows):
        p = r.get("parent", "")
        if not p:
            items.append([r["label"], None, None])
        elif p not in index:
            items.append([r["label"], None, "its parent '%s' is not in the file" % p])
        else:
            items.append([r["label"], index[p], None])
    for i in range(len(items)):                       # a circle has no first level
        seen, j = set(), i
        while j is not None and j not in seen:
            seen.add(j)
            j = items[j][1]
        if j is not None:
            items[i][1], items[i][2] = None, "its parents form a circle"
    return items


def path(items, i):
    out = []
    while i is not None:
        out.append(items[i][0])
        i = items[i][1]
    return out[::-1]


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8-sig") as fh:
        text = fh.read()
    items = (read_csv if sys.argv[1].lower().endswith(".csv") else read_text)(text)
    if not items:
        sys.exit("The file holds no items.")
    orphans = [i for i, x in enumerate(items) if x[2]]
    depth = [len(path(items, i)) for i in range(len(items))]
    # what hangs below an item without a parent has no level either
    root = lambda i: i if items[i][1] is None else root(items[i][1])
    loose = {i for i in range(len(items)) if root(i) in orphans}
    children = {}
    for i, (_, p, problem) in enumerate(items):
        if not problem:
            children.setdefault(p, []).append(i)
    placed = [i for i in range(len(items)) if i not in loose]
    print("# Structure in numbers\n")
    print("%d items, %d placed, deepest level %d\n" % (len(items), len(placed), max([depth[i] for i in placed] or [0])))
    print("| Level | Items |\n| --- | --- |")
    for l in sorted({depth[i] for i in placed}):
        print("| %d | %d |" % (l, sum(depth[i] == l for i in placed)))
    name = lambda i: " > ".join(path(items, i)) if i is not None else "(first level)"
    print("\n| Group | Items |\n| --- | --- |")
    for p, c in sorted(children.items(), key=lambda kv: -len(kv[1])):
        print("| %s | %d |" % (name(p), len(c)))
    print("\n## Points to review\n")
    points = []
    for i in orphans:
        points.append(("item without a parent", name(i), items[i][2]))
    for p, c in children.items():
        if len(c) == 1 and p is not None:
            points.append(("group with one child", name(p), "only child: %s" % items[c[0]][0]))
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            a, b = norm(items[i][0]), norm(items[j][0])
            if a == b:
                points.append(("duplicate label", name(i), "also: %s" % name(j)))
            elif plain(a) == plain(b) or sorted(a.split()) == sorted(b.split()) or difflib.SequenceMatcher(None, a, b).ratio() >= NEAR:
                points.append(("near-duplicate label", name(i), "similar: %s" % name(j)))
    if points:
        print("| Point | Where | Detail |\n| --- | --- | --- |")
        for x in points:
            print("| %s | %s | %s |" % x)
    else:
        print("None found by the count.")
    missing = []
    if len(sys.argv) == 3:
        print("\n## Top tasks\n\n| Task | Home | Level |\n| --- | --- | --- |")
        with open(sys.argv[2], encoding="utf-8-sig") as fh:
            for line in fh:
                if "=>" not in line:
                    if line.strip():
                        missing.append("task without a target ('=>' is missing): %s" % line.strip())
                    continue
                task, target = (x.strip() for x in line.split("=>", 1))
                want = [norm(x) for x in target.split(">")]
                hits = [i for i in range(len(items)) if [norm(x) for x in path(items, i)][-len(want):] == want]
                if not hits:
                    print("| %s | %s: not in the structure | – |" % (task, target))
                for i in hits:
                    print("| %s | %s | %s |" % (task, name(i), depth[i] if i not in loose else "no level"))
    else:
        missing.append("depth of the top tasks: no list of tasks was given")
    missing.append("whether people find the items, and whether labels are understood: only a test with users shows it")
    print("\n## Not checked\n")
    for m in missing:
        print("- " + m)
    return 0


if __name__ == "__main__":
    if {"-h", "--help"} & set(sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    try:
        sys.exit(main())
    except (OSError, UnicodeDecodeError) as why:
        print("The file cannot be read: %s" % why)
        sys.exit(2)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
