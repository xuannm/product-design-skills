#!/usr/bin/env python3
"""Build the pack for human reviewers.  Run: python evals/human-review/make_pack.py   Rules: PROTOCOL.md

Writes pack/pair-1.md to pair-6.md and key.json. An existing key.json is used again, so that the order stays the same.
Only the Python standard library is used.
"""
import hashlib
import json
import pathlib
import random
import re

HERE = pathlib.Path(__file__).resolve().parent
EVALS = HERE.parent
ROUNDS = ("2026-12-27", "2026-12-27-round-2")
ARMS = ("with-library", "without-library")
CODE = r"[A-Z][A-Z0-9]{1,6}(?:-[A-Z0-9]{1,5})?-\d{1,3}"
NAMES = re.compile(r"\bskills?\b|\blibrary\b|\bplugins?\b|\b\w*[- ]?packs?\b|SKILL\.md|\w+\.py\b|audit checklist|codes in brackets|"
                   r"\bI applied\b|\bapplied\b[^.]*\b(?:checks|rules)\b|industry[- ]specific|node ID|(?<![\w|-])--[a-z]\w+", re.I)


def eligible():
    out = {}
    for r in ROUNDS:
        for d in (EVALS / "results" / r).glob("*/*"):
            if all((d / a / "run-1" / "answer.md").exists() for a in ARMS):
                out["%s/%s" % (d.parent.name, d.name)] = d
    return out


def neutral(text, material):
    """Remove names and codes; the same function for both answers."""
    known = set(re.findall(CODE, material))
    out = []
    text = re.sub(r"\A\s*# [^\n]*\n", "", text)   # the title of a report names the kind of review
    for line in text.split("\n"):
        if NAMES.search(line):
            table = line.lstrip().startswith("|")
            if not table:
                parts = re.split(r"(?<=[.!?])\s+", line)
                kept = [p for p in parts if not NAMES.search(p)]
                if 2 * len(kept) <= len(parts):
                    continue
                line = " ".join(kept)
        codes = [c for c in re.findall(r"\b%s\b" % CODE, line) if c not in known and not c.startswith(("ISO-", "UTF-", "SHA-"))]
        for c in sorted(set(codes), key=len, reverse=True):
            line = re.sub(r"\b%s\b" % re.escape(c), "\0", line)
        if codes:
            line = re.sub(r"\0(?:\s*[,;/·]\s*\0)*", "\0", line)
            line = re.sub(r"\0\s*[,;]\s*|\s*[,;]\s*\0", "", line)
            line = re.sub(r"\s*\(\s*\0\s*\)|\s*\[\s*\0\s*\]", "", line).replace("\0", "")
            line = re.sub(r"\(\s*[,;]?\s*\)", "", line)
        out.append(line)
    text = drop_empty_columns("\n".join(out)).strip() + "\n"
    # what is left of a line in italics that lost its first or last sentence
    return "\n".join(l.replace("*", "") if re.fullmatch(r"\*?[^*]*\*?", l) and l.count("*") == 1 else l for l in text.split("\n"))


def drop_empty_columns(text):
    """A column with a heading and no content left is removed."""
    lines, i, out = text.split("\n"), 0, []
    while i < len(lines):
        j = i
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            j += 1
        if j - i >= 3:
            rows = [re.split(r"(?<!\\)\|", l.strip().strip("|")) for l in lines[i:j]]
            n = len(rows[0])
            if all(len(r) == n for r in rows) and any(c.strip() for r in rows[2:] for c in r):   # an empty form stays
                keep = [c for c in range(n) if any(r[c].strip() for r in rows[2:]) or not rows[0][c].strip()]
                if len(keep) < n:
                    lines[i:j] = ["| " + " | ".join(r[c].strip() for c in keep) + " |" for r in rows]
            out += lines[i:j]
            i = j
        else:
            out.append(lines[i])
            i += 1
    return "\n".join(out)


def shift(text, levels):
    """Headings of an answer go below the headings of the pack."""
    return re.sub(r"(?m)^(#{1,6}) ", lambda m: "#" * min(6, len(m.group(1)) + levels) + " ", text)


def main():
    cases = eligible()
    picked = sorted(cases, key=lambda c: hashlib.sha256(c.encode()).hexdigest())[:6]
    keyfile = HERE / "key.json"
    if keyfile.exists():
        key = json.loads(keyfile.read_text(encoding="utf-8"))
    else:
        rnd = random.SystemRandom()
        rnd.shuffle(picked)
        key = {"pair-%d" % i: {"case": c, "round": cases[c].parent.parent.name, "report-1": ARMS[k], "report-2": ARMS[1 - k]}
               for i, c in enumerate(picked, 1) for k in [rnd.randrange(2)]}
        keyfile.write_text(json.dumps(key, indent=1) + "\n", encoding="utf-8")
    (HERE / "pack").mkdir(exist_ok=True)
    for pair, k in key.items():
        case = EVALS / k["case"]
        prompt = (case / "prompt.md").read_text(encoding="utf-8").split("---", 2)[2].strip()
        files = {f.name: f.read_text(encoding="utf-8").strip() for f in sorted((case / "files").iterdir())} if (case / "files").is_dir() else {}
        prompt = re.sub(r"\s*--\w+", "", prompt)
        text = ["# %s\n" % pair.replace("-", " ").capitalize(), "## Request\n", "\n".join("> " + l for l in prompt.split("\n")) + "\n", "## Material\n"]
        for n, t in files.items():
            text.append("**%s**\n\n````\n%s\n````\n" % (n, t))
        for r in (1, 2):
            answer = (EVALS / "results" / k["round"] / k["case"] / k["report-%d" % r] / "run-1" / "answer.md").read_text(encoding="utf-8")
            text.append("---\n\n## Report %d\n" % r)
            text.append(shift(neutral(answer, prompt + "\n".join(files.values())), 2))
        (HERE / "pack" / (pair + ".md")).write_text("\n".join(text), encoding="utf-8")
    print("%d pairs" % len(key))


if __name__ == "__main__":
    main()
