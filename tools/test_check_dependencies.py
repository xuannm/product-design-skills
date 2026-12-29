#!/usr/bin/env python3
"""Tests of check_dependencies.py: a sound table passes, and each planted fault is reported. Run: python tools/test_check_dependencies.py"""
import importlib.util, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_dependencies", HERE / "check_dependencies.py")
cd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cd)
results = []
words = lambda title, w: "| %s | Means |\n|---|---|\n%s\n" % (title, "".join("| `%s` | x |\n" % x for x in w))
HEAD = words("Word", cd.NEEDED) + words("State", cd.STATES) + words("Word", cd.REACHED) + "| " + " | ".join(cd.COLUMNS) + " |\n" + "|---" * 7 + "|\n"
SKILL = "| `flow-drawing` | skill | conditional: several screens | `xnm-far` | A table by hand | every state was covered | WF-01 S1, S2 |\n"
FILE = "| `old-version` | evidence | required | design lead | Look at the new one alone | what changed | WF-01 S2 |\n"
TOOL = "| `run-code` | tool | optional | a runtime | By hand | a script ran | WF-01 S1 |\n"
STEPS = {"WF-01": {"S1": {"xnm-far", "xnm-near"}, "S2": {"xnm-far"}}}


def problems(rows=SKILL + FILE + TOOL, steps=STEPS, head=HEAD):
    return cd.check_file(head + rows, steps, {"xnm-far", "xnm-near", "xnm-runs"}, {"xnm-runs"}, {"xnm-far"})


def fault(name, words, *change, **args):
    text = SKILL + FILE + TOOL
    for old, new in zip(change[::2], change[1::2]):
        assert old in text, old
        text = text.replace(old, new, 1)
    found = problems(text, **args)
    results.append(any(words in p for p in found))
    print("%s  %s" % ("PASS" if results[-1] else "FAIL", name))
    if not results[-1]:
        print("      reported: %s" % found)


results.append(problems() == [])
print("%s  a sound file passes" % ("PASS" if results[-1] else "FAIL"), "" if results[-1] else problems())
fault("a step that does not exist", "goes on with WF-01 S9, which does not exist", "WF-01 S2 |\n| `run", "WF-01 S9 |\n| `run")
fault("a workflow that does not exist", "WF-07 S2, which does not exist", "| what changed | WF-01 S2", "| what changed | WF-07 S2")
fault("a kind nobody knows", "is no kind", "| evidence |", "| paper |")
fault("a word for 'needed' nobody knows", "does not say how much it is needed", "| required |", "| mandatory |")
fault("conditional without its condition", "needs its condition", "conditional: several screens", "conditional")
fault("required with a condition", "a condition stands behind", "| required |", "| required: sometimes |")
fault("a skill that does not exist", "names the skill xnm-gone", "`xnm-far`", "`xnm-gone`")
fault("a capability described twice", "described twice", "`old-version`", "`run-code`")
fault("nothing is done without it", "no way on", "Look at the new one alone", "None")
fault("nothing is ruled out without it", "must not be claimed", "| what changed |", "| none |")
fault("nothing to take up when it arrives", "no step to go on with", "| what changed | WF-01 S2 |", "| what changed | later |")
fault("optional, but it stops the work", "its absence stops the work", "| a runtime | By hand |", "| a runtime | Block the step |")
fault("the way on uses what is missing", "which is what is missing", "A table by hand", "`xnm-far`, shorter")
fault("a circle", "runs workflows itself: a circle", "A table by hand", "Start `xnm-runs`")
fault("a skill provides evidence", "a skill is named as the source", "| design lead |", "| `xnm-near` |")
fault("a step names a capability that it does not use", "uses none of its skills", steps={"WF-01": {"S1": {"xnm-near"}, "S2": {"xnm-far"}}})
fault("a step uses a skill that nobody declared", "WF-01 S3 uses xnm-far, which can be missing", steps={"WF-01": dict(STEPS["WF-01"], S3={"xnm-far"})})
fault("a state is not explained", "lacks: unknown", head=HEAD.replace("| `unknown` | x |\n", ""))
fault("a word that is not in the contract", "'finished' is no word", head=HEAD.replace("| `partial` | x |", "| `finished` | x |"))
fault("the table is gone", "no table with the columns", head=HEAD.replace("Without it", "Instead"))
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
