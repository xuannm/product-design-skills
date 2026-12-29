#!/usr/bin/env python3
"""Tests of tools/companion.py with small libraries made by hand: one companion, two companions, and each planted fault is found."""
import json, pathlib, shutil, subprocess, sys, tempfile

TOOLS, bad, done = pathlib.Path(__file__).resolve().parent, 0, 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[-500:])


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def library(root, name, plugin, skills, command=""):
    put(root / ".claude-plugin" / "marketplace.json", json.dumps({"name": name, "plugins": [{"name": plugin, "source": "./plugins/process/" + plugin}]}))
    put(root / "plugins" / "process" / plugin / "plugin.json", "{}")
    for s in skills:
        put(root / "plugins" / "process" / plugin / "skills" / s / "SKILL.md", '---\nname: %s\ndescription: "x"\n---\n' % s)
    if command:
        put(root / "plugins" / "process" / plugin / "commands" / (command + ".md"), "x")
    return root


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp).resolve()
    here = library(tmp / "here", "here-skills", "xnm-here", ["xnm-one"])
    for f in ("companion.py", "check_workflows.py"):
        put(here / "tools" / f, (TOOLS / f).read_text(encoding="utf-8"))
    put(here / "docs" / "x", "")
    a, b = library(tmp / "a", "a-skills", "xnm-a", ["xnm-two"], "xnm-do"), library(tmp / "b", "b-skills", "xnm-b", ["xnm-three"])
    put(b / "contracts" / "request.schema.json", "{}")
    copy = here / "plugins/process/xnm-here/skills/xnm-one/references/contracts/request.schema.json"
    put(copy, "{}")

    def run(*args):
        r = subprocess.run([sys.executable, "-B", str(here / "tools" / "companion.py")] + [str(x) for x in args], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr
    code, out = run(a, b)
    record = json.loads((here / "docs" / "companion.json").read_text(encoding="utf-8")) if code == 0 else {}
    case("two companions become one record, each skill with its plugin and library", code == 0 and {n: (s["plugin"], s["library"]) for n, s in record["skills"].items()} ==
         {"xnm-two": ("xnm-a", "a-skills"), "xnm-three": ("xnm-b", "b-skills")}, out)
    case("the first library gives its name, both are listed", record.get("marketplace") == "a-skills" and [x["marketplace"] for x in record["libraries"]] == ["a-skills", "b-skills"])
    case("both, unchanged, agree with the record", run("--check", a, b)[0] == 0, run("--check", a, b))
    code, out = run("--check", a)
    case("a library that was not given is named as not read", code == 0 and "NOT READ b-skills" in out, out)
    code, out = run(a)
    case("writing the record without a recorded library is refused", code != 0 and "would lose b-skills" in out, out)
    case("without a checkout the copies are compared with the record", run("--check")[0] == 0, run("--check"))
    copy.write_text('{"changed": 1}', encoding="utf-8")
    code, out = run("--check")
    case("a changed copy of a format is found without a checkout", code == 1 and "request.schema.json is not the format" in out, out)
    copy.write_text("{}", encoding="utf-8")
    put(b / "contracts" / "request.schema.json", '{"new": 1}')
    code, out = run("--check", a, b)
    case("a format that changed there is found, in the record and in the copy", code == 1 and "in 'contracts'" in out and "is not the format" in out, out)
    put(b / "contracts" / "request.schema.json", "{}")
    put(b / "plugins/process/xnm-b/skills/xnm-four/SKILL.md", "---\nname: xnm-four\n---\n")
    code, out = run("--check", a, b)
    case("a new skill there makes the record out of date", code == 1 and "in 'skills' for b-skills" in out, out)
    shutil.rmtree(b / "plugins/process/xnm-b/skills/xnm-four")
    put(b / "plugins/process/xnm-b/skills/xnm-two/SKILL.md", "---\nname: xnm-two\n---\n")
    code, out = run("--check", a, b)
    case("one name in two companions is found", code == 1 and "skill xnm-two exists in two" in out, out)
    shutil.rmtree(b / "plugins/process/xnm-b/skills/xnm-two")
    put(b / "plugins/process/xnm-b/skills/xnm-three/SKILL.md", "---\nname: xnm-three\n---\nUse `xnm-one`.\n")
    code, out = run(a, b)
    case("a companion that names a skill of this library is shown", code == 0 and "WARNING b-skills" in out and "xnm-one" in out, out)
    put(b / "plugins/process/xnm-b/skills/xnm-three/SKILL.md", "---\nname: xnm-three\n---\nThe pack file `xnm-one.md`.\n")
    case("the name of a file is no such mention", "WARNING" not in run(a, b)[1], run(a, b))
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
