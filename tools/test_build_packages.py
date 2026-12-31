#!/usr/bin/env python3
"""Tests of tools/build_packages.py with planted faults: every fault must be reported, and a sound package must pass.
Run: python tools/test_build_packages.py"""
import copy, importlib.util, json, pathlib, sys, tempfile, zipfile, io

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("build_packages", HERE / "build_packages.py")
bp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bp)
PLUGIN = bp.plugin_dirs()[0]
SKILL = sorted(k for k in bp.skill_files(PLUGIN) if k.endswith("/SKILL.md"))[0]
results = []


def case(name, ok):
    results.append(ok)
    print("%s  %s" % ("PASS" if ok else "FAIL", name))


def reported(files, platform, words):
    return any(words in p for p in bp.check_archive(bp.archive(files), PLUGIN, platform)[0])


def manifest_case(name, change, words):
    """Run check_manifests on changed copies of the two source manifests."""
    real = bp.load
    data = {"plugin.json": real(PLUGIN / "plugin.json"), "claude": real(PLUGIN / ".claude-plugin" / "plugin.json")}
    data = copy.deepcopy(data)
    change(data["plugin.json"], data["plugin.json"]["extensions"]["com.openai"]["interface"])
    bp.load = lambda path: data["claude"] if path.parent.name == ".claude-plugin" else data["plugin.json"]
    try:
        case(name, any(words in p for p in bp.check_manifests(PLUGIN)))
    finally:
        bp.load = real


for platform in bp.PLATFORMS:
    good = bp.package(PLUGIN, platform)
    case(platform + ": a sound package passes", not bp.check_archive(bp.archive(good), PLUGIN, platform)[0])
    case(platform + ": two builds give the same bytes", bp.archive(good) == bp.archive(bp.package(PLUGIN, platform)))
    own = {"claude": ".claude-plugin/plugin.json", "chatgpt": "plugin.json"}[platform]
    other = {"claude": "plugin.json", "chatgpt": ".claude-plugin/plugin.json"}[platform]
    case(platform + ": missing manifest", reported({k: v for k, v in good.items() if k != own}, platform, "exactly one manifest"))
    case(platform + ": second manifest", reported({**good, other: good[own]}, platform, "exactly one manifest"))
    case(platform + ": missing skill", reported({k: v for k, v in good.items() if k != SKILL}, platform, "missing"))
    case(platform + ": changed skill text", reported({**good, SKILL: good[SKILL] + b"x"}, platform, "differs from the source"))
    case(platform + ": skill that is not in the source", reported({**good, "skills/xnm-new/SKILL.md": good[SKILL]}, platform, "differs from the source"))
    case(platform + ": path that leaves the package", reported({**good, "../x.md": b""}, platform, "unsafe path"))
    case(platform + ": picture of the README is packed", not (PLUGIN / "assets").is_dir() or any(n.startswith("assets/") for n in good))
    case(platform + ": link to a file that is not packed", reported({**good, "README.md": b"[a](docs/none.md)"}, platform, "not in the archive"))
    case(platform + ": licence left out", reported({k: v for k, v in good.items() if k != "LICENSE"}, platform, "LICENSE missing"))
    case(platform + ": development file in the package", reported({**good, "evals/notes.txt": b""}, platform, "development or credential file"))
    case(platform + ": credential file in the package", reported({**good, "skills/x/.env.local": b""}, platform, "development or credential file"))
    token = b"gh" + b"p_" + b"A1b2" * 9                        # made up; written in parts so that no scanner takes it for a real one
    case(platform + ": credential in a file, named without being shown", reported({**good, "README.md": b"x " + token}, platform, "looks like a credential")
         and not reported({**good, "README.md": b"x " + token}, platform, token.decode()))
    buf = io.BytesIO(bp.archive(good))
    with zipfile.ZipFile(buf, "a") as z:
        link = zipfile.ZipInfo("notes")
        link.create_system, link.external_attr = 3, 0o120777 << 16
        z.writestr(link, "/etc/hosts")
    case(platform + ": symbolic link", any("symbolic link" in x for x in bp.check_archive(buf.getvalue(), PLUGIN, platform)[0]))
one = bp.package(PLUGIN, bp.ONE)
case("gemini: a sound package passes", not bp.check_archive(bp.archive(one), PLUGIN, bp.ONE)[0])
case("gemini: two builds give the same bytes", bp.archive(one) == bp.archive(bp.package(PLUGIN, bp.ONE)))
TEXT = "\n".join(v.decode("utf-8") for v in one.values())
LEFT = bp.one_skill.settings()[1]
NAMES = {p.parent.name for p in (PLUGIN / "skills").glob("*/SKILL.md")} - set(LEFT) - {bp.one_skill.settings()[0]}
case("gemini: every skill that is not left out is in it, once", all(TEXT.count("# Skill: %s\n" % s) == 1 for s in NAMES))
case("gemini: what is left out is named with its reason", all("`%s` (needs %s)" % x in one["SKILL.md"].decode("utf-8") for x in LEFT.items()))
case("gemini: SKILL.md not in the main folder", reported({("x/" + k): v for k, v in one.items()}, bp.ONE, "main folder"))
case("gemini: a skill missing", reported({k: v for k, v in one.items() if k != sorted(one)[-1]}, bp.ONE, "missing"))
case("gemini: too many files", reported({**one, **{"x%d.md" % i: b"" for i in range(101)}}, bp.ONE, "at most 100"))
case("gemini: a format the app may refuse", reported({**one, "a.zip": b""}, bp.ONE, "neither .md nor .txt"))
HEAD = b"---\nname: a\ndescription: \"b\"\nuser-invocable: false\n---\n"
BODY = b"\n```\n---\nuser-invocable: false\n---\n```\n"
case("chatgpt: the field that hides a skill in Claude Code is taken from the head only",
     bp.HIDDEN.sub(rb"\1", HEAD + BODY) == b"---\nname: a\ndescription: \"b\"\n---\n" + BODY and bp.HIDDEN.sub(rb"\1", HEAD.replace(b"user-invocable: false\n", b"") + BODY).endswith(BODY))
case("chatgpt: no skill in the package carries that field", not any(bp.HIDDEN.search(v) for k, v in bp.package(PLUGIN, "chatgpt").items() if k.endswith("/SKILL.md")))
manifest_case("manifest: unknown field", lambda m, ui: m.update(skills="./skills/"), "not in Agent Plugins")
manifest_case("manifest: wrong schema", lambda m, ui: m.update({"$schema": "x"}), "$schema")
manifest_case("manifest: version is not semantic", lambda m, ui: m.update(version="1"), "semantic version")
manifest_case("manifest: the two manifests disagree", lambda m, ui: m.update(license="MIT"), "disagree on 'license'")
manifest_case("manifest: description too long for the upload to Claude", lambda m, ui: m.update(description="x" * 501), "over 500 characters")
manifest_case("manifest: web address in the description", lambda m, ui: m.update(description="See https://example.com"), "web address")
manifest_case("manifest: short description too long", lambda m, ui: ui.update(shortDescription="x" * 31), "limit 30")
manifest_case("manifest: developer name missing", lambda m, ui: ui.pop("developerName"), "developerName missing")
manifest_case("manifest: field that OpenAI does not document", lambda m, ui: ui.update(tagline="x"), "not a documented field")
manifest_case("manifest: brand colour without contrast", lambda m, ui: ui.update(brandColor="#FFFFFF"), "contrast")
manifest_case("manifest: too many starter prompts", lambda m, ui: ui.update(defaultPrompt=["a"] * 4), "at most 3 prompts")
def dist_case(name, change, words, commit="c1"):
    """Finished archives on disk, with one fault planted after they were built."""
    with tempfile.TemporaryDirectory() as tmp:
        folder = pathlib.Path(tmp)
        for n, data in ARCHIVES.items():
            (folder / n).write_bytes(data)
        (folder / "SHA256SUMS").write_text("".join("%s  %s\n" % (r["sha256"], r["file"]) for r in ROWS), encoding="utf-8")
        (folder / "report.json").write_text(json.dumps({"commit": "c1", "packages": ROWS}), encoding="utf-8")
        change(folder)
        found = bp.verify(folder, commit)[0]
        case(name, any(words in p for p in found) if words else not found)


_, ARCHIVES, ROWS = bp.run()
FIRST = sorted(ARCHIVES)[0]
dist_case("dist: sound archives pass", lambda d: None, "")
dist_case("dist: archives of another commit", lambda d: None, "built from commit c1", commit="c2")
dist_case("dist: an archive changed after the build", lambda d: (d / FIRST).write_bytes(ARCHIVES[FIRST] + b"x"), "not the recorded one")
dist_case("dist: an archive is missing", lambda d: (d / FIRST).unlink(), "is missing")
dist_case("dist: an archive too many", lambda d: (d / "extra-claude.zip").write_bytes(b""), "belongs to no plugin")
dist_case("dist: no report", lambda d: (d / "report.json").unlink(), "no report.json")
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
