#!/usr/bin/env python3
"""Draw fragments with an answer key from the test cases of the ACT Rules Community Group.  Standard library only.

  python evals/scripts/act_key.py <clone of act-rules/act-rules.github.io> <folder>
      checks the commit, takes one failed example of each of 24 rules drawn at random, writes input.md, key.json and excluded.csv
Rules: evals/demoted-findings/round-2.md
"""
import csv, json, pathlib, random, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from external_key import TALKS, visible

SEED, SIZE = 20261229, 24
COMMIT = "9741a95ebe8921d568d1b69af73c1a2ed02532ef"


def plain(text):
    """Markdown of an example's description without links and line breaks."""
    text = re.sub(r"\[([^\]]*)\](?:\([^)]*\)|\[[^\]]*\])", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def examples(rule):
    """(name, usable failed examples, reason when there is none) of one rule file, or None when it is not about WCAG."""
    front = rule.split("---", 2)[1]
    if "rule_type: atomic" not in front or not re.search(r"wcag2[012]:", front):
        return None
    name = re.search(r"^name: (.*)$", front, re.M).group(1).strip()
    part = re.search(r"\n### Failed\n(.*?)(?=\n### |\Z)", rule, re.S)
    found = re.findall(r"#### Failed Example \d+\s*\n(.*?)```(\w+)\n(.*?)```", part.group(1), re.S) if part else []
    usable, why = [], "no failed example"
    for text, language, code in found:
        code = re.sub(r"<!--.*?-->", "", code, flags=re.S).strip().replace("\t", "  ")
        if language != "html" or "test-assets" in code:
            why = "needs a file that is not in the example"
        elif "<script" in code:
            why = "the behaviour is in a script"
        elif TALKS.search(visible(code)):
            why = "the text talks about the fault"
        else:
            usable.append((plain(text), code))
    return name, usable, why


def main(clone, folder):
    clone, folder = pathlib.Path(clone), pathlib.Path(folder)
    head = subprocess.run(["git", "-C", str(clone), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if head != COMMIT:
        sys.exit("The clone is at %s, the sample was drawn from %s" % (head, COMMIT))
    usable, excluded = [], []
    for f in sorted((clone / "_rules").glob("*.md")):
        got = examples(f.read_text(encoding="utf-8"))
        if got:
            (usable if got[1] else excluded).append(got)
    rnd = random.Random(SEED)
    drawn = rnd.sample(usable, SIZE)
    folder.mkdir(parents=True, exist_ok=True)
    text, key = "# %d fragments of web pages\n" % SIZE, {}
    for n, (name, ex, _) in enumerate(drawn, 1):
        about, code = rnd.choice(ex)
        key["S%02d" % n] = {"group": name, "name": about}
        text += "\n## S%02d\n```html\n%s\n```\n" % (n, code)
    (folder / "input.md").write_text(text, encoding="utf-8")
    (folder / "key.json").write_text(json.dumps(key, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    with (folder / "excluded.csv").open("w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerows([["rule", "reason"]] + [[n, w] for n, _, w in excluded])
    print("%d rules with a usable failed example, %d without, %d drawn with seed %d" % (len(usable), len(excluded), SIZE, SEED))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
