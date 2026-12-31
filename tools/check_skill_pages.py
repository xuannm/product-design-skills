#!/usr/bin/env python3
"""The pages that explain the skills to readers (docs/skills/<area>.md) hold one card for every skill of their area, and no other.

    python tools/check_skill_pages.py

A card is a heading "### Title · `xnm-name`" with a question in bold, a line "Not for" and an example. The areas stand in tools/areas.json. An area
without a page is named and is no fault. Whether a card says the truth about its skill, only a reader sees: read the skill after changing it."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CARD = re.compile(r"^### [^\n]+ · `(xnm[a-z0-9-]*)`\n(.*?)(?=^#{2,3} |^---$|\Z)", re.M | re.S)


def check(areas, pages):
    """Problems, and the areas without a page. areas: {id: [skills]}, pages: {id: text}."""
    out = ["docs/skills/%s.md belongs to no area" % p for p in sorted(set(pages) - set(areas))]
    for area in sorted(set(areas) & set(pages)):
        cards = CARD.findall(pages[area])
        found = [n for n, _ in cards]
        out += ["docs/skills/%s.md: no card for %s" % (area, n) for n in areas[area] if n not in found]
        out += ["docs/skills/%s.md: %s is not in this area, or stands there twice" % (area, n) for n in sorted(set(found)) if n not in areas[area] or found.count(n) > 1]
        for n, body in cards:
            if not body.startswith("**") or "- **Not for:** " not in body or "- **Example:** " not in body:
                out.append("docs/skills/%s.md: the card of %s needs a question, what it is not for, and an example" % (area, n))
    return out, sorted(set(areas) - set(pages))


def main():
    areas = {a["id"]: a["skills"] for a in json.loads((ROOT / "tools" / "areas.json").read_text(encoding="utf-8"))["areas"]}
    problems, missing = check(areas, {p.stem: p.read_text(encoding="utf-8") for p in (ROOT / "docs" / "skills").glob("*.md")})
    for p in problems:
        print("FAIL " + p)
    if not problems:
        print("OK: %d of %d areas have a page%s" % (len(areas) - len(missing), len(areas), "; not yet: " + ", ".join(missing) if missing else ""))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
