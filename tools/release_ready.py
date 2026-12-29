#!/usr/bin/env python3
"""Say whether one commit may be released, from evidence made for that commit and for no other.

    python tools/release_ready.py --evidence <folder> --dist <folder> [--summary <file>]

The folder of evidence holds the JSON files of tools/run_checks.py, tools/install_test.py and, if there was one, of the check of both libraries.
Needed for a release of this library: all checks passed, the installation passed, and the finished archives are valid and come from this commit.
Evidence of another commit counts as missing. So does evidence of a part of the checks, or of files that were not committed.

The check of both libraries is reported and does not hold up a release of one: each library works alone. It reads "verified" only when this very
pair of commits was tested. An older result for another pair is never used, because either library may have changed since.
Exit code 0: this library may be released. 1: something needed failed or is missing. Nothing is published, tagged or changed here.
"""
import argparse, importlib.util, json, os, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PASSED, FAILED, MISSING = "passed", "failed", "missing"


def read_evidence(folder, commit):
    """{kind: (result, detail, data)} of the files that belong to the commit."""
    out = {}
    for f in sorted(pathlib.Path(folder).rglob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if not isinstance(d, dict) or d.get("kind") not in ("checks", "install", "together"):
            continue
        kind = d["kind"]
        if d.get("commit") != commit:
            found = (MISSING, "the result is of commit %s" % str(d.get("commit"))[:12], None)
        elif d.get("changed"):
            found = (MISSING, "the result is of files that were not committed", None)
        elif kind == "checks" and not d.get("complete"):
            found = (MISSING, "only a part of the checks was run", None)
        else:
            found = (d.get("result", MISSING), "", d)
        if kind not in out or out[kind][2] is None or found[0] == FAILED:
            out[kind] = found
    return out


def together(entry):
    """(word, detail) for the pair. Anything but a pass of this very pair is not verified."""
    if entry is None:
        return "not verified", "no check of both libraries ran for this commit"
    result, detail, data = entry
    if data is None or not data.get("companion_commit"):
        return "not verified", detail or (data or {}).get("reason") or "the other library was not read"
    pair = "with version %s, commit %s" % (data.get("companion_version") or "unknown", data["companion_commit"][:12])
    return {"passed": "verified", "failed": "FAILED"}.get(result, "not verified"), pair


def judge(evidence, archives):
    """(ready, rows). archives: (problems, report) of build_packages.verify."""
    rows = []
    for kind, name in (("checks", "Checks of this library"), ("install", "Installation with the command-line tools")):
        result, detail, _ = evidence.get(kind, (MISSING, "no result for this commit", None))
        rows.append((name, result, detail, True))
    problems, report = archives
    rows.append(("Finished archives, read back from disk", FAILED if problems else PASSED, "; ".join(problems[:3]) or "%d archives" % len(report.get("packages", [])), True))
    ready = all(r[1] == PASSED for r in rows)
    rows.append(("Both libraries together", *together(evidence.get("together")), False))
    return ready, rows


def summary(ready, rows, commit, version):
    out = ["### Release of version %s: %s" % (version or "unknown", "ready" if ready else "NOT READY"), "", "Commit `%s`." % commit, "",
           "| Question | Result | Detail | Needed |", "| --- | --- | --- | --- |"]
    out += ["| %s | %s | %s | %s |" % (n, r, str(d).replace("|", "/"), "yes" if need else "no, reported only") for n, r, d, need in rows]
    out += ["", "Not covered: answers of an assistant with these skills, uploads through a web page, and the rules of a workspace."]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--evidence", required=True)
    ap.add_argument("--dist", required=True)
    ap.add_argument("--summary", default=os.environ.get("GITHUB_STEP_SUMMARY"))
    a = ap.parse_args(argv)
    spec = importlib.util.spec_from_file_location("build_packages", ROOT / "tools" / "build_packages.py")
    packages = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(packages)
    commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip() if (ROOT / "VERSION").exists() else ""
    ready, rows = judge(read_evidence(a.evidence, commit), packages.verify(a.dist, commit))
    text = summary(ready, rows, commit, version)
    print(text)
    if a.summary:
        with open(a.summary, "a", encoding="utf-8") as f:
            f.write(text + "\n")
    return 0 if ready else 1


if __name__ == "__main__":
    sys.exit(main())
