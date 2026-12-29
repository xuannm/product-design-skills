#!/usr/bin/env python3
"""Check a session card: does what it claims hold together, and what is out of date after a change?

Usage:  python session_check.py session.md                (exit code 1 when an error is found)
        python session_check.py session.md --after IN-1   (list everything that rests on IN-1, or on a result such as R2)

The file holds a card in the format of references/session.md, inside or outside a code block; other text around it does no harm.
If it holds several cards, the last one is read. The headings, columns, states and status words have to be those of that format;
the text in the cells may be in any language.
A version can stand behind an ID: "IN-1 v0.4" under "Rests on" says which one was used, and is compared with the present one.
An input counts as changed or missing when its cell for the version or the place says "changed", "out of date", "replaced" or "missing".

Errors: the card claims something that it does not support
  unknown word                  a state, status, mode, kind or outcome that the format does not have
  no next action                the line "Next:" is missing or empty
  duplicate ID, unknown ID      an ID stands twice, or something points to an ID that is not in the card
  done without a result         a step is done and names no result
  rests on unfinished work      a step is done or in work and takes a result of a step that is not done
  rests on itself               following "Rests on" from a result leads back to it
  rests on a change             a step is done and rests, directly or through others, on an input or result that is missing or was changed since
  approval without evidence     an approval or a request for changes without a person, a date or the place where it was said,
                                or a status "approved" or "changes requested" that no review supports
  approval of an old version    a result counts as approved, and the approval is for an earlier version
  done although something is missing   a step is done, or its result approved or ready, and the table "Missing" says that something it needs is not there
To review: probably a gap; a person decides
  no reason, no place, open question without a role, date not clear, version not named, partial result used, new version not approved,
  rests on nothing, can go on (something that was missing has arrived), and an approval by "Claude", which can be a person or the assistant
A part of the card that is missing is listed under "Not checked". A short card for everyday work is no fault.
The script reads the card only. It does not open the results, and it cannot tell whether an approval was really given.
Only the Python standard library is used.
"""
import argparse
import re
import sys

STATES = ("pending", "in work", "done", "partial", "left out", "blocked")
STATUS = ("draft", "ready for review", "changes requested", "approved", "blocked")
MODES = ("quick", "standard", "comprehensive")
KINDS = ("assumed", "open")
# the tables of the format: heading, name of the ID column, other columns
TABLES = {"inputs": ("id", ("what", "version or date", "where")), "steps": ("step", ("state", "result", "rests on")),
          "results": ("id", ("what", "version", "status", "where")), "decisions": ("id", ("decision", "by", "when", "where it was said")),
          "assumptions and open questions": ("id", ("kind", "text", "settled by")),
          "reviews": ("result", ("version", "kind", "by", "outcome", "when", "where it was said"))}
OPTIONAL = {"missing": ("id", ("what", "state", "touches", "done instead", "go on when"))}     # a card without it is complete: then nothing is missing
COLUMNS = {**TABLES, **OPTIONAL}
AVAILABLE = ("available", "missing", "inaccessible", "incompatible", "unknown")
REF = re.compile(r"(?<![\w-])((?:IN|DEC|A|Q|M)-\d+|[RS]\d+)(?![\w-])(?:[ ,(]*(?:v|version) ?(\d[\w.]*\w|\d))?", re.I)
EMPTY = re.compile(r"^(?:[-–—?.\s]*|n/?a|none|nobody|unknown|not known|tbd|to be decided|open)$", re.I)
CHANGED = re.compile(r"(?<!not )\b(?:changed|out of date|outdated|replaced)\b", re.I)
MISSING = re.compile(r"(?<!not )(?:\bmissing\b|\bnot (?:available|received|there|found)\b)", re.I)
MACHINE = re.compile(r"^(?:an? |the )?(?:ai|ai assistant|assistant|ai review|chatbot|language model|chatgpt|codex)$", re.I)


def is_empty(text):
    return bool(EMPTY.match(text.strip()))


def read_card(text):
    """(lines of the last card, number of cards). A card in a code block ends with the block, another one with the next heading of level 1."""
    cards, card, fence = [], None, ""
    for line in text.split("\n"):
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if mark and not fence:
            fence = mark.group(1)
        elif mark and mark.group(1).startswith(fence):
            fence, card = "", None if card is not None and card[0] else card
        elif re.match(r"#\s+Session\s*[–—:-]", line.strip(), re.I):
            card = (bool(fence), [line.strip()])
            cards.append(card)
        elif card is not None and re.match(r"#\s", line.strip()):
            card = None
        elif card is not None:
            card[1].append(line.strip())
    return (cards[-1][1] if cards else []), len(cards)


def parse(lines):
    """The card as {"head": text before the first table heading, table name: [{column: cell}]}, and the columns that are missing."""
    card, lacking, name, head = {}, [], "", []
    for line in lines:
        m = re.match(r"##+\s+(.+?)\s*:?$", line)
        if m:
            name = re.sub(r"[*`]", "", m.group(1)).strip().lower()
            if name in COLUMNS:
                card.setdefault(name, None)
        elif not name:
            head.append(re.sub(r"[*`]", "", line))
        elif name in COLUMNS and line.startswith("|"):
            row = [c.strip().strip("*`").strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", re.sub(r"(?<!\\)\|$", "", line[1:].rstrip()))]
            if all(re.fullmatch(r":?-+:?", c) for c in row):
                continue
            if card[name] is None:
                columns = [c.lower() for c in row]
                card[name] = []
                key, rest = COLUMNS[name]
                lacking += [(name, c) for c in (key,) + rest if c not in columns]
            else:
                card[name].append(dict.fromkeys((COLUMNS[name][0],) + COLUMNS[name][1], "") | dict(zip(columns, row)))
    card["head"] = "\n".join(head)
    return card, lacking


def refs(text):
    """[(ID, version or '')] named in a cell."""
    return [(m.group(1).upper(), (m.group(2) or "").lower()) for m in REF.finditer(text)]


def number(version):
    """A version for comparison: 'v1.2, 4 March' → [1, 2]; [] when it does not start with a number."""
    m = re.match(r"(?:v|version)?\s*(\d+(?:\.\d+)*)(?![\w-])", version.strip(), re.I)
    return [int(x) for x in m.group(1).split(".")] if m and not re.match(r"\d+\s+[^\W\d]", version.strip()) else []


def word(text, known):
    """The known word at the beginning of a cell, and what follows it: 'blocked: waits for Q-1' → ('blocked', 'waits for Q-1')."""
    for w in sorted(known, key=len, reverse=True):
        m = re.match(r"%s\b\s*[:,(–-]?\s*(.*)$" % w, text.strip(), re.I)
        if m:
            return w, m.group(1).rstrip(") ")
    return "", ""


class Card:
    def __init__(self, card):
        self.inputs = {r["id"].upper(): r for r in card.get("inputs") or []}
        self.results = {r["id"].upper(): r for r in card.get("results") or []}
        self.steps = {r["step"].upper(): r for r in card.get("steps") or []}
        self.maker, self.rests = {}, {}               # result → step, step → [(ID, version)]
        for s, r in self.steps.items():
            self.rests[s] = refs(r["rests on"])
            for i, _ in refs(r["result"]):
                self.maker.setdefault(i, s)
        self.known = set(self.inputs) | set(self.results) | set(self.steps) | set(self.maker)
        self.known |= {r["id"].upper() for t in ("decisions", "assumptions and open questions", "missing") for r in card.get(t) or []}

    def state(self, step):
        return word(self.steps[step]["state"], STATES)[0]

    def version(self, i):
        return self.inputs[i]["version or date"] if i in self.inputs else self.results.get(i, {}).get("version", "")

    def after(self, start):
        """[(step, its results, what it names under 'Rests on' that leads to start)], in the order of the work."""
        hit, out, more = {start}, [], True
        while more:
            more = False
            for s, names in self.rests.items():
                through = [i for i, _ in names if i in hit or i in self.steps and i in {x[0] for x in out}]
                if through and s not in {x[0] for x in out} and s != start:
                    made = [i for i, r in self.maker.items() if r == s and i != start]
                    out.append((s, made, through))
                    hit |= set(made)
                    more = True
        return out


def approvals(card, i):
    """The reviews of a result with an outcome that only a person can give, oldest first: [(word, version, row)]."""
    out = []
    for r in card.get("reviews") or []:
        w = word(r["outcome"], STATUS)[0]
        for ref, v in refs(r["result"]):
            if ref == i and w in ("approved", "changes requested"):
                out.append((w, v or r["version"], r))
    return out


def check(card, lacking, cards):
    errors, look, unchecked = [], [], []
    error = lambda *x: errors.append(x)
    review = lambda *x: look.append(x)
    c, head = Card(card), card["head"]
    if cards > 1:
        review("several cards", "file", "It holds %d cards; only the last one was read." % cards)
    for name in TABLES:
        if card.get(name) is None:
            unchecked.append("%s: the card has no such %s" % (name, "table" if name in card else "section"))
    unchecked += ["%s: the table has no column '%s'" % x for x in lacking]
    absent = {(t, col) for t, col in lacking}

    # the lines at the top
    field = lambda key: (re.search(r"(?im)(?:^|[·|])\s*%s:[ \t]*([^·|\n]*)" % key, head) or [None, None])[1]
    status = ""
    if field("Workflow") is None:
        unchecked.append("workflow: the card does not name one")
    for key, known in (("Mode", MODES), ("Status", STATUS)):
        value = field(key)
        if value is None:
            unchecked.append("%s: the card does not name it" % key.lower())
        elif not word(value, known)[0]:
            error("unknown word", key, "'%s' is not one of: %s." % (value.strip(), ", ".join(known)))
        elif key == "Status":
            status = word(value, known)[0]
    m = re.search(r"(?im)^\s*Next(?: action| step)?:[ \t]*(.*)$", head)
    if not m or is_empty(m.group(1)):
        error("no next action", "Next", "The card does not say what comes next and who does it.")

    # IDs
    for name in COLUMNS:
        seen = set()
        for r in card.get(name) or [] if name != "reviews" else []:
            i = r[COLUMNS[name][0]].upper()
            if not i:
                error("unknown ID", name, "A row has no ID: '%s'." % " | ".join(x for x in r.values() if x)[:80])
            elif i in seen:
                error("duplicate ID", i, "Used more than once in %s." % name)
            seen.add(i)
    made = {}
    for s, r in c.steps.items():
        for i, _ in refs(r["result"]):
            if i in made:
                error("duplicate ID", i, "Made by %s and by %s; a result has one step, and a new version gets a new number." % (made[i], s))
            made.setdefault(i, s)
        for i, _ in c.rests[s]:
            if i not in c.known and not (i.startswith("IN") and card.get("inputs") is None):
                error("unknown ID", s, "It rests on %s, which is not in the card." % i)
    for r in card.get("reviews") or []:
        ids = refs(r["result"])
        for i, _ in ids:
            if i not in c.known:
                error("unknown ID", "Reviews", "A review names %s, which is not in the card." % i)
        if not ids:
            error("unknown ID", "Reviews", "A review names no result: '%s'." % " | ".join(x for x in r.values() if x)[:80])

    # steps
    for s, r in c.steps.items():
        if ("steps", "state") in absent:
            break
        state, rest = word(r["state"], STATES)
        if not state:
            error("unknown word", s, "The state '%s' is not one of: %s." % (r["state"], ", ".join(STATES)))
            continue
        if state in ("partial", "left out", "blocked") and is_empty(rest):
            review("no reason", s, "It is '%s' and does not say %s." % (state, {"partial": "what is missing", "left out": "why", "blocked": "what it waits for"}[state]))
        results = [i for i, _ in refs(r["result"])]
        if state == "done" and not results and ("steps", "result") not in absent:
            error("done without a result", s, "The step is done but names no result." if is_empty(r["result"]) else "Its result '%s' has no ID (R1, R2)." % r["result"])
        for i in results:
            if state in ("done", "partial") and card.get("results") is not None and i not in c.results:
                review("no place", s, "%s is made, but the table of results does not say where it is." % i)
        if state == "done" and not c.rests[s] and ("steps", "rests on") not in absent:
            review("rests on nothing", s, "It names no input and no result, so a change cannot be followed to it.")
        if state not in ("done", "in work", "partial"):
            continue
        for i, _ in c.rests[s]:
            before = c.maker.get(i) or (i if i in c.steps else None)
            if not before or before == s:
                continue
            other = c.state(before)
            if other == "partial":
                review("partial result used", s, "It rests on %s, and %s is only partly done." % (i, before))
            elif other and other != "done":
                error("rests on unfinished work", s, "It is %s but rests on %s, and %s is %s." % (state, i, before, other))

    # what is out of date
    stale = {}                                        # ID → reason
    for i, r in c.inputs.items():
        place = r["version or date"] + " " + r["where"]
        if MISSING.search(place):
            stale[i] = "is missing"
        elif CHANGED.search(place):
            stale[i] = "was changed"
    old = {}                                          # step → reason
    more = True
    while more:
        more = False
        for s, names in c.rests.items():
            if s in old:
                continue
            for i, v in names:
                now = c.version(i)
                if v and number(v) and number(now):
                    reason = "" if number(v) == number(now) else "%s has version %s now, not %s" % (i, ".".join(map(str, number(now))), v)
                    reason = reason or ("%s is missing" % i if stale.get(i) == "is missing" else "")
                else:
                    reason = "%s %s" % (i, stale[i]) if i in stale else ""
                source = c.maker.get(i, i)
                if not reason and source != s and source in old:
                    reason = "%s is out of date: %s" % (i, old[source])
                if reason:
                    old[s] = reason
                    more = True
                    break
    for s, reason in old.items():
        if c.state(s) == "done":
            error("rests on a change", s, "%s Check the result again, or make it again." % (reason[0].upper() + reason[1:] + "."))
    for s in c.steps:
        own = {i for i, r in c.maker.items() if r == s} | {s}
        if own & {i for i, _ in c.rests[s]} or any(x[0] == s for i in own for x in c.after(i)):
            error("rests on itself", s, "Following 'Rests on' leads back to this step.")

    # results and approvals
    for i, r in c.results.items():
        w = word(r["status"], STATUS)[0]
        if not w and ("results", "status") not in absent:
            if word(r["status"], STATES)[0]:
                error("unknown word", i, "'%s' is a state of a step, not a status of a result (%s)." % (r["status"], ", ".join(STATUS)))
            else:
                error("unknown word", i, "The status '%s' is not one of: %s." % (r["status"], ", ".join(STATUS)))
        given, now = approvals(card, i), r["version"]
        last = given[-1] if given else None
        if w in ("approved", "changes requested") and (not last or last[0] != w):
            error("approval without evidence", i, "Its status is '%s', but %s." % (w, "the last review says '%s'" % last[0] if last else "no review says so"))
        yes = [x for x in given if x[0] == "approved"]
        if not yes:
            continue
        v = yes[-1][1]
        if not number(v) or not number(now):
            review("version not named", i, "The approval does not say for which version it was given." if not number(v) else "The table of results gives no version number.")
        elif number(v) < number(now) and w == "approved":
            error("approval of an old version", i, "Version %s was approved; the present one is %s." % (v, now))
        elif number(v) < number(now):
            review("new version not approved", i, "Version %s was approved; version %s needs a new approval if one is asked for." % (v, now))
        elif number(v) > number(now):
            error("approval of an old version", i, "The approval names version %s, but the table of results has only %s." % (v, now))
    if status in ("approved", "changes requested") and not any(word(r["outcome"], STATUS)[0] == status for r in card.get("reviews") or []):
        error("approval without evidence", "Status", "The card says '%s', but no review says so." % status)
    for r in card.get("reviews") or []:
        w = word(r["outcome"], STATUS)[0]
        where = "Review of %s" % r["result"]
        if ("reviews", "outcome") in absent:
            break
        if not w and not is_empty(r["outcome"]) and not re.match(r"comments?\b", r["outcome"], re.I):
            error("unknown word", where, "The outcome '%s' is not one of: approved, changes requested, comment." % r["outcome"])
        if w not in ("approved", "changes requested"):
            continue
        lack = [what for col, what in (("by", "a person"), ("when", "a date"), ("where it was said", "the place where it was said")) if is_empty(r[col])]
        if lack:
            error("approval without evidence", where, "'%s' without %s." % (w, " and without ".join(lack)))
        if MACHINE.match(r["by"]):
            error("approval without evidence", where, "'%s' comes from '%s'; only a person can say so." % (w, r["by"]))
        elif re.fullmatch("claude", r["by"], re.I):
            review("person not clear", where, "'%s' by '%s': if this is the assistant, it is no approval." % (w, r["by"]))
        if not is_empty(r["when"]) and not re.search(r"\d", r["when"]):
            review("date not clear", where, "'%s' is no date." % r["when"])

    # decisions, assumptions and questions
    for r in card.get("decisions") or []:
        lack = [col for col in ("by", "when", "where it was said") if is_empty(r[col]) and ("decisions", col) not in absent]
        if lack:
            review("decision without a source", r["id"], "It does not say: %s." % ", ".join(lack))
    for r in card.get("assumptions and open questions") or []:
        kind = word(r["kind"], KINDS)[0]
        if not kind and ("assumptions and open questions", "kind") not in absent:
            error("unknown word", r["id"], "The kind '%s' is not one of: %s." % (r["kind"], ", ".join(KINDS)))
        if is_empty(r["settled by"]) and ("assumptions and open questions", "settled by") not in absent:
            review("open question without a role" if kind != "assumed" else "assumption without a role", r["id"], "It does not say who can settle it.")
    # what is missing
    for r in card.get("missing") or []:
        if any(t == "missing" and col in ("state", "touches") for t, col in absent):
            break
        state, touched = word(r["state"], AVAILABLE)[0], [i for i, _ in refs(r["touches"])]
        if not state:
            error("unknown word", r["id"], "The state '%s' is not one of: %s." % (r["state"], ", ".join(AVAILABLE)))
            continue
        if not touched:
            review("no reason", r["id"], "It does not say which step or result waits for it.")
        for i in touched:
            if i not in c.known:
                error("unknown ID", r["id"], "It touches %s, which is not in the card." % i)
                continue
            step = i if i in c.steps else c.maker.get(i)
            now = c.state(step) if step else ""
            ready = word(c.results.get(i, {}).get("status", ""), STATUS)[0] in ("ready for review", "approved") and not step
            if state != "available" and (now == "done" or ready):
                error("done although something is missing", i, "%s (%s) is %s, so this cannot be done; use 'partial' or 'blocked'." % (r["id"], r["what"], state))
            if state == "available" and now in ("partial", "blocked"):
                review("can go on", step, "%s has arrived; take the step up again." % r["id"])
        if state != "available" and is_empty(r["go on when"]):
            review("no reason", r["id"], "It does not say what would close it.")
    print("# Session check\n")
    print("%d inputs, %d steps (%d done), %d results: %d errors, %d to review.\n"
          % (len(c.inputs), len(c.steps), sum(c.state(s) == "done" for s in c.steps), len(c.results), len(errors), len(look)))
    for title, rows in (("Errors", errors), ("To review", look)):
        if rows:
            print("## %s\n\n| # | Kind | Where | Finding |\n|---|---|---|---|" % title)
            for n, row in enumerate(rows, 1):
                print("| %d | %s |" % (n, " | ".join(x.replace("|", "\\|") for x in row)))
            print()
    if unchecked:
        print("## Not checked\n")
        for line in unchecked:
            print("- not checked: " + line)
    return 1 if errors else 0


def show_after(card, start):
    c = Card(card)
    if start not in c.known:
        print("%s is not in the card. It has: %s." % (start, ", ".join(sorted(set(c.inputs) | set(c.results) | set(c.maker))) or "no input and no result"))
        return 1
    rows = c.after(start)
    print("# What rests on %s\n" % start)
    if not rows:
        print("Nothing in this card names it under 'Rests on'." if card.get("steps") else "Not checked: the card has no table of steps.")
    else:
        print("| Step | State | Makes | Through | Approved |\n|---|---|---|---|---|")
        for s, results, through in rows:
            yes = ["%s by %s, %s" % (i, r["by"] or "nobody named", r["when"] or "no date") for i in results for w, _, r in approvals(card, i)[-1:] if w == "approved"]
            print("| %s | %s | %s | %s | %s |" % (s, c.steps[s]["state"].replace("|", "\\|"), ", ".join(results) or "–", ", ".join(through), "; ".join(yes) or "–"))
        print("\nCheck these in this order and make again only what the change touches. A new version of an approved result needs a new approval.")
    free = [i for i in c.results if i not in c.maker and i != start]
    if free:
        print("\n## Not checked\n\n- not checked: %s: no step makes %s, so the card does not say what %s on" % (", ".join(free), *(("it", "it rests") if len(free) == 1 else ("them", "they rest"))))
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("card", help="Markdown file with the session card")
    p.add_argument("--after", metavar="ID", help="list what rests on this input or result")
    a = p.parse_args()
    try:
        with open(a.card, encoding="utf-8-sig") as fh:
            lines, cards = read_card(fh.read())
    except (OSError, UnicodeDecodeError) as e:
        sys.exit("Cannot read %s: %s" % (a.card, e))
    if not cards:
        sys.exit("%s holds no session card: no line starts with '# Session –' (see references/session.md)." % a.card)
    card, lacking = parse(lines)
    return show_after(card, a.after.strip().upper()) if a.after else check(card, lacking, cards)


if __name__ == "__main__":
    sys.exit(main())
