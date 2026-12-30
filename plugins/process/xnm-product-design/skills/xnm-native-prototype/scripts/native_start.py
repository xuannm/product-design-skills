#!/usr/bin/env python3
"""Write a small native prototype with simulated data to begin from: Android (Kotlin, Compose) and iOS (Swift, SwiftUI).

    python native_start.py android|ios|both <new folder> --name "Tool library" --id com.example.toollibrary [--build name]

The projects hold an invented feature (borrow a tool) with a list, a detail, one request, its five answers, a page for the moderator, a log and
a way back to the beginning. Replace the content and the screens; keep the parts in Simulated.kt and Simulated.swift apart from the screens.
The script builds nothing and installs nothing: that needs the Android SDK, or Xcode on a Mac. It writes only into a folder that is new or empty.
Python standard library only."""
import argparse
import datetime
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent / "starter"
ID = re.compile(r"[a-z][a-z0-9]*(\.[a-z][a-z0-9]*){1,}")
KOTLIN = {"as", "break", "class", "continue", "do", "else", "false", "for", "fun", "if", "in", "interface", "is", "null", "object", "package", "return",
          "super", "this", "throw", "true", "try", "typealias", "typeof", "val", "var", "when", "while", "int", "new", "public", "private", "static", "void"}


def faults(name, ident, build):
    out = []
    if not name.strip() or len(name) > 30 or re.search(r"[\"\\$<>&'\n]", name):
        out.append("the name needs 1 to 30 characters, without quotes, backslash, $, <, > and &")
    if not ID.fullmatch(ident) or set(ident.split(".")) & KOTLIN:
        out.append("the ID needs small letters and digits in at least two parts, such as com.example.toollibrary, and no word of the programming language")
    if not re.fullmatch(r"[\w. -]{1,40}", build):
        out.append("the build needs 1 to 40 letters, digits, dots, blanks or hyphens")
    return out


def write(platform, folder, name, ident, build):
    """The files that were written, as paths inside the folder."""
    done = []
    for source in sorted(p for p in (HERE / platform).rglob("*") if p.is_file()):
        target = folder / platform / source.relative_to(HERE / platform)
        text = source.read_text(encoding="utf-8")
        for mark, value in (("__NAME__", name), ("__ID__", ident), ("__BUILD__", build)):
            text = text.replace(mark, value)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        done.append(target.relative_to(folder).as_posix())
    return done


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("platform", choices=("android", "ios", "both"))
    ap.add_argument("folder")
    ap.add_argument("--name", required=True)
    ap.add_argument("--id", required=True)
    ap.add_argument("--build", default="first " + datetime.date.today().isoformat())
    a = ap.parse_args(argv)
    folder, bad = pathlib.Path(a.folder), faults(a.name, a.id, a.build)
    if folder.exists() and (not folder.is_dir() or any(folder.iterdir())):
        bad.append("%s is there already and not empty; nothing was written" % folder)
    for b in bad:
        print("error:", b)
    if bad:
        return 1
    for platform in ("android", "ios") if a.platform == "both" else (a.platform,):
        print("%s: %d files in %s" % (platform, len(write(platform, folder, a.name, a.id, a.build)), folder / platform))
    print("NOT BUILT. Android: open the folder in Android Studio, or `gradle wrapper` once and `./gradlew assembleDebug`. iOS: open Prototype.xcodeproj in Xcode on a Mac.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
