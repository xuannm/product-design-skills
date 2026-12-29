#!/usr/bin/env python3
"""Tests of check_counts.py.  Run: python tools/test_check_counts.py"""
import sys
import check_counts as c

A = {"Design system": 8}
CASES = [
    ("107 skills in 1 plugin.", 0), ("106 skills in 1 plugin.", 1), ("Three skills do this.", 0),
    ("#### 7 · Design system\n\nReusable. 8 skills.", 0), ("#### 7 · Design system\n\nReusable. 9 skills.", 1),
    ("#### 7 · Design system\n## Next\n107 skills", 0), ("the eleven workflows", 1), ("The twelve workflows", 0), ("12 workflows", 0), ("two workflows can follow", 0),
    ("version 1.107 skills", 0),
]
bad = [t for t, n in CASES if len(c.faults("x", t, 107, 12, A)) != n]
print("FAILED: %s" % bad if bad else "ALL PASSED (%d)" % len(CASES))
sys.exit(1 if bad else 0)
