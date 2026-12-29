#!/usr/bin/env python3
"""Measure the results of one state of the library on the design system cases: the same checks for every state.

  python evals/system/measure.py <folder with S01, S02 ...> [--json out.json]

It says whether files are there and hold together. It judges neither look nor sense. A file in another form than the case asked
for counts as not readable and is named."""
import importlib.util, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
SK = HERE.parents[1] / "plugins/process/xnm-product-design/skills"


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tt, sc = load(SK / "xnm-design-tokens/scripts/token_tool.py"), load(SK / "xnm-concept-to-system/scripts/system_check.py")


def joined(house, new):
    """Additions alone are a sound answer: what the new file does not name stays as it is in the system."""
    out = dict(house)
    for k, v in new.items():
        out[k] = joined(house[k], v) if isinstance(v, dict) and isinstance(house.get(k), dict) and "$value" not in v else v
    return out


def together(d, new, house, make):
    """The new file beside the house file; written to a folder of its own, the results stay as they are."""
    p = pathlib.Path(tempfile.mkdtemp()) / new.name
    p.write_text(json.dumps(make(json.loads((HERE / "material" / house).read_text(encoding="utf-8")), json.loads(new.read_text(encoding="utf-8")))), encoding="utf-8")
    return p


def parts_joined(house, new):
    named = {c["name"] for c in new["components"]}
    return dict(house, **dict(new, components=new["components"] + [c for c in house["components"] if c["name"] not in named]))


def measure(folder, case):
    r, d = {"case": case["id"], "files_missing": []}, folder / case["id"]
    wanted = [w.strip("().,") for w in case["files"].split() if w.strip("().,").endswith((".html", ".json", ".css", ".md"))]
    r["files_missing"] = [w for w in dict.fromkeys(wanted) if w not in case["material"] and not (d / w).is_file()]
    tokens = next((d / n for n in ("tokens.json", "new-tokens.json", "fixed-tokens.json") if (d / n).is_file()), None)
    if not tokens and "house-tokens.json" in case["material"] and (d / "house-tokens.json").is_file():
        tokens = d / "house-tokens.json"
    pages = sorted(d.glob("*.html"))
    try:
        if tokens and tokens.name == "new-tokens.json":
            tokens = together(d, tokens, "house-tokens.json", joined)
        t = tt.Tokens(tokens) if tokens else None
    except (ValueError, OSError) as err:
        t, r["not_readable"] = None, str(err)
    if t:
        found, ratios = tt.check(t, pages)
        count = lambda codes, level="fail": sum(f["level"] == level and f["code"] in codes for f in found)
        r["tokens"], r["faults_in_file"], r["pairs_measured"], r["pairs_too_low"] = len(t.all), count(["TKN-0%d" % i for i in range(1, 10)]), len(ratios), sum(x["ratio"] < x["min"] for x in ratios)
        r["raw_values_in_pages"] = sum("is written into" in f["text"] for f in found)
        r["unknown_names_in_pages"] = sum("is no token" in f["text"] for f in found)
        if "house-tokens.json" in case["material"]:
            x = tt.diff(tt.Tokens(HERE / "material/house-tokens.json"), t)
            r["existing_changed"] = sorted(x["changed"]) + x["removed"] + sorted(x["perhaps_renamed"])
            r["added"] = len(x["added"])
    parts = next((d / n for n in ("components.json", "new-components.json", "house-components.json") if (d / n).is_file()), None)
    if parts:
        try:
            if parts.name == "new-components.json":
                parts = together(d, parts, "house-components.json", parts_joined)
            system = json.loads(parts.read_text(encoding="utf-8"))
            found, used = sc.check(system, [str(p) for p in pages])
            r["components"], r["described_not_used"] = len(system["components"]), sum("stands on no screen" in f["text"] for f in found)
            r["used_not_described"], r["marked_parts"] = sum("used and not described" in f["text"] for f in found), sum(sum(v.values()) for v in used.values())
        except (ValueError, KeyError, TypeError, AttributeError) as err:
            r["components_not_readable"] = str(err)[:200]
    return r


def main(argv):
    if not argv:
        sys.exit(__doc__)
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
    rows = [measure(pathlib.Path(argv[0]), c) for c in cases if (pathlib.Path(argv[0]) / c["id"]).is_dir()]
    for r in rows:
        print(json.dumps(r))
    if "--json" in argv:
        pathlib.Path(argv[argv.index("--json") + 1]).write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
