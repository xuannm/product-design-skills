#!/usr/bin/env python3
"""The workbooks in templates/ and in the skills are what their scripts write now, and shared scripts are the same.  Run: python evals/technical/check_templates.py"""
import pathlib, subprocess, sys, tempfile, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SKILLS = ROOT / "plugins/process/xnm-product-design/skills"
bad = []


def inside(path):
    """Names and contents of the parts. The packed bytes differ between versions of zlib."""
    z = zipfile.ZipFile(path)
    return [(n, z.read(n)) for n in z.namelist()]


with tempfile.TemporaryDirectory() as t:
    for skill, script, folder, name in (("xnm-technical-input-to-design", "tech_book.py", "technical", "Technical-Project-Config"), ("xnm-abnormal-case-finder", "state_book.py", "design-qa", "Design-State-Coverage"),
                                        ("xnm-design-system-foundations", "tech_book.py", "design-system", "Design-System-Config"),
                                        ("xnm-visual-design-review", "tech_book.py", "visual-review", "Visual-Review-Config"),
                                        ("xnm-design-build-parity", "qa_book.py", "build-check", "Design-Implementation-QA")):
        for end, more in ((".xlsx", []), (".example.xlsx", ["--example"])):
            new = pathlib.Path(t) / (name + end)
            subprocess.run([sys.executable, str(SKILLS / skill / "scripts" / script), "template", str(new)] + more, check=True, capture_output=True)
            for held in (ROOT / "templates" / folder / new.name, SKILLS / skill / "assets" / new.name):
                if not held.exists() or inside(held) != inside(new):
                    bad.append("%s is not what %s writes" % (held.relative_to(ROOT), script))
for name in ("tech_book.py", "project_book.py", "annotate.py"):
    if len({f.read_bytes() for f in SKILLS.glob("*/scripts/" + name)}) != 1:
        bad.append("copies of %s differ" % name)
print("ALL PASSED" if not bad else "FAILED: " + "; ".join(bad))
sys.exit(1 if bad else 0)
