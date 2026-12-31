#!/usr/bin/env python3
"""Tests of check_skill_pages.py.  Run: python tools/test_check_skill_pages.py"""
import sys
import check_skill_pages as c


REST = "- **Not for:** x.\n- **Example:** y.\n"
GROUND = "**Foundation.** [A 1990](sources.md#a90) found it. *Evidence: strong.* **In the skill:** first this.\n\n"


def card(n, body="**Q?**\n\n" + GROUND + REST):
    return "### T · `%s`\n%s\n" % (n, body)


A = {"one": ["xnm-a", "xnm-b"], "two": ["xnm-c"]}
CASES = [
    ("complete", {"one": "# P\n" + card("xnm-a") + "## G\n" + card("xnm-b") + "---\n"}, 0),
    ("a card missing", {"one": card("xnm-a")}, 1),
    ("a card of another area", {"one": card("xnm-a") + card("xnm-b") + card("xnm-c")}, 1),
    ("a card twice", {"one": card("xnm-a") + card("xnm-b") + card("xnm-a")}, 1),
    ("no example", {"one": card("xnm-a") + card("xnm-b", "**Q?**\n\n" + GROUND + "- **Not for:** x.\n")}, 1),
    ("no foundation", {"one": card("xnm-a") + card("xnm-b", "**Q?**\n\n" + REST)}, 1),
    ("a word for the evidence that is none of the four", {"one": card("xnm-a") + card("xnm-b", "**Q?**\n\n" + GROUND.replace("strong", "good") + REST)}, 1),
    ("a page without an area", {"three": card("xnm-a")}, 1),
    ("no page at all", {}, 0, ""),
]
LIST = '| <a id="a90"></a>A 1990 |'
FULL = {"one": card("xnm-a") + card("xnm-b")}
CASES += [("a work that is not listed", FULL, 1, ""), ("a work nobody names", FULL, 1, LIST + '| <a id="b91"></a>B 1991 |')]
bad = [n for n, pages, want, *listed in CASES if len(c.check(A, pages, listed[0] if listed else LIST)[0]) != want]
print("FAILED: %s" % bad if bad else "ALL PASSED (%d)" % len(CASES))
sys.exit(1 if bad else 0)
