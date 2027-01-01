#!/usr/bin/env python3
"""Run every check that needs no network, no account and no model, and say in one table what passed and what did not.

    python tools/run_checks.py                 all layers, also after a failure
    python tools/run_checks.py --layer routing one layer (repeat the option for more)
    python tools/run_checks.py --list          the layers and their commands
    python tools/run_checks.py --json <file>   the result for tools/release_ready.py
    python tools/run_checks.py --summary <file>   append the table there; by default the file that GitHub names in GITHUB_STEP_SUMMARY

The job "check" in .github/workflows/check.yml runs exactly this, so a computer and GitHub give the same answer. Checks that only one library of
this family has stand under "checks" in tools/local_checks.json, as [layer, name, script and arguments]; "bench_profiles" there is handed to bench.py.
Results: passed, failed, "partly run" when a check says in its last line that some of its cases were SKIPPED, for example because a program is not
there (nothing failed, and not everything was looked at), and "not applicable" for a check whose script this library does not hold. An installation is no part of this:
tools/install_test.py. No check here asks an assistant anything, so none shows how well the skills work. Exit code 1 when something failed.
"""
import argparse, json, os, pathlib, re, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
PASSED, FAILED, NOT_APPLICABLE, PARTLY = "passed", "failed", "not applicable", "partly run"
CHECKS = [
    ("repository", "Generated sections are up to date", "tools/sync_skills.py --check"),
    ("repository", "Names, files, codes, manifests, links, generated files, script tests", "tools/check_repo.py"),
    ("repository", "Tests of the documentation check", "tools/test_check_docs.py"),
    ("repository", "Numbers of skills and workflows in texts are the real ones", "tools/check_counts.py"),
    ("repository", "Tests of the check of the numbers", "tools/test_check_counts.py"),
    ("repository", "Tests of this script and of the release check", "tools/test_run_checks.py"),
    ("repository", "Copied scripts and formats are the recorded ones", "tools/companion.py --check"),
    ("repository", "Tests of the record of companion libraries", "tools/test_companion.py"),
    ("skills", "Scripts of the skills on prepared files", "evals/scripts/run_script_evals.py"),
    ("workflows", "Contract, steps, results and links of the workflows", "tools/check_workflows.py"),
    ("workflows", "Tests of the workflow check", "tools/test_check_workflows.py"),
    ("workflows", "What is done when something is missing", "tools/check_dependencies.py"),
    ("workflows", "Tests of the check for missing things", "tools/test_check_dependencies.py"),
    ("workflows", "Workflow cases (form only)", "evals/workflows/check_cases.py"),
    ("workflows", "Tests of the check of the cases", "evals/workflows/test_check_cases.py"),
    ("routing", "Routing requests, and stored decisions counted again (no new run)", "evals/ask/check_requests.py"),
    ("routing", "Tests of the check of the requests", "evals/ask/test_check_requests.py"),
    ("routing", "Tests of the routing scorer", "evals/ask/test_score.py"),
    ("routing", "Cases of the cheap pass fit the commands and skills (no model)", "evals/smoke/smoke.py"),
    ("fallback", "Cases with something missing (form only)", "evals/fallback/check_cases.py"),
    ("fallback", "Tests of the check of these cases", "evals/fallback/test_check_cases.py"),
    ("browser", "Cases for work in a browser (form only), and stored evidence", "evals/browser/check_cases.py"),
    ("browser", "Tests of the check of these cases", "evals/browser/test_check_cases.py"),
    ("benchmark", "Tests of the benchmark tool", "evals/bench/test_bench.py"),
    ("benchmark", "Benchmark cases and stored folders are valid", "evals/bench/bench.py {profiles} validate"),
    ("benchmark", "Stored benchmark scores counted again (no new run)", "evals/bench/bench.py {profiles} regrade"),
    ("benchmark", "Known misses are still recorded, and the rules against them still stand", "evals/workflows/check_regressions.py"),
    ("benchmark", "Tests of the check of the known misses", "evals/workflows/test_check_regressions.py"),
    ("packages", "Every package builds twice to the same bytes and is valid", "tools/build_packages.py --check"),
    ("packages", "Tests of the package builder", "tools/test_build_packages.py"),
    ("packages", "Tests of the installation test", "tools/test_install_test.py"),
]


def local(root):
    path = root / "tools" / "local_checks.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def plan(root, layers=()):
    more, seen = local(root), []
    for layer, name, command in CHECKS + [tuple(x) for x in more.get("checks", [])]:
        if not layers or layer in layers:
            profiles = "--profiles " + more["bench_profiles"] if more.get("bench_profiles") else ""
            seen.append((layer, name, command.replace("{profiles}", profiles).split()))
    return sorted(seen, key=lambda x: [c[0] for c in CHECKS].index(x[0]) if x[0] in [c[0] for c in CHECKS] else len(CHECKS))


def run_one(root, command):
    """(result, last line, whole output, seconds)"""
    if not (root / command[0]).exists():
        return NOT_APPLICABLE, "this library holds no %s" % command[0], "", 0.0
    start = time.time()
    r = subprocess.run([sys.executable] + command, cwd=root, capture_output=True, text=True)
    lines = [l for l in (r.stdout + r.stderr).strip().split("\n") if l.strip()] or ["no output"]
    part = re.search(r"\b[1-9]\d* SKIPPED\b", lines[-1])
    return FAILED if r.returncode else PARTLY if part else PASSED, lines[-1][:200], r.stdout + r.stderr, time.time() - start


def about(root):
    """The commit and version that the result holds for. Uncommitted changes are named, because then it holds for no commit."""
    git = lambda *a: subprocess.run(["git", "-C", str(root)] + list(a), capture_output=True, text=True).stdout.strip()
    version = root / "VERSION"
    return {"commit": git("rev-parse", "HEAD"), "changed": bool(git("status", "--porcelain")), "version": version.read_text(encoding="utf-8").strip() if version.exists() else ""}


def report(rows, info):
    count = lambda w: sum(r["result"] == w for r in rows)
    cell = lambda x: str(x).replace("|", "/").replace("\n", " ")
    out = ["### Checks of this library alone: %s" % ("FAILED" if count(FAILED) else "passed"), "",
           "Commit `%s`%s, version %s. %d passed, %d failed, %d only partly run, %d not applicable." % (info["commit"][:12] or "unknown", " with changes that are not committed" if info["changed"] else "",
                                                                                     info["version"] or "unknown", count(PASSED), count(FAILED), count(PARTLY), count(NOT_APPLICABLE)),
           "", "| Layer | Check | Result | Detail |", "| --- | --- | --- | --- |"]
    out += ["| %s | %s | %s | %s |" % (r["layer"], cell(r["name"]), r["result"], cell(r["detail"])) for r in rows]
    out += ["| model | Answers of an assistant with these skills | not executed | No workflow asks a model. Stored results: evals/results |"]
    return "\n".join(out) + "\n"


def main(argv=None, root=ROOT):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--layer", action="append", default=[])
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--json", type=pathlib.Path)
    ap.add_argument("--summary", default=os.environ.get("GITHUB_STEP_SUMMARY"))
    a = ap.parse_args(argv)
    todo = plan(root, a.layer)
    if not todo:
        ap.error("no such layer; there are: %s" % ", ".join(dict.fromkeys(x[0] for x in plan(root))))
    if a.list:
        for layer, name, command in todo:
            print("%-11s %-75s python %s" % (layer, name, " ".join(command)))
        return 0
    rows, info = [], about(root)
    for layer, name, command in todo:
        result, detail, text, seconds = run_one(root, command)
        rows.append({"layer": layer, "name": name, "command": " ".join(command), "result": result, "detail": detail})
        print("%-14s %5.1f s  %-11s %s" % (result.upper(), seconds, layer, name), flush=True)
        if result == PARTLY:
            print("    " + detail, flush=True)
        if result == FAILED:
            wrong = [l for l in text.split("\n") if re.match(r"\s*(FAIL|Traceback|\w*Error)", l)] or text.strip().split("\n")[-15:]
            print("".join("    %s\n" % l[:400] for l in wrong[:40]) + "    again: python %s" % " ".join(command), flush=True)
    text = report(rows, info)
    if a.summary:
        with open(a.summary, "a", encoding="utf-8") as f:
            f.write(text + "\n")
    bad = sum(r["result"] == FAILED for r in rows)
    if a.json:
        a.json.write_text(json.dumps(dict(info, kind="checks", complete=not a.layer, result=FAILED if bad else PASSED, rows=rows), indent=1) + "\n", encoding="utf-8")
    some = sum(r["result"] == PARTLY for r in rows)
    print("%d checks: %s. No model was asked." % (len(rows), "%d FAILURES" % bad if bad else "ALL PASSED" if not some else "NO FAILURE, %d ONLY PARTLY RUN" % some))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
