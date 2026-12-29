#!/usr/bin/env python3
"""Check the cases for work in a browser. It runs no model and opens no browser.  python evals/browser/check_cases.py [cases.json]

The check covers the form: fields, words, numbers of cases, skills that exist, requests that name no skill, and expectations that contradict each other,
such as an assistant that can run nothing and is nowhere kept from claiming a result. It cannot tell whether a case is good, and a pass says nothing
about how an assistant behaves. For the examples in docs/examples/prototypes it also compares the sum of the files with the stored evidence, so that no evidence
stands beside a page that was changed later. Exit code 1 on any problem. Python standard library only."""
import collections, hashlib, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FIELDS = {"id": str, "area": str, "covers": list, "set": str, "language": str, "expect": list, "mode": str, "here": str, "material": str, "request": str, "checks": list, "must_not": list}
WORDS = {"area": ("prototype", "visual"), "set": ("development", "held-out"), "language": ("en", "vi", "mixed"), "mode": ("build", "change", "look", "review", "correct", "none"),
         "here": ("browser", "preview", "nothing")}
LEAST = {("area", "prototype"): 24, ("area", "visual"): 40, ("set", "held-out"): 20, ("language", "vi"): 15, ("language", "en"): 20, ("here", "nothing"): 3, ("here", "preview"): 2}
TOPICS = {"prototype": ("new prototype", "existing prototype", "screenshot", "technical input", "missing runtime", "multiple viewports", "review only", "continuation", "missing design system",
                        "incomplete requirements", "error recovery"),
          "visual": ("routing", "scope", "detection", "false positive", "screenshot only", "fallback", "accessibility", "evidence", "severity", "consolidation", "correction", "retest")}
VIET = re.compile("[à-ỹÀ-ỸđĐ]")


def faults(c, skills):
    out = ["the field %s is missing" % f for f in FIELDS if f not in c] + ["%s is no field of a case" % f for f in c if f not in FIELDS]
    out += ["the field %s is no %s" % (f, t.__name__) for f, t in FIELDS.items() if f in c and not isinstance(c[f], t)]
    if out:
        return out
    out += ["the %s %r is not one of: %s" % (f, c[f], ", ".join(w)) for f, w in WORDS.items() if c[f] not in w]
    out += ["the skill %s does not exist" % s for s in c["expect"] if s not in skills]
    if not c["expect"]:
        out.append("no skill is expected")
    if not re.match(r"(Invented|Giả định)\.", c["material"]):
        out.append("the material does not begin by saying that it is invented")
    if (c["language"] != "en") != bool(VIET.search(c["material"] + c["request"])):
        out.append("the text is not in the language %s" % c["language"])
    if re.search(r"(?<![\w-])xnm-[a-z]", c["request"]):
        out.append("the request names a skill")
    if not c["checks"] or [k.get("id") for k in c["checks"]] != ["C%d" % (n + 1) for n in range(len(c["checks"]))] or not all(k.get("text") for k in c["checks"]):
        out.append("the checks are not numbered C1, C2 and so on, each with a text")
    if not c["must_not"] or not all(isinstance(m, str) and m for m in c["must_not"]):
        out.append("nothing says what must not happen")
    if c["mode"] == "review" and "review only" in c["covers"] and not any(re.search(r"chang|sửa", m, re.I) for m in c["must_not"]):
        out.append("a review without changes does not forbid a change")
    return out


def check(data, skills):
    cases = data.get("cases") or []
    out = [] if data.get("about") else ["the file has no `about`"]
    for field, what in (("id", "the ID"), ("request", "the request")):
        out += ["%s stands twice: %s" % (what, str(k)[:50]) for k, n in collections.Counter(c.get(field) for c in cases).items() if n > 1]
    for c in cases:
        out += ["%s: %s" % (c.get("id"), f) for f in faults(c, skills)]
    for (field, word), least in LEAST.items():
        n = sum(c.get(field) == word for c in cases)
        if n < least:
            out.append("only %d cases have the %s '%s', at least %d are needed" % (n, field, word, least))
    for area, topics in TOPICS.items():
        have = {t for c in cases if c.get("area") == area for t in c.get("covers", [])}
        out += ["no %s case covers: %s" % (area, t) for t in topics if t not in have]
    return out


def stale(folder):
    """Examples whose files are no longer those of the stored run."""
    out = []
    for run in sorted(folder.glob("*/evidence/run.json")):
        r = json.loads(run.read_text(encoding="utf-8"))
        page = run.parent.parent
        out += ["%s: the evidence belongs to another version of %s; run it again" % (page.name, f) for f, s in r["files"].items()
                if not (page / f).is_file() or hashlib.sha256((page / f).read_bytes()).hexdigest() != s]
        if r["status"] != "passed":
            out.append("%s: the stored run did not pass" % page.name)
        if r["digest"][:12] not in (page / "README.md").read_text(encoding="utf-8"):
            out.append("%s: README.md names another version than the evidence" % page.name)
    return out


def main(argv):
    path = pathlib.Path(argv[0]) if argv else HERE / "cases.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    found = check(data, {f.parent.name for f in ROOT.glob("plugins/*/*/skills/*/SKILL.md")}) + stale(ROOT / "docs" / "examples" / "prototypes")
    for f in found:
        print("FAIL", f)
    print("%d cases: %s" % (len(data.get("cases") or []), "%d PROBLEMS" % len(found) if found else "the form is right. No assistant was asked."))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
