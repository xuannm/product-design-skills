#!/usr/bin/env python3
"""Install the plugins for real, with the two command-line tools, in throw-away profiles.

    python tools/install_test.py [--also <checkout of another library>] [--scenarios] [--json <file>]

Needs `claude` (npm @anthropic-ai/claude-code) and `codex` (npm @openai/codex) on the PATH; a tool that is missing is reported and fails the test.
No account or key is needed, and the user's own settings are not touched.

For each tool, in two rounds:
- marketplace: this repository is added as a marketplace, as a user would add it from GitHub, and every plugin is installed
- packages: the archives of tools/build_packages.py are unpacked, listed in a temporary marketplace and installed
With --also, the plugins of the other library are installed beside them in the same profile, to find clashes of names.
With --scenarios there are more rounds, each in a profile of its own: a part of the library (with --also: this library and the plugins of the other
one under "companion_part" in tools/local_checks.json), the same plugins installed twice, an upgrade from the latest release tag in this
checkout, and with --also both libraries in the other order. Without a release tag the upgrade is reported as SKIP, not as PASS.
Then the tool itself is asked which skills it sees, and the answer has to be exactly the skill folders: none missing, none too many.

It does NOT test: claude.ai, Claude Desktop or ChatGPT on the web, uploads through their pages, workspace policies, or how well a skill works.
"""
import importlib.util, io, json, os, pathlib, re, shutil, subprocess, sys, tempfile, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_packages", ROOT / "tools" / "build_packages.py")
packages = importlib.util.module_from_spec(spec)
spec.loader.exec_module(packages)
failures, done = [], []


def call(args, env):
    r = subprocess.run(args, capture_output=True, text=True, env=dict(os.environ, **env), cwd=tempfile.gettempdir(), timeout=300)
    if r.returncode:
        failures.append("%s: %s" % (" ".join(args[:5]), (r.stderr or r.stdout).strip()[-300:]))
    return r.stdout


def expected(root):
    """{plugin: set of skill names} of a library checkout."""
    return {p.parent.name: {s.parent.name for s in (p.parent / "skills").glob("*/SKILL.md")} for p in root.glob("plugins/*/*/plugin.json")}


def commands(root):
    return {p.stem for p in root.glob("plugins/*/*/commands/*.md")}


def latest_release(root, git=None):
    """The highest tag vX.Y.Z that this checkout knows and that is not the present commit, or an empty string."""
    git = git or (lambda *a: subprocess.run(["git", "-C", str(root)] + list(a), capture_output=True, text=True).stdout)
    here = set(git("tag", "--points-at", "HEAD").split())
    tags = [t for t in git("tag", "--list", "v*").split() if re.fullmatch(r"v\d+\.\d+\.\d+", t) and t not in here]
    return max(tags, key=lambda t: tuple(map(int, t[1:].split("."))), default="")


def write_tree(root, folder, ref=""):
    """Put a library into the folder: the files of a tag, or the present ones."""
    for old in folder.glob("*") if folder.exists() else ():
        shutil.rmtree(old) if old.is_dir() else old.unlink()
    if ref:
        folder.mkdir(parents=True, exist_ok=True)
        data = subprocess.run(["git", "-C", str(root), "archive", "--format=zip", ref], capture_output=True, check=True).stdout
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            z.extractall(folder)
    else:
        shutil.copytree(root, folder, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".git", "dist", "__pycache__"))


def judge(want, seen, more=()):
    """[(plugin, missing, too many)] for {plugin: skills}. `more`: names a tool may list beside the skills, such as commands."""
    out = [(n, sorted(want[n] - seen.get(n, set())), sorted(seen.get(n, set()) - want[n] - set(more))) for n in sorted(want)]
    out += [(n, [], sorted(seen[n])) for n in sorted(set(seen) - set(want)) if seen[n]]
    return [x for x in out if x[1] or x[2]]


def market_name(root):
    return json.loads((root / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["name"]


def unpacked(tmp, platform):
    """A temporary marketplace made of the unpacked archives of one platform."""
    root, entries = tmp / ("packages-" + platform), []
    for plugin in packages.plugin_dirs():
        data = packages.archive(packages.package(plugin, platform))
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            z.extractall(root / "plugins" / plugin.name)
        source = "./plugins/" + plugin.name
        entries.append({"name": plugin.name, "source": source} if platform == "claude" else
                       {"name": plugin.name, "source": {"source": "local", "path": source}, "category": "Productivity",
                        "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}})
    folder = root / (".claude-plugin" if platform == "claude" else ".agents/plugins")
    folder.mkdir(parents=True)
    (folder / "marketplace.json").write_text(json.dumps({"name": "packages", "owner": {"name": "test"}, "plugins": entries}), encoding="utf-8")
    return root, "packages"


def codex_skills(env):
    """Ask Codex itself (app-server, skills/list) which plugin skills it sees: {plugin: set of names}."""
    p = subprocess.Popen(["codex", "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, env=dict(os.environ, **env))

    def send(message):
        p.stdin.write(json.dumps(message) + "\n")
        p.stdin.flush()

    def answer(n):
        for line in p.stdout:
            d = json.loads(line)
            if d.get("id") == n:
                return d.get("result") or {}
        return {}
    send({"id": 1, "method": "initialize", "params": {"clientInfo": {"name": "install-test", "version": "1"}}})
    answer(1)
    send({"method": "initialized"})
    send({"id": 2, "method": "skills/list", "params": {"cwds": [tempfile.gettempdir()], "forceReload": True}})
    seen = {}
    for block in answer(2).get("data", []):
        for e in block["errors"]:
            failures.append("codex: %s" % e)
        for s in block["skills"]:
            if s.get("pluginId"):
                plugin, _, name = s["name"].partition(":")
                seen.setdefault(plugin, set()).add(name)
    p.kill()
    return seen


def claude_skills(names, market, env):
    seen = {}
    for plugin in names:
        text = call(["claude", "plugin", "details", "%s@%s" % (plugin, market)], env)
        m = re.search(r"Skills \(\d+\)\s+(.*)", text)
        seen[plugin] = {s.strip() for s in m.group(1).split(",")} if m else set()
    return seen


def round_(tool, title, sources, tmp, more=(), twice=False, before=None):
    """sources: [(folder, marketplace, {plugin: skills})]. before(): puts the new files in place after a first installation, for the upgrade."""
    profile = pathlib.Path(tempfile.mkdtemp(dir=tmp))
    env = {"CODEX_HOME": str(profile)} if tool == "codex" else {"CLAUDE_CONFIG_DIR": str(profile)}
    gone = []
    want, seen, faults, add = {}, {}, len(failures), "add" if tool == "codex" else "install"
    for root, market, plugins in sources:
        call([tool, "plugin", "marketplace", "add", str(root)], env)
        first = expected(root) if before else plugins              # an older release may hold fewer plugins
        for name in sorted(first):
            call([tool, "plugin", add, "%s@%s" % (name, market)], env)
        if before:
            before()
            if tool == "claude":
                call([tool, "plugin", "marketplace", "update", market], env)
        gone = sorted(set(first) - set(plugins)) if before else []        # plugins of the older release that became part of another one
        for name in gone if tool == "codex" else ():                      # Claude Code follows "renames" in the marketplace file; here people do it
            call([tool, "plugin", "remove", "%s@%s" % (name, market)], env)
        for name in sorted(plugins) if twice or before else ():
            call([tool, "plugin", "update" if tool == "claude" and before and name in first else add, "%s@%s" % (name, market)], env)
        want.update(plugins)
    if tool == "codex":
        seen = codex_skills(env)
    else:
        for root, market, plugins in sources:
            seen.update(claude_skills(plugins, market, env))
        if gone:
            text = call(["claude", "plugin", "list"], env)
            failures.extend("claude, %s: %s is still there" % (title, n) for n in gone if "%s@" % n in text)
    for name, missing, extra in judge(want, seen, more):
        failures.extend(["%s, %s: %s does not see %s" % (tool, title, name, missing)] if missing else [])
        failures.extend(["%s, %s: %s shows %s, which the library does not hold" % (tool, title, name, extra)] if extra else [])
    total = sum(len(want[n] & seen.get(n, set())) for n in want)
    done.append({"tool": tool, "round": title, "result": "passed" if len(failures) == faults else "failed", "plugins": len(want), "skills": total})
    print("%s  %s, %s: %d plugins installed, %d of %d skills found" % ("PASS" if len(failures) == faults else "FAIL", tool, title,
          len(want), total, sum(map(len, want.values()))))


def scenarios(tool, mine, also, tmp, more):
    """Rounds beyond a plain installation."""
    here = (ROOT, market_name(ROOT), mine)
    if also:
        path = ROOT / "tools" / "local_checks.json"
        part = json.loads(path.read_text(encoding="utf-8")).get("companion_part", []) if path.exists() else []
        other = {n: s for n, s in also[0][2].items() if n in part}
        if other:
            round_(tool, "with a part of the other library (%s)" % ", ".join(sorted(other)), [here, (also[0][0], also[0][1], other)], tmp, more)
        round_(tool, "both libraries, other order", also + [here], tmp, more)
        return
    if len(mine) > 1:
        one = sorted(mine, key=lambda n: (n != "xnm-strategy", n))[0]
        round_(tool, "a part of the library (%s)" % one, [(ROOT, here[1], {one: mine[one]})], tmp, more)
    round_(tool, "installed twice", [here], tmp, more, twice=True)
    tag = latest_release(ROOT)
    if not tag:
        print("SKIP  %s, upgrade: this checkout holds no earlier release tag" % tool)
        done.append({"tool": tool, "round": "upgrade", "result": "skipped", "reason": "no earlier release tag in this checkout"})
        return
    folder = tmp / ("upgrade-" + tool)
    write_tree(ROOT, folder, tag)
    round_(tool, "upgrade from %s" % tag, [(folder, here[1], mine)], tmp, more, before=lambda: write_tree(ROOT, folder))


def main():
    other = pathlib.Path(sys.argv[sys.argv.index("--also") + 1]).resolve() if "--also" in sys.argv else None
    mine = expected(ROOT)
    also = [(other, market_name(other), expected(other))] if other else []
    more = commands(ROOT) | (commands(other) if other else set())
    if also:
        a = {s for v in mine.values() for s in v}
        b = {s for v in also[0][2].values() for s in v}
        for clash in sorted((a & b) | (set(mine) & set(also[0][2])) | ({market_name(ROOT)} & {also[0][1]})):
            failures.append("%s exists in both libraries" % clash)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        for tool, platform in (("claude", "claude"), ("codex", "chatgpt")):
            if not shutil.which(tool):
                failures.append("%s is not installed; nothing was tested with it" % tool)
                continue
            print("      " + call([tool, "--version"], {}).strip())
            round_(tool, "this repository as marketplace", [(ROOT, market_name(ROOT), mine)], tmp, more)
            root, market = unpacked(tmp, platform)
            round_(tool, "%s packages" % platform, [(root, market, mine)], tmp, more)
            if also:
                round_(tool, "both libraries together", [(ROOT, market_name(ROOT), mine)] + also, tmp, more)
            if "--scenarios" in sys.argv:
                scenarios(tool, mine, also, tmp, more)
    for f in failures:
        print("FAIL", f)
    if "--json" in sys.argv:
        git = lambda *a: subprocess.run(["git", "-C", str(ROOT)] + list(a), capture_output=True, text=True).stdout.strip()
        pathlib.Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps({
            "kind": "install", "commit": git("rev-parse", "HEAD"), "changed": bool(git("status", "--porcelain")), "result": "failed" if failures else "passed",
            "rows": done, "failures": failures}, indent=1) + "\n", encoding="utf-8")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("### Installation: %s\n\n| Tool | Round | Result | Skills |\n| --- | --- | --- | --- |\n" % ("FAILED" if failures else "passed"))
            f.write("".join("| %s | %s | %s | %s |\n" % (d["tool"], d["round"], d["result"], d.get("skills", "")) for d in done))
            f.write("\nInstalled with the command-line tools. claude.ai, Claude Desktop and ChatGPT on the web were not tested.\n\n")
    print("Install test:", "ALL PASSED" if not failures else "%d FAILURES" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
