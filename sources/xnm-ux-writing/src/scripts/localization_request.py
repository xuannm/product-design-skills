#!/usr/bin/env python3
"""Hand source texts over for translation as one file, and look at what comes back. Standard library only, no network, no other library needed.

  python localization_request.py build copy.csv --id <project> --source en-US --targets vi-VN,de-DE [--domain <field>] [--out request.json]
  python localization_request.py received request.json result.json [--out returned.csv]

build    makes a file of the contract localization-request/1 (references/contracts/) from the table Copy, WritingReview or any table with an ID and a
         text. A row on HOLD, without an ID or without a text is left out and named: a sentence nobody has decided on is not sent to translation.
received compares the result (localization-result/1) with the request: is every text there in every language, did the variables stay, what is open.
         It does not judge a translation. Facts of a field, such as payment or health, still go back to whoever owns them.
Exit code 1: something is missing or wrong. The files that are read are never changed.
"""
import collections, csv, json, pathlib, re, sys

TAG = re.compile(r"[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*")
VARIABLE = re.compile(r"\{\{?\s*[\w.]+\s*\}?\}|\{\s*[\w.]+\s*,|%(?:\d+\$)?[-+ 0#]*\d*(?:\.\d+)?(?:l|ll|h)?[sdifux@]|\$\{[\w.]+\}")
IDS, TEXTS = ("String_ID", "Key", "ID"), ("Proposed", "After", "Source_Text", "EN", "Text")
ROLES = {"button", "state", "title", "label", "message", "warning", "voice_prompt", "voice_response"}
OUTCOMES = {"translated", "kept", "blocked", "excluded", "missing"}


def table(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def first(row, names):
    return next(((row.get(n) or "").strip() for n in names if (row.get(n) or "").strip()), "")


def variables(text):
    return collections.Counter(re.sub(r"\s+", "", v) for v in VARIABLE.findall(text or ""))


def build(rows, project, source, targets, domain=""):
    """(request, rows left out as sentences)"""
    for tag in [source] + targets:
        if not TAG.fullmatch(tag):
            raise ValueError("%r is no language tag such as en-US or vi" % tag)
    if not project or not targets or len(set(targets)) != len(targets) or source in targets:
        raise ValueError("a project name, a source language and target languages that differ from it and from each other are needed")
    out, left, seen = [], [], set()
    for n, r in enumerate(rows, 2):
        key, text = first(r, IDS), first(r, TEXTS)
        # a review that keeps a sentence may leave After empty: then Before is the text
        text = text or (first(r, ("Before",)) if first(r, ("Decision",)).upper() == "KEEP" else "")
        why = ("no ID" if not key else "the ID stands twice" if key in seen else "no text" if not text else
               "on HOLD" if "HOLD" in (first(r, ("Status",)).upper(), first(r, ("Decision",)).upper()) else "")
        if why:
            left.append("row %d%s: %s" % (n, " (%s)" % key if key else "", why))
            continue
        seen.add(key)
        role = first(r, ("Role",)).lower()
        x = {"string_id": key, "source_text": text}
        if first(r, ("Risk",)) in ("1", "2", "3"):
            x["risk"] = first(r, ("Risk",))
        if first(r, ("Max_Chars",)).isdigit() and int(first(r, ("Max_Chars",))):
            x["character_limit"] = int(first(r, ("Max_Chars",)))
        if variables(text):
            x["placeholders"] = sorted(variables(text))
        context = {k: v for k, v in (("role", role if role in ROLES else ""), ("screen", first(r, ("Screen",))), ("channel", first(r, ("Channel",))), ("condition", first(r, ("Condition", "Trigger"))),
                                     ("consequence", first(r, ("Consequence",))), ("interaction_context", first(r, ("Localization_Note",))), ("spec_reference", first(r, ("Spec_Ref",)))) if v}
        if context:
            x["context"] = context
        out.append(x)
    request = {"contract": "localization-request/1", "project_id": project, "source_locale": source, "target_locales": targets, "strings": out}
    if domain:
        request["domain"] = domain
    return request, left


def received(request, result):
    """(rows of the table, faults, what is open)"""
    faults, open_, rows = [], [], []
    for name, x, wanted in (("request", request, "localization-request/1"), ("result", result, "localization-result/1")):
        if not isinstance(x, dict) or x.get("contract") != wanted:
            return [], ["the %s is no file of the contract %s; another number needs another version of this script" % (name, wanted)], []
    if request.get("project_id") != result.get("project_id") or request.get("source_locale") != result.get("source_locale"):
        faults.append("the result belongs to another project or source language")
    asked = {s["string_id"]: s for s in request["strings"]}
    found = {}
    for r in result.get("results", []):
        key = (r.get("string_id"), r.get("locale"))
        if key[0] not in asked or key[1] not in request["target_locales"]:
            faults.append("%s, %s: was not asked for" % key)
        elif key in found:
            faults.append("%s, %s: stands twice" % key)
        elif r.get("outcome") not in OUTCOMES:
            faults.append("%s, %s: unknown outcome %r" % (*key, r.get("outcome")))
        found.setdefault(key, r)
    for locale in request["target_locales"]:
        for key, s in asked.items():
            r = found.get((key, locale), {"outcome": "missing"})
            text, notes = r.get("target_text") or "", []
            if r["outcome"] == "missing":
                faults.append("%s, %s: missing" % (key, locale))
            elif r["outcome"] in ("translated", "kept") and not text.strip():
                faults.append("%s, %s: called %s, but there is no text" % (key, locale, r["outcome"]))
            elif r["outcome"] == "translated" and variables(text) != variables(s["source_text"]) and "plural" not in s["source_text"]:
                faults.append("%s, %s: the variables are not those of the source" % (key, locale))
            limit = s.get("character_limit")
            if limit and len(text) > limit:
                notes.append("%d characters, limit %d" % (len(text), limit))
            if r["outcome"] == "blocked":
                notes.append("blocked: " + (r.get("open_question") or r.get("reason") or "no reason given"))
            if r.get("domain_validation") == "required" or s.get("domain_context") and r.get("domain_validation") != "not required":
                notes.append("the rules of the field are not checked")
            open_ += ["%s, %s: %s" % (key, locale, n) for n in notes]
            rows.append({"Key": key, "Locale": locale, "Source_Text": s["source_text"], "Target": text, "Outcome": r["outcome"], "Status": r.get("status", ""), "Open": "; ".join(notes)})
    return rows, faults, open_


def main(argv=None):
    argv, options = list(sys.argv[1:] if argv is None else argv), {}
    while any(a.startswith("--") for a in argv):
        i = next(i for i, a in enumerate(argv) if a.startswith("--"))
        if argv[i] not in ("--id", "--source", "--targets", "--domain", "--out") or i + 1 >= len(argv):
            print(__doc__)
            return 2
        options[argv[i]] = argv[i + 1]
        del argv[i:i + 2]
    try:
        if argv[:1] == ["build"] and len(argv) == 2:
            request, left = build(table(argv[1]), options.get("--id", ""), options.get("--source", ""), [t.strip() for t in options.get("--targets", "").split(",") if t.strip()], options.get("--domain", ""))
            for l in left:
                print("LEFT OUT", l)
            if not request["strings"]:
                print("No text is ready for translation; no file was written")
                return 1
            out = pathlib.Path(options.get("--out", "request.json"))
            out.write_text(json.dumps(request, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("%s: %d texts from %s for %s, %d left out. Nothing is translated or checked yet" % (out, len(request["strings"]), request["source_locale"], ", ".join(request["target_locales"]), len(left)))
            return 0
        if argv[:1] == ["received"] and len(argv) == 3:
            request, result = (json.loads(pathlib.Path(a).read_text(encoding="utf-8-sig")) for a in argv[1:])
            rows, faults, open_ = received(request, result)
            for word, lines in (("FAULT", faults), ("OPEN", open_)):
                for l in lines:
                    print(word, l)
            for locale in dict.fromkeys(r["Locale"] for r in rows):
                count = collections.Counter(r["Outcome"] for r in rows if r["Locale"] == locale)
                print("%s: %s = %d texts" % (locale, ", ".join("%d %s" % (n, w) for w, n in sorted(count.items())), sum(count.values())))
            if options.get("--out") and rows:
                with open(options["--out"], "w", encoding="utf-8-sig", newline="") as f:
                    w = csv.DictWriter(f, fieldnames=list(rows[0]))
                    w.writeheader()
                    w.writerows(rows)
            print("%d faults, %d open points. Complete is not the same as right: no translation was judged here" % (len(faults), len(open_)))
            return 1 if faults else 0
    except (ValueError, KeyError, OSError) as why:
        print("Not done: %s" % why)
        return 2
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
