#!/usr/bin/env python3
"""Build one installable package per plugin and platform.

    python tools/build_packages.py            write dist/<plugin>-claude.zip, dist/<plugin>-chatgpt.zip,
                                              dist/<plugin>-gemini.zip, SHA256SUMS and report.json
    python tools/build_packages.py --version 1.2.0   also fail unless every plugin.json is at that version (used for a release tag)
    python tools/build_packages.py --verify <dist>   check finished archives on disk: sums, report, commit and content. Used before a release
    python tools/build_packages.py --check    validate the manifests and test-build every package in memory; write nothing

plugins/ stays the only source. A package holds the same skill files, byte for byte, with one exception, `user-invocable`. What differs per platform:

- Claude: .claude-plugin/plugin.json, skills/, commands/, README.md, LICENSE and any CHANGELOG.md
- ChatGPT: plugin.json at the root of the archive (Agent Plugins 1.0.0, with the settings under extensions.com.openai), skills/, README.md,
  LICENSE and any CHANGELOG.md. Commands are left out: Agent Plugins 1.0.0 has two component types, skills and MCP servers. The line
  `user-invocable: false` at the head of a skill is left out too: it keeps a skill out of the menu of Claude Code and is no field of Agent Skills
- Gemini: no plugin but one skill that holds the others as text files, made by tools/one_skill.py. For the Gemini app, which takes one skill in an
  upload, and for any other assistant that takes one skill or a set of text files
- README.md: links that leave the plugin folder are turned into links to the repository, because an archive holds one plugin only

The same commit gives the same bytes: files are sorted, stored without compression and carry one fixed date.

Rules checked, with the page each comes from (read 27 December 2026):
- https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md             manifest fields, name, fixed location of skills
- https://developers.openai.com/plugins/deploy/submission                                 fields and limits of com.openai.interface, archive root
- https://agentskills.io/specification                                                    name and description of a skill
- https://claude.com/docs/plugins/overview  and  /docs/plugins/platform-support           one .claude-plugin/plugin.json, 200 MB, 5,000 files
This is package validation. It does not show that a plugin installs: tools/install_test.py does that for the two command-line tools.
"""
import hashlib, importlib.util, io, json, pathlib, re, subprocess, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("one_skill", ROOT / "tools" / "one_skill.py")
one_skill = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(one_skill)
PLUGINS, DIST = ROOT / "plugins", ROOT / "dist"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
PORTABLE = {"$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions"}
SHARED = ("name", "description", "author", "homepage", "repository", "license", "keywords")   # must agree in the two manifests
INTERFACE = {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80, "category": 60}   # required, with limit
INTERFACE_OPTIONAL = {"capabilities", "websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL", "defaultPrompt", "brandColor",
                      "brandColorDark", "composerIcon", "composerIconDark", "logo", "logoDark", "screenshots"}
DOCS = ("README.md", "LICENSE", "CHANGELOG.md")
SKIP_DIRS, SKIP_SUFFIX = {"__pycache__", ".git"}, {".pyc", ".pyo"}
DEVELOPMENT = re.compile(r"(^|/)(\.git|\.github|\.claude|\.env[^/]*|\.npmrc|\.netrc|node_modules|__pycache__|evals|dist|AGENTS\.md|CLAUDE\.md|\.DS_Store)(/|$)|\.(pem|key|p12|pyc)$")
SECRET = re.compile(rb"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-(?:ant-|proj-)?[A-Za-z0-9_-]{32,}|AKIA[0-9A-Z]{16}|xox[abprs]-[A-Za-z0-9-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----")
MAX_FILES, MAX_BYTES = 5000, 200 * 1024 * 1024
ONE = "gemini"                                         # one skill for assistants without plugins
LINK = re.compile(r"(\]\()((?:\.\./)+)([^)\s]+)(\))")
PLATFORMS = ("claude", "chatgpt")                     # packages that are plugins
HIDDEN = re.compile(rb"\A(---\n(?:(?!---\n).*\n)*?)user-invocable: false\n")      # only in the head of a SKILL.md, never in its text
FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}      # Agent Skills


def plugin_dirs():
    return sorted((p.parent for p in PLUGINS.glob("*/*/plugin.json")), key=lambda p: p.name)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def contrast(a, b):
    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def check_manifests(plugin):
    """Problems in the two source manifests of a plugin."""
    out, claude, port = [], load(plugin / ".claude-plugin" / "plugin.json"), load(plugin / "plugin.json")
    say = lambda m: out.append("%s: %s" % (plugin.name, m))
    if port.get("$schema") != SCHEMA:
        say("plugin.json: $schema must be %s" % SCHEMA)
    for k in sorted(set(port) - PORTABLE):
        say("plugin.json: field '%s' is not in Agent Plugins 1.0.0" % k)
    if not re.fullmatch(r"(?!.*--)[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?", str(port.get("name", ""))):
        say("plugin.json: name must be 1 to 64 lower-case letters, digits and single hyphens")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(port.get("version", ""))):
        say("plugin.json: version must be a semantic version such as 1.0.0")
    for k in ("description", "homepage", "repository", "license"):
        if not isinstance(port.get(k), str) or not port[k]:
            say("plugin.json: %s missing" % k)
    if len(port.get("description", "")) > 500:
        say("plugin.json: description over 500 characters, which Claude refuses at the upload")
    if re.search(r"[<>]|https?://", port.get("description", "")):
        say("plugin.json: description with an angle bracket or a web address, which Claude refuses at the upload")
    author = port.get("author")
    if not isinstance(author, dict) or not author.get("name") or set(author) - {"name", "email", "url"}:
        say("plugin.json: author must be an object with a name, and only name, email and url")
    if not isinstance(port.get("keywords"), list) or len(port["keywords"]) > 25:
        say("plugin.json: keywords must be a list of at most 25")
    for k in SHARED:
        if port.get(k) != claude.get(k):
            say("the two manifests disagree on '%s'" % k)
    ext = port.get("extensions", {}).get("com.openai", {})
    if "apps" in ext or "hooks" in ext:
        say("plugin.json: apps and hooks are not accepted in an uploaded package")
    ui = ext.get("interface", {})
    for k, limit in INTERFACE.items():
        v = ui.get(k)
        if not isinstance(v, str) or not v.strip():
            say("plugin.json: com.openai interface.%s missing" % k)
        elif len(v) > limit:
            say("plugin.json: com.openai interface.%s has %d characters, limit %d" % (k, len(v), limit))
    for k in sorted(set(ui) - set(INTERFACE) - INTERFACE_OPTIONAL):
        say("plugin.json: com.openai interface.%s is not a documented field" % k)
    prompts = ui.get("defaultPrompt", [])
    if isinstance(prompts, str):
        prompts = [prompts]
    if len(prompts) > 3 or any(len(p) > 128 for p in prompts):
        say("plugin.json: defaultPrompt takes at most 3 prompts of 128 characters")
    for k, against in (("brandColor", "#FFFFFF"), ("brandColorDark", "#212121")):
        if k in ui and (not re.fullmatch(r"#[0-9A-Fa-f]{6}", ui[k]) or contrast(ui[k], against) < 2):
            say("plugin.json: %s must be #RRGGBB with a contrast of 2:1 against %s" % (k, against))
    return out


def repo_url(plugin):
    return load(plugin / "plugin.json")["repository"].rstrip("/")


def adapt_readme(text, plugin):
    """Turn links that leave the plugin folder into links to the repository."""
    def fix(m):
        target, _, anchor = m.group(3).partition("#")
        path = (plugin / m.group(2) / target).resolve()
        if plugin in path.parents or ROOT not in path.parents:
            return m.group(0)
        kind = "tree" if path.is_dir() else "blob"
        return "%s%s/%s/main/%s%s%s" % (m.group(1), repo_url(plugin), kind, path.relative_to(ROOT).as_posix(), "#" + anchor if anchor else "", m.group(4))
    return LINK.sub(fix, text)


def skill_files(plugin, platform="claude"):
    files = {p.relative_to(plugin).as_posix(): p.read_bytes() for p in sorted((plugin / "skills").rglob("*"))
             if p.is_file() and not SKIP_DIRS & set(p.parts) and p.suffix not in SKIP_SUFFIX and p.name != ".DS_Store"}
    if platform != "claude":
        files = {n: HIDDEN.sub(rb"\1", raw) if n.endswith("/SKILL.md") else raw for n, raw in files.items()}
    return files


def package(plugin, platform):
    """Return {path in archive: bytes} for one plugin and platform."""
    if platform == ONE:
        return one_skill.package(plugin)
    files = skill_files(plugin, platform)
    for name in DOCS:
        if (plugin / name).exists():
            files[name] = (plugin / name).read_bytes()
    if "README.md" in files:
        files["README.md"] = adapt_readme(files["README.md"].decode("utf-8"), plugin).encode("utf-8")
    for p in sorted((plugin / "assets").glob("*.svg")):                    # the pictures of the README
        files["assets/" + p.name] = p.read_bytes()
    if platform == "claude":
        files[".claude-plugin/plugin.json"] = (plugin / ".claude-plugin" / "plugin.json").read_bytes()
        icon = load(plugin / ".claude-plugin" / "plugin.json").get("icon")
        if icon:
            files[pathlib.PurePosixPath(icon).as_posix()] = (plugin / icon).read_bytes()
        for p in sorted((plugin / "commands").glob("*.md")):
            files["commands/" + p.name] = p.read_bytes()
    else:
        files["plugin.json"] = (plugin / "plugin.json").read_bytes()
    return files


def archive(files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        for path in sorted(files):
            info = zipfile.ZipInfo(path, (1980, 1, 1, 0, 0, 0))
            info.create_system, info.external_attr = 3, 0o100644 << 16
            z.writestr(info, files[path])
    return buf.getvalue()


def check_archive(data, plugin, platform):
    """Problems in a finished archive, read back from its bytes and compared with the source."""
    out, label = [], "%s-%s.zip" % (plugin.name, platform)
    say = lambda m: out.append("%s: %s" % (label, m))
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if z.testzip():
            say("damaged archive")
        infos, files = z.infolist(), {n: z.read(n) for n in z.namelist()}
    if len(files) != len(infos):
        say("a path occurs twice")
    if len(files) > MAX_FILES or sum(map(len, files.values())) > MAX_BYTES:
        say("over %d files or 200 MB" % MAX_FILES)
    for n in files:
        if n.startswith("/") or "\\" in n or ".." in pathlib.PurePosixPath(n).parts:
            say("unsafe path %s" % n)
        if DEVELOPMENT.search(n):
            say("%s is a development or credential file and does not belong in a package" % n)
        if SECRET.search(files[n]):
            say("%s holds something that looks like a credential" % n)          # the text itself is never printed
    for i in infos:
        if i.external_attr >> 16 & 0o170000 == 0o120000:
            say("%s is a symbolic link" % i.filename)
    if platform == ONE:
        for m in one_skill.check(files, plugin):
            say(m)
        return out, ["SKILL.md"], len(files)
    want = {"claude": ".claude-plugin/plugin.json", "chatgpt": "plugin.json"}[platform]
    manifests = [n for n in files if pathlib.PurePosixPath(n).name == "plugin.json"]
    if manifests != [want]:
        say("must hold exactly one manifest, %s; found %s" % (want, manifests))
    elif json.loads(files[want])["name"] != plugin.name:
        say("the manifest has another name")
    elif platform == "claude" and pathlib.PurePosixPath(json.loads(files[want]).get("icon") or want).as_posix() not in files:
        say("the icon of the manifest is not in the archive")
    source = skill_files(plugin, platform)
    for n in sorted(set(source) | {n for n in files if n.startswith("skills/")}):
        if source.get(n) != files.get(n):
            say("%s differs from the source or is missing" % n)
    folders = {n.split("/")[1] for n in files if n.startswith("skills/")}
    for s in sorted(folders):
        text = files.get("skills/%s/SKILL.md" % s, b"").decode("utf-8")
        fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
        name = re.search(r'^name:\s*"?([^"\n]+)"?', fm.group(1), re.M) if fm else None
        desc = re.search(r'^description:\s*"?(.*?)"?\s*$', fm.group(1), re.M) if fm else None
        if not name or name.group(1).strip() != s or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s) or len(s) > 64:
            say("%s: SKILL.md missing, or its name is not the folder name" % s)
        if not desc or not 1 <= len(desc.group(1)) <= 1024:
            say("%s: description must have 1 to 1024 characters" % s)
        elif re.search(r"[<>]", desc.group(1)):
            say("%s: description with an angle bracket, which Claude refuses at the upload" % s)
        if len("%s:%s" % (plugin.name, s)) > 64:
            say("%s: plugin and skill name together over 64 characters, which ChatGPT refuses" % s)
        keys = set(re.findall(r"^([A-Za-z-]+):", fm.group(1), re.M)) if fm else set()
        if keys - FIELDS - ({"user-invocable"} if platform == "claude" else set()):
            say("%s: frontmatter field outside the Agent Skills specification: %s" % (s, sorted(keys)))
    for n, raw in files.items():
        if n.endswith(".md"):
            prose = re.sub(r"^```.*?^```|`[^`\n]*`", "", raw.decode("utf-8"), flags=re.M | re.S)     # code is not a link
            for target in re.findall(r"\]\(([^)\s]+)\)", prose):
                t = target.split("#")[0]
                if not t or re.match(r"[a-z]+:", t):
                    continue
                parts = []
                for part in (pathlib.PurePosixPath(n).parent / t).parts:
                    parts = parts[:-1] if part == ".." and parts else parts + [part]
                path = "/".join(parts)
                if path not in files and not any(f.startswith(path + "/") for f in files):
                    say("%s links to %s, which is not in the archive" % (n, target))
    for need in ("README.md", "LICENSE"):
        if need not in files:
            say("%s missing" % need)
    return out, sorted(folders), len(files)


def run():
    """Validate everything. Returns (problems, {file name: bytes}, rows for the report)."""
    problems, archives, rows = [], {}, []
    for plugin in plugin_dirs():
        problems += check_manifests(plugin)
        if any(p.startswith(plugin.name + ": plugin.json: repository") for p in problems):
            continue
        for platform in PLATFORMS + (ONE,):
            data = archive(package(plugin, platform))
            if data != archive(package(plugin, platform)):
                problems.append("%s-%s.zip: two builds differ" % (plugin.name, platform))
            found, skills, count = check_archive(data, plugin, platform)
            problems += found
            name = "%s-%s.zip" % (plugin.name, platform)
            archives[name] = data
            rows.append({"file": name, "plugin": plugin.name, "platform": platform, "version": load(plugin / "plugin.json").get("version"),
                         "skills": len(skills), "files": count, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    return problems, archives, rows


def verify(folder, commit=""):
    """Problems of finished archives on disk, and the report. Nothing is built: the files are what would be published."""
    folder = pathlib.Path(folder)
    if not (folder / "report.json").exists() or not (folder / "SHA256SUMS").exists():
        return ["%s holds no report.json or no SHA256SUMS" % folder], {}
    report, out, plugins = load(folder / "report.json"), [], {p.name: p for p in plugin_dirs()}
    sums = dict(reversed(line.split("  ", 1)) for line in (folder / "SHA256SUMS").read_text(encoding="utf-8").split("\n") if line)
    found, want = {p.name for p in folder.glob("*.zip")}, {"%s-%s.zip" % (p, x) for p in plugins for x in PLATFORMS + (ONE,)}
    out += ["%s is missing" % n for n in sorted(want - found)] + ["%s belongs to no plugin" % n for n in sorted(found - want)]
    if set(sums) != found or {r["file"] for r in report["packages"]} != found:
        out.append("SHA256SUMS, report.json and the folder do not name the same archives")
    if commit and report.get("commit") != commit:
        out.append("the archives were built from commit %s, not from %s" % (report.get("commit"), commit))
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip() if (ROOT / "VERSION").exists() else ""
    for r in report["packages"]:
        if r["file"] not in found & want:
            continue
        data = (folder / r["file"]).read_bytes()
        if not hashlib.sha256(data).hexdigest() == r["sha256"] == sums.get(r["file"]):
            out.append("%s: the sum is not the recorded one" % r["file"])
            continue
        if version and r["version"] != version:
            out.append("%s: version %s, VERSION says %s" % (r["file"], r["version"], version))
        out += check_archive(data, plugins[r["plugin"]], r["platform"])[0]
    return out, report


def main():
    if "--verify" in sys.argv:
        git = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        problems, report = verify(sys.argv[sys.argv.index("--verify") + 1], git)
        for p in problems:
            print("FAIL", p)
        print("%d finished archives of commit %s: %s" % (len(report.get("packages", [])), report.get("commit"), "VALID" if not problems else "%d FAILURES" % len(problems)))
        return 1 if problems else 0
    problems, archives, rows = run()
    if "--version" in sys.argv:
        want = sys.argv[sys.argv.index("--version") + 1]
        problems += ["%s: version is %s, the release is %s" % (r["plugin"], r["version"], want) for r in rows if r["platform"] == "chatgpt" and r["version"] != want]
    for p in problems:
        print("FAIL", p)
    skills = sum(r["skills"] for r in rows if r["platform"] == "chatgpt")
    print("%d packages for %d plugins, %d skills in the sets for Claude and ChatGPT: %s" % (len(rows), len({r["plugin"] for r in rows}), skills, "VALID" if not problems else "%d FAILURES" % len(problems)))
    if problems or "--check" in sys.argv:
        return 1 if problems else 0
    DIST.mkdir(exist_ok=True)
    for old in list(DIST.glob("*.zip")):
        old.unlink()
    for name, data in archives.items():
        (DIST / name).write_bytes(data)
    git = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True)
    (DIST / "SHA256SUMS").write_text("".join("%s  %s\n" % (r["sha256"], r["file"]) for r in rows), encoding="utf-8")
    (DIST / "report.json").write_text(json.dumps({"commit": git.stdout.strip() or None, "level": "package validation, not an installation test",
                                                  "packages": rows}, indent=1) + "\n", encoding="utf-8")
    print("Wrote %s" % DIST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
