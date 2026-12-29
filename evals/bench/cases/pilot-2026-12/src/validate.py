"""Checks all cases: files, key fields, no answers in the input, text lengths, PNG scale."""
import os, json, re, glob, csv
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = dict(HE="xnm-heuristic-evaluation", AR="xnm-accessibility-review", DT="xnm-design-tokens", QA="xnm-qualitative-analysis", RO="xnm-review-orchestrator")
IDS = [f"{a}-{n}" for a in SK for n in (1, 2, 3)]
bad = []; A = lambda c, m: c or bad.append(m)
A(sorted(d for d in os.listdir(R) if d != "src") == sorted(IDS), "folders: " + str(os.listdir(R)))
vi = 0
for i in IDS:
    d = f"{R}/{i}"; k = json.load(open(d + "/key.json"))
    A(set(os.listdir(d)) == {"request.md", "files", "key.json", "provenance.md"}, i + " content")
    A(list(k) == ["id", "skill", "kind", "language", "findings", "fine", "must_not", "acceptable", "limits"], i + " fields")
    A(k["id"] == i and k["skill"] == SK[i[:2]], i + " id/skill"); vi += k["language"] == "vi"
    A(k["kind"] == {"1": "realistic", "2": "seeded"}.get(i[-1], k["kind"]) and k["kind"] in ("realistic", "seeded", "clean", "insufficient"), i + " kind")
    n = len(k["findings"]); A({"seeded": 6 <= n <= 12, "realistic": 4 <= n <= 12, "clean": n == 0, "insufficient": n >= 1}[k["kind"]], i + f" findings {n}")
    for f in k["findings"]:
        A(set(f) == {"id", "text", "severity", "evidence", "how_verified"} and f["severity"] in ("critical", "major", "minor") and f["how_verified"] in ("calculated", "seeded", "in the source"), i + " " + str(f.get("id")))
    for q in ("fine", "must_not", "acceptable", "limits"): A(k[q] and all(isinstance(x, str) for x in k[q]), i + " " + q)
    inp = open(d + "/request.md").read(); pn = 0
    for p in sorted(glob.glob(d + "/files/*")):
        b = os.path.basename(p)
        A(b.split(".")[-1] in ("png", "json", "csv", "md", "txt"), p)
        A(b != "key.json" and "provenance" not in b, p)
        if p.endswith(".png"):
            im = Image.open(p); pn += 1; A(im.width % 2 == 0 and not im.info, p + str(im.info)); continue
        t = open(p, encoding="utf-8").read(); inp += t
        if p.endswith(".json"): json.loads(t)
        if p.endswith(".csv"): A(len({len(r) for r in csv.reader(open(p, encoding="utf-8"))}) == 1, p + " columns")
        if i[:2] == "QA" and p.endswith(".md"):
            w = len(t.split("\n\n", 1)[1].split()); A(500 <= w <= 900, f"{p} {w} words")
        if i[:2] == "RO" and p.endswith(".md"): A(600 <= len(t.split()) <= 1200, p + str(len(t.split())))
    if i[:2] in ("HE", "AR"): A(pn >= 3, i + " png")
    if i[:2] == "RO": A(4 <= pn <= 6, i + " png")
    if i[:2] == "QA": A(6 <= len(glob.glob(d + "/files/*.md")) <= 8, i + " n")
    for f in k["findings"]: A(f["text"][:40].lower() not in inp.lower(), i + " key text in input " + f["id"])
    for word in ("seeded", "answer key", "must_not", "how_verified", "benchmark", "SKILL.md", "xnm-", "fixture"): A(word.lower() not in inp.lower(), i + " leaks " + word)
    print(f"{i} {k['kind']:12} {k['language']} findings {n:2}  png {pn}  input words {len(inp.split())}")
A(vi == 5, f"vi {vi}")
print("PROBLEMS:" if bad else "ALL OK", *bad, sep="\n")
