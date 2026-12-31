#!/usr/bin/env python3
"""Tests of check_skill_pages.py.  Run: python tools/test_check_skill_pages.py"""
import sys
import check_skill_pages as c


def card(n, body="**Q?**\n\nHow.\n\n- **Not for:** x.\n- **Example:** y.\n"):
    return "### T · `%s`\n%s\n" % (n, body)


A = {"one": ["xnm-a", "xnm-b"], "two": ["xnm-c"]}
CASES = [
    ("complete", {"one": "# P\n" + card("xnm-a") + "## G\n" + card("xnm-b") + "---\n"}, 0),
    ("a card missing", {"one": card("xnm-a")}, 1),
    ("a card of another area", {"one": card("xnm-a") + card("xnm-b") + card("xnm-c")}, 1),
    ("a card twice", {"one": card("xnm-a") + card("xnm-b") + card("xnm-a")}, 1),
    ("no example", {"one": card("xnm-a") + card("xnm-b", "**Q?**\n\n- **Not for:** x.\n")}, 1),
    ("a page without an area", {"three": card("xnm-a")}, 1),
    ("no page at all", {}, 0),
]
bad = [n for n, pages, want in CASES if len(c.check(A, pages)[0]) != want]
print("FAILED: %s" % bad if bad else "ALL PASSED (%d)" % len(CASES))
sys.exit(1 if bad else 0)
