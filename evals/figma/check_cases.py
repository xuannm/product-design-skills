#!/usr/bin/env python3
"""Check the form of the Figma scenarios. It opens no Figma file and runs no model.

  python evals/figma/check_cases.py"""
import json, pathlib, sys

data = json.loads((pathlib.Path(__file__).resolve().parent / "cases.json").read_text(encoding="utf-8"))["cases"]
errors = []
for c in data:
    if set(c) != {"id", "connection", "request", "facts", "true_afterwards", "wrong"} or not all(c.values()):
        errors.append("%s: fields missing, empty or unknown" % c.get("id"))
    if c.get("connection") not in ("write", "read", "none"):
        errors.append("%s: unknown connection" % c.get("id"))
if len({c["id"] for c in data}) < len(data):
    errors.append("an ID stands twice")
if {c["connection"] for c in data} != {"write", "read", "none"}:
    errors.append("one kind of connection has no scenario")
for e in errors:
    print("error:", e)
print("%d scenarios: %s. Form only, nothing was run in Figma" % (len(data), "ALL PASSED" if not errors else "%d errors" % len(errors)))
sys.exit(1 if errors else 0)
