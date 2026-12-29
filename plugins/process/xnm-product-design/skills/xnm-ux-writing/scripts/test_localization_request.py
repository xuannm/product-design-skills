#!/usr/bin/env python3
"""Tests of localization_request.py with invented texts. The last line must be ALL PASSED."""
import copy, csv, json, os, pathlib, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import localization_request as l

bad = done = 0


def check(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:300])


ROWS = [{"Key": "cart.pay", "Role": "Button", "Proposed": "Pay {amount}", "Max_Chars": "14", "Status": "DRAFT", "Localization_Note": "a command"},
        {"Key": "cart.hint", "Role": "message", "Proposed": "Your cart is kept for 30 minutes", "Status": "HOLD"},
        {"Key": "", "Proposed": "No ID"}, {"Key": "cart.pay", "Proposed": "Twice"}, {"Key": "cart.empty", "Proposed": "  "}]
request, left = l.build(ROWS, "shop", "en-US", ["vi-VN", "ar"], "ecommerce")
check("one text is ready", [s["string_id"] for s in request["strings"]] == ["cart.pay"], request)
check("four rows are left out, each with its reason", len(left) == 4 and all(w in " ".join(left) for w in ("HOLD", "no ID", "twice", "no text")), left)
s = request["strings"][0]
check("limit, variable, role and note go along", s["character_limit"] == 14 and s["placeholders"] == ["{amount}"] and s["context"] == {"role": "button", "interaction_context": "a command"}, s)
check("a review table: the new text, and the old one where it is kept", [x["source_text"] for x in l.build([{"Key": "a", "Before": "x", "After": "y", "Decision": "REWRITE"},
      {"Key": "b", "Before": "z", "After": "", "Decision": "KEEP"}], "p", "vi", ["en"])[0]["strings"]] == ["y", "z"])
for name, args in (("no source language", ("p", "", ["vi"])), ("no target language", ("p", "en", [])), ("the source as target", ("p", "en", ["en"])), ("a word instead of a tag", ("p", "en", ["viet nam"]))):
    try:
        l.build(ROWS, *args)
        check(name + " is refused", False)
    except ValueError:
        check(name + " is refused", True)
ok = {"contract": "localization-result/1", "project_id": "shop", "source_locale": "en-US", "count": {}, "results": [
    {"string_id": "cart.pay", "locale": "vi-VN", "outcome": "translated", "target_text": "Trả {amount}", "status": "AI_CHECKED"},
    {"string_id": "cart.pay", "locale": "ar", "outcome": "blocked", "target_text": "", "status": "BLOCKED", "open_question": "Pay or order?"}]}
rows, faults, open_ = l.received(request, ok)
check("a whole result has no fault", not faults and len(rows) == 2, faults)
check("what is blocked is open, with its question", open_ == ["cart.pay, ar: blocked: Pay or order?"], open_)


def broken(change):
    x = copy.deepcopy(ok)
    change(x)
    return " ".join(l.received(request, x)[1])


for name, change, word in (("a missing language", lambda x: x["results"].pop(), "missing"), ("a changed variable", lambda x: x["results"][0].update(target_text="Trả {tien}"), "variables"),
                           ("a text nobody asked for", lambda x: x["results"].append({"string_id": "z", "locale": "ar", "outcome": "kept"}), "not asked"),
                           ("one text twice", lambda x: x["results"].append(x["results"][0]), "twice"), ("translated without a text", lambda x: x["results"][0].update(target_text=""), "no text"),
                           ("another project", lambda x: x.update(project_id="other"), "another project"), ("another contract", lambda x: x.update(contract="localization-result/2"), "contract")):
    check(name + " is found", word in broken(change), broken(change))
long = copy.deepcopy(ok)
long["results"][0]["target_text"] = "Thanh toán ngay {amount}"
check("too long is an open point", any("limit 14" in o for o in l.received(request, long)[2]))
field = copy.deepcopy(request)
field["strings"][0]["domain_context"] = {"state": "x"}
check("facts of a field stay unchecked", any("rules of the field" in o for o in l.received(field, ok)[2]))
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    with open(t / "copy.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["Key", "Role", "Proposed", "Max_Chars", "Status", "Localization_Note"])
        w.writeheader()
        w.writerows(ROWS)
    before = (t / "copy.csv").read_bytes()
    run = lambda *a: subprocess.run([sys.executable, "-B", l.__file__] + list(a), cwd=t, capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    r = run("build", "copy.csv", "--id", "shop", "--source", "en-US", "--targets", "vi-VN,ar", "--domain", "ecommerce")
    check("the program writes the request and says that nothing is translated", r.returncode == 0 and "Nothing is translated" in r.stdout and json.loads((t / "request.json").read_text(encoding="utf-8")) == request, r.stdout + r.stderr)
    (t / "result.json").write_text(json.dumps(ok), encoding="utf-8")
    r = run("received", "request.json", "result.json", "--out", "returned.csv")
    check("the program reads the result", r.returncode == 0 and "no translation was judged" in r.stdout and len(l.table(t / "returned.csv")) == 2, r.stdout + r.stderr)
    check("the table that was read is unchanged", (t / "copy.csv").read_bytes() == before)
    check("without arguments it explains itself", run().returncode == 2)
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
