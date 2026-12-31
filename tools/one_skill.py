#!/usr/bin/env python3
"""One plugin as one skill: for the Gemini app and for assistants that take a single skill, or only a set of text files.

    python tools/one_skill.py            report what the package of each plugin holds; tools/build_packages.py writes it as <plugin>-gemini.zip

The entry skill (`entry` in tools/local_checks.json) becomes the SKILL.md at the root. Every other skill is a text file beside it, `skills/<name>.md`, with
its references inside. While there is room, the largest are taken apart, so that less has to be read at once: `skills/<name>/main.md` and the references by name.
The rules of the Gemini app, read on 31 December 2026: SKILL.md in the main folder, at most 100 files, 100 MB, text formats, no script that needs
the network (https://support.google.com/gemini/answer/18977944, https://support.google.com/gemini/answer/17094296).

`one_skill` in tools/local_checks.json: `leave_out` {skill: what it needs that is not there}, `join` {file: [skills]} for small skills that share a file."""
import importlib.util, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_universal", ROOT / "tools" / "build_universal.py")
universal = importlib.util.module_from_spec(spec)
spec.loader.exec_module(universal)
MAX_FILES, MAX_BYTES, SPLIT_OVER = 100, 100 * 1024 * 1024, 60000
SCRIPTS = {".py", ".csv", ".pyc", ".js"}

HEAD = """## Read this first: how this package is laid out
This is a whole library as one skill. The text below names other skills, such as `%(example)s`. Each is a file here:

- `skills/<name>.md` holds a skill with its references further down in the same file. Larger ones are a folder: `skills/<name>/main.md`, and the references under the names the text uses.
- "Load a skill" means: open its file, follow it, and open a reference when the text asks for it. Never work from the name alone. If a file cannot be opened, say so.
- The references of this entry skill are in `%(entry)s`.
%(joined)s- All these files count as installed: %(names)s.
%(left)s- Scripts and test data are mostly left out. Where a step asks for a script that is not here, do the step by hand if that is sound, and otherwise report it as not checked. Never say that a script ran when it did not.
- A tool that is not connected here (Figma, a browser, the user's disk): say what cannot be done and offer what can, for example work from screenshots or a file the user attaches.
- When this assistant cannot make a file or a page, give the result in the reply in the same order.
"""


def settings():
    path = ROOT / "tools" / "local_checks.json"
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    return data.get("entry"), data.get("one_skill", {}).get("leave_out", {}), data.get("one_skill", {}).get("join", {})


def clean(text):
    return text.split("\n---\n\n© 2026")[0].strip()


def parts(skill):
    """(name, description, body, {reference: text}) of a skill folder; scripts, test data and binary files are not taken."""
    name, desc, body = universal.front((skill / "SKILL.md").read_text(encoding="utf-8"))
    refs = {}
    for p in sorted(skill.rglob("*")):
        rel = p.relative_to(skill).as_posix()
        if p.is_file() and p.name != "SKILL.md" and "__pycache__" not in p.parts and p.suffix not in SCRIPTS | universal.BINARY and not rel.startswith("agents/"):
            text = p.read_text(encoding="utf-8-sig")
            refs[rel] = clean(text) if p.suffix == ".md" else "```%s\n%s\n```" % (p.suffix[1:], text.rstrip())
    return name, desc, clean(body), refs


def flat(name, desc, body, refs):
    out = ["# Skill: %s" % name, "", "> %s" % desc, "", body] if body else ["# References of %s" % name]
    for rel, text in refs.items():
        out += ["", "---", "", "## File: `%s` of `%s`" % (rel, name), "", text]
    return "\n".join(out)


def package(plugin):
    """{path: bytes} of the package, or {} when the plugin has no entry skill."""
    entry, left, join = settings()
    if not (plugin / "skills" / str(entry) / "SKILL.md").exists():
        return {}
    skills = {p.name: parts(p) for p in sorted((plugin / "skills").iterdir()) if (p / "SKILL.md").exists() and p.name not in left}
    name, desc, body, refs = skills[entry]
    skills[entry] = (name, desc, "", refs)
    shared = {s for group in join.values() for s in group}
    files = {"skills/%s.md" % f: "\n\n---\n\n".join(flat(*skills[s]) for s in group if s in skills) for f, group in join.items()}
    files.update({"skills/%s.md" % s: flat(*skills[s]) for s in skills if s not in shared})
    room = MAX_FILES - 2 - len(files)                                              # SKILL.md and LICENSE
    for path in sorted(files, key=lambda f: (-len(files[f].encode("utf-8")), f)):
        s = path[7:-3]
        if s not in skills or len(files[path].encode("utf-8")) <= SPLIT_OVER or not skills[s][3]:
            continue
        n, d, b, r = skills[s]
        extra = len(r) + bool(b) - 1
        if extra <= room:
            room -= extra
            del files[path]
            if b:
                files["skills/%s/main.md" % s] = flat(n, d, b, {})
            files.update({"skills/%s/%s%s" % (s, rel, "" if rel.endswith(".md") else ".md"): text for rel, text in r.items()})
    head = HEAD % {
        "example": next(s for s in skills if s != entry), "entry": "skills/%s.md" % entry if "skills/%s.md" % entry in files else "skills/%s/" % entry,
        "joined": "".join("- In `skills/%s.md` stand together: %s.\n" % (f, ", ".join("`%s`" % s for s in g)) for f, g in join.items()),
        "names": ", ".join("`%s`" % s for s in skills if s != entry),
        "left": "".join("- Not in this package: %s. When the way leads there, say what is missing and give the nearest result you can.\n"
                        % ", ".join("`%s` (needs %s)" % x for x in left.items()) for _ in [0] if left)}
    title, _, rest = body.partition("\n")
    files["SKILL.md"] = '---\nname: %s\ndescription: "%s"\n---\n\n%s\n\n%s%s' % (name, desc, title, head, "\n" + rest.lstrip("\n"))
    out = {p: (t.rstrip() + "\n\n---\n\n%s\n" % universal.CREDIT).encode("utf-8") for p, t in files.items()}
    out["LICENSE.txt"] = (plugin / "LICENSE").read_bytes()
    return out


def check(files, plugin):
    """Problems of the files of a finished package."""
    entry, left, join = settings()
    out, text = [], files.get("SKILL.md", b"").decode("utf-8")
    fm = re.match(r'---\nname: ([a-z0-9-]{1,64})\ndescription: "(.{1,1024})"\n---\n', text)
    if not fm or fm.group(1) != entry:
        out.append("SKILL.md must stand in the main folder, with the name of the entry skill and a description of 1 to 1024 characters")
    if len(files) > MAX_FILES or sum(map(len, files.values())) > MAX_BYTES:
        out.append("%d files; the Gemini app takes at most %d and 100 MB. Join small skills, see one_skill in tools/local_checks.json" % (len(files), MAX_FILES))
    out += ["%s: neither .md nor .txt" % n for n in files if not n.endswith((".md", ".txt"))]
    real = {p.parent.name for p in (plugin / "skills").glob("*/SKILL.md")}
    out += ["one_skill in tools/local_checks.json names %s, which does not exist" % s for s in sorted((set(left) | {s for g in join.values() for s in g}) - real)]
    want = package(plugin)
    out += ["%s differs from the source, is missing or is too many" % n for n in sorted(set(want) | set(files)) if want.get(n) != files.get(n)]
    return out


def main():
    bad = 0
    for plugin in universal.plugin_dirs():
        files = package(plugin)
        problems = check(files, plugin) if files else []
        bad += len(problems)
        for p in problems:
            print("FAIL %s: %s" % (plugin.name, p))
        big = sorted(((len(v), n) for n, v in files.items()), reverse=True)[:5]
        print("%s: %d files, %d KB; largest: %s" % (plugin.name, len(files), sum(map(len, files.values())) // 1024, ", ".join("%s %d KB" % (n, b // 1024) for b, n in big)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
