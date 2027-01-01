#!/usr/bin/env python3
"""Set the version of the library.  Run: python tools/set_version.py 1.0.2 "What changed, in one sentence."

Three numbers, X.Y.Z:  Z for corrections and changed text;  Y for new skills, commands or plugins, and when one is
renamed or removed and CHANGELOG.md says what to use instead;  X when something goes without a replacement, or files of users can no longer be read.
It writes VERSION, the version in both manifests of every plugin (for Claude and for ChatGPT) and a dated entry in CHANGELOG.md. Claude Code
gives installed users a new copy only when this number changes, so bring it to main together with a release and never without one.
Release vX.Y.Z is published from main by .github/workflows/packages.yml; how it is started stands in docs/ci.md.
"""
import datetime, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) != 3 or not re.fullmatch(r"\d+\.\d+\.\d+", sys.argv[1]):
        sys.exit(__doc__)
    new, note = sys.argv[1], sys.argv[2].strip()
    current = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if tuple(map(int, new.split("."))) <= tuple(map(int, current.split("."))):
        sys.exit("The version is %s; the new one must be higher." % current)
    (ROOT / "VERSION").write_text(new + "\n", encoding="utf-8")
    for f in sorted(ROOT.glob("plugins/*/*/plugin.json")) + sorted(ROOT.glob("plugins/*/*/.claude-plugin/plugin.json")) + sorted(ROOT.glob("sources/*/src/plugin.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        d["version"] = new
        f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    log = ROOT / "CHANGELOG.md"
    head, sep, rest = log.read_text(encoding="utf-8").partition("\n## ")
    log.write_text("%s\n## %s (%s)\n\n%s\n%s%s" % (head, new, datetime.date.today().isoformat(), note, sep, rest), encoding="utf-8")
    print("Version %s. Check CHANGELOG.md, then run tools/check_repo.py." % new)


if __name__ == "__main__":
    main()
