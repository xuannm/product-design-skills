#!/usr/bin/env python3
"""Turn collected pictures of products, notes on them and scores into one board: a self-contained HTML page with sources. Standard library only, no network.

  python visual_board.py check board.json                          what is missing, doubled, not comparable or not backed
  python visual_board.py build board.json --out board.html         the page: clean and annotated views, side by side, sequences, matrix, sources
  python visual_board.py plan board.json --out plan.json           frames, pictures and notes in pixels, for building editable layers in a design tool
  python visual_board.py frames video.mp4 --at 0:03.5,0:07 --out frames/     single frames at given times (needs ffmpeg)
  python visual_board.py frames video.mp4 --changes --out frames/            frames where the picture changes, doubles left out (needs ffmpeg)
  python visual_board.py example <new folder>                      an invented board with drawn screens, to see the form

The form of board.json stands in references/visual-board.md. Pictures are never changed: notes are a layer of their own, placed by shares of the
picture (0 to 1), so they stay in place at any size. What the script cannot know: whether a picture shows what its caption says.
Exit code: 0 good, 1 check found something that must be put right (build stops), 2 wrong call or unreadable file, 3 a needed program is missing.
"""
import argparse, base64, collections, hashlib, html, json, pathlib, re, shutil, struct, subprocess, sys

SOURCES = {"direct": "Direct observation", "user": "Given by the user", "documentation": "Official documentation", "marketing": "Official marketing", "review": "Third-party review", "secondary": "Secondary visual reference", "unverified": "Unverified"}
KINDS = {"works": ("Works well", "✓", "#1a7f37"), "problem": ("Problem", "!", "#c4281c"), "risk": ("Possible risk", "?", "#8a5a00"), "interaction": ("Interaction", "→", "#0b5cad"), "opportunity": ("Opportunity", "+", "#7a3db8"), "unclear": ("Not enough evidence", "…", "#57606a")}
BASIS = {"seen": "seen", "estimated": "estimated by eye", "inferred": "inferred", "hypothesis": "hypothesis"}
MEASURED = re.compile(r"\b\d+(?:[.,]\d+)?\s?(?:px|pt|dp|rem|mm|ms|:1)\b|\b\d+(?:[.,]\d+)?\s?(?:seconds?|sec)\b", re.I)
GAPS = {"parity": "Others have it, we do not", "quality": "We have it, others do it better", "shared": "Weak everywhere", "differentiation": "A way to be different", "need": "Need shown by research", "innovation": "Worth an experiment", "avoid": "A fault not to repeat", "advantage": "Ours is better: keep it"}
FACTORS = {"impact": 25, "evidence": 20, "difference": 20, "strategy": 15, "frequency": 10, "feasibility": 10}      # a start, not a rule: "factors" on the board replaces it
FACTOR_NAMES = {"impact": "Effect on people", "evidence": "Strength of the evidence", "difference": "Sets us apart", "strategy": "Fits the strategy", "frequency": "How often used", "feasibility": "Feasible"}
EMPTY_WORDS = re.compile(r"^\W*(improve|enhance|optimi[sz]e|better|simplify|modernise|modernize|make)\b(?:\W+(?:the|our|its|a|more))*\W+(ux|ui|user experience|experience|design|interface|usability|app|product|look)\b[^,;:]{0,14}$", re.I)
TYPES = {"image/png": b"\x89PNG", "image/jpeg": b"\xff\xd8", "image/gif": b"GIF8", "image/webp": b"RIFF"}


class Wrong(Exception):
    pass
MARK = 'body::after{content:"XNM";content:"XNM" / "";position:fixed;right:6px;bottom:2px;z-index:40;font:9px/1 system-ui,sans-serif;letter-spacing:.1em;color:#6b7280;opacity:.28;pointer-events:none}'     # small mark of the library in the corner; "watermark": false in the file leaves it out


def picture(path):
    """(kind, width, height, bytes)"""
    raw = path.read_bytes()
    kind = next((k for k, m in TYPES.items() if raw.startswith(m)), None)
    if kind == "image/png":
        w, h = struct.unpack(">II", raw[16:24])
    elif kind == "image/gif":
        w, h = struct.unpack("<HH", raw[6:10])
    elif kind == "image/webp" and raw[8:12] == b"WEBP":
        form = raw[12:16]
        if form == b"VP8X":
            w, h = 1 + int.from_bytes(raw[24:27], "little"), 1 + int.from_bytes(raw[27:30], "little")
        elif form == b"VP8L":
            b = int.from_bytes(raw[21:25], "little")
            w, h = (b & 0x3FFF) + 1, (b >> 14 & 0x3FFF) + 1
        else:
            w, h = (x & 0x3FFF for x in struct.unpack("<HH", raw[26:30]))
    elif kind == "image/jpeg":
        i, w = 2, 0
        turned = False
        while i + 9 < len(raw):
            if raw[i] != 0xFF:
                i += 1
                continue
            m, n = raw[i + 1], struct.unpack(">H", raw[i + 2:i + 4])[0]
            if m == 0xE1 and raw[i + 4:i + 10] == b"Exif\0\0":
                turned = exif_turned(raw[i + 10:i + 2 + n])
            if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", raw[i + 5:i + 9])
                break
            i += 2 + n
        if not w:
            raise Wrong("%s: the size of the picture cannot be read" % path)
        if turned:
            w, h = h, w
    else:
        raise Wrong("%s is no PNG, JPEG, GIF or WebP picture" % path)
    return kind, w, h, raw


def exif_turned(t):
    """True when the browser will turn the picture by 90 degrees."""
    try:
        e = "<" if t[:2] == b"II" else ">"
        at = struct.unpack(e + "I", t[4:8])[0]
        for k in range(struct.unpack(e + "H", t[at:at + 2])[0]):
            tag, _, _, v = struct.unpack(e + "HHIH", t[at + 2 + 12 * k:at + 12 + 12 * k])
            if tag == 0x0112:
                return v >= 5
    except struct.error:
        pass
    return False


def load(path):
    path = pathlib.Path(path)
    b = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(b, dict):
        raise Wrong("%s is no board" % path)
    b["_root"] = path.resolve().parent
    for k in ("products", "evidence", "annotations", "comparisons", "sequences", "criteria", "scores", "findings", "opportunities", "concepts", "missing"):
        b.setdefault(k, [])
        if not isinstance(b[k], list) or not all(isinstance(x, dict) for x in b[k]):
            raise Wrong("%s: \"%s\" is a list of records" % (path, k))
    return b


def file_of(b, e):
    p = (b["_root"] / e["file"]).resolve()
    if b["_root"] not in p.parents:
        raise Wrong("%s: the picture %s lies outside of the folder of the board" % (e.get("id"), e["file"]))
    return p


def check(b):
    """[(level, text)]: "stop" must be put right before a board is built, "look" is said on the board or in the answer."""
    out = []
    stop, look = lambda t: out.append(("stop", t)), lambda t: out.append(("look", t))
    products = {p.get("id"): p for p in b["products"]}
    if not b.get("title") or not b.get("objective"):
        stop("the board has no title or no objective")
    evidence, sums = {}, collections.defaultdict(list)
    for name in ("products", "evidence", "annotations", "comparisons", "sequences", "criteria", "findings", "opportunities"):
        ids = collections.Counter(x.get("id") for x in b[name] if x.get("id") or name in ("products", "evidence", "annotations", "criteria", "opportunities"))
        for i, n in ids.items():
            if not i or n > 1:
                stop("%s: %s" % (name, "an entry has no id" if not i else "id %s is used twice" % i))
    for e in b["evidence"]:
        i = e.get("id")
        evidence[i] = e
        if e.get("product") not in products:
            stop("%s: product %r is not in the list of products" % (i, e.get("product")))
        if str(e.get("source_type", "")).lower() in ("ai", "generated", "ai-generated", "mockup", "redrawn"):
            stop("%s: a made picture is no evidence of a product. Put it under \"concepts\"" % i)
        elif e.get("source_type") not in SOURCES:
            stop("%s: source_type %r is none of %s" % (i, e.get("source_type"), ", ".join(SOURCES)))
        if e.get("source_type") != "user" and not re.match(r"https?://[^\s/]+\.[^\s]+", str(e.get("url", ""))):
            stop("%s: no address of the source" % i)
        if not e.get("state"):
            look("%s: no word on which screen or state it shows" % i)
        if not e.get("captured") and not e.get("published"):
            look("%s: neither the day of capture nor of publication is known" % i)
        if not isinstance(e.get("facts", {}), dict):
            stop("%s: \"facts\" is a list of names with values" % i)
            e["facts"] = {}
        if not e.get("version"):
            look("%s: version not known" % i)
        if e.get("file"):
            try:
                p = file_of(b, e)
                e["_pic"] = picture(p)
                sums[hashlib.sha256(e["_pic"][3]).hexdigest()].append(i)
            except (OSError, Wrong, struct.error) as err:
                stop("%s: %s" % (i, err))
        else:
            look("%s: no picture, only a reference" % i)
    for same in sums.values():
        if len(same) > 1:
            (stop if len({evidence[i].get("product") for i in same}) > 1 else look)("%s are the same picture%s" % (", ".join(same), " under different products" if len({evidence[i].get("product") for i in same}) > 1 else ": it counts once"))
    for pid in products:
        held = {e["version"] for e in b["evidence"] if e.get("product") == pid and e.get("version")}
        if len(held) > 1:
            look("%s: pictures from different versions (%s)" % (products[pid].get("name", pid), ", ".join(sorted(map(str, held)))))
        if not any(e.get("product") == pid and e.get("_pic") for e in b["evidence"]):
            look("%s: no picture at all" % products[pid].get("name", pid))
    in_sequence = {s.get("evidence") for q in b["sequences"] for s in q.get("steps", [])}
    for a in b["annotations"]:
        i, e, r = a.get("id"), evidence.get(a.get("evidence")), a.get("region")
        if not e or not e.get("_pic"):
            stop("%s: there is no picture %r" % (i, a.get("evidence")))
            continue
        if not (isinstance(r, list) and len(r) == 4 and all(type(x) in (int, float) and x == x for x in r) and 0 <= r[0] and 0 <= r[1] and r[2] > 0 and r[3] > 0 and r[0] + r[2] <= 1.0001 and r[1] + r[3] <= 1.0001):
            stop("%s: region is [left, top, width, height] as shares of the picture, 0 to 1; it holds %r" % (i, r))
        to = a.get("to")
        if to is not None and not (isinstance(to, list) and len(to) == 2 and all(type(x) in (int, float) and 0 <= x <= 1 for x in to)):
            stop("%s: \"to\" is [left, top], 0 to 1" % i)
        if a.get("kind") not in KINDS:
            stop("%s: kind %r is none of %s" % (i, a.get("kind"), ", ".join(KINDS)))
        if a.get("basis") not in BASIS:
            stop("%s: basis %r is none of %s" % (i, a.get("basis"), ", ".join(BASIS)))
        if not a.get("observation"):
            stop("%s: no observation" % i)
        if a.get("basis") == "seen" and a.get("kind") == "interaction" and a.get("evidence") not in in_sequence:
            stop("%s: what happens after a touch cannot be seen in one picture. Make it a sequence, or call it inferred" % i)
        if a.get("basis") in ("seen", None) and e.get("source_type") == "marketing" and a.get("kind") in ("works", "problem", "interaction"):
            look("%s: judged on a marketing picture, which may not be the product as it is" % i)
        if MEASURED.search(" ".join(str(a.get(k, "")) for k in ("observation", "impact"))) and not a.get("measured_by"):
            stop("%s: names a measured value without \"measured_by\"" % i)
    named = {x.get("id") for x in b["findings"] + b["opportunities"] if x.get("id")}
    for a in b["annotations"]:
        if a.get("for") and a["for"] not in named:
            stop("%s belongs to %s, which does not exist" % (a.get("id"), a["for"]))
        elif not a.get("for") and named:
            look("%s belongs to no finding and no opportunity" % a.get("id"))
    for c in b["comparisons"]:
        held = [evidence.get(i) for i in c.get("evidence", [])]
        if None in held or not held:
            stop("comparison \"%s\" names evidence that does not exist" % c.get("title"))
            continue
        for k, word in [("platform", "platforms"), ("state", "states"), ("market", "markets")] + [(k, "values of " + k) for k in b.get("same", [])]:
            values = {str(e.get(k) or (e.get("facts") or {}).get(k)) for e in held if e.get(k) or (e.get("facts") or {}).get(k)}
            if k in b.get("same", []) and any(not (e.get("facts") or {}).get(k) for e in held):
                look("comparison \"%s\": %s is not known for %s" % (c.get("title"), k, ", ".join(e["id"] for e in held if not (e.get("facts") or {}).get(k))))
            if len(values) > 1 and not c.get("note"):
                look("comparison \"%s\" puts different %s side by side (%s) without a note" % (c.get("title"), word, ", ".join(sorted(values))))
    for q in b["sequences"]:
        if q.get("product") not in products:
            stop("sequence \"%s\": product %r is not in the list" % (q.get("title"), q.get("product")))
        for n, s in enumerate(q.get("steps", []), 1):
            if s.get("evidence") and not evidence.get(s["evidence"], {}).get("_pic"):
                stop("sequence \"%s\", step %d: there is no picture %s" % (q.get("title"), n, s["evidence"]))
            if s.get("basis") == "seen" and not s.get("evidence"):
                stop("sequence \"%s\", step %d: seen, but without a picture" % (q.get("title"), n))
        if q.get("count") is not None and (q.get("complete") is not True or any(s.get("basis") != "seen" for s in q.get("steps", []))):
            stop("sequence \"%s\": steps are counted only when all of them were seen from start to end" % q.get("title"))
    criteria = {c.get("id"): c for c in b["criteria"]}
    for c in b["criteria"]:
        if type(c.get("weight", 1)) not in (int, float) or c.get("weight", 1) <= 0:
            stop("criterion %s: the weight is a number above 0" % c.get("id"))
        if not c.get("anchors"):
            look("criterion %s: nothing says what a low and a high score means" % c.get("id"))
    for s in b["scores"]:
        where = "score %s / %s" % (s.get("product"), s.get("criterion"))
        if s.get("product") not in products or s.get("criterion") not in criteria:
            stop("%s: no such product or criterion" % where)
        v = s.get("score")
        if v is None:
            continue
        if type(v) not in (int, float) or not 1 <= v <= 5:
            stop("%s: a score is 1 to 5, or null when it is not known" % where)
        names = s.get("evidence") or []
        if not names or any(i not in evidence for i in names):
            stop("%s: a score needs evidence that is on the board" % where)
        elif any(evidence[i].get("product") != s.get("product") for i in names):
            stop("%s: rests on a picture of another product" % where)
        elif all(evidence[i].get("source_type") in ("marketing", "unverified") for i in names):
            look("%s: rests only on marketing or unverified material" % where)
    for f in b["findings"]:
        if f.get("kind") not in ("strength", "weakness", "pattern", "opportunity", "principle", "avoid", "summary"):
            stop("finding %r: kind is strength, weakness, pattern, opportunity, principle, avoid or summary" % f.get("text", "")[:40])
        if any(i not in evidence for i in f.get("evidence", [])):
            stop("finding %r names evidence that does not exist" % f.get("text", "")[:40])
        if not f.get("evidence") and f.get("kind") != "summary":
            look("finding %r names no evidence: it is shown as a hypothesis" % f.get("text", "")[:40])
        if f.get("cause") and f.get("cause_basis") not in ("stated", "hypothesis"):
            stop("finding %r: a cause is \"stated\" by the maker, with its source, or a \"hypothesis\"" % f.get("text", "")[:40])
        if re.search(r"\b(no|none|not|never|lacks?|missing|without)\b", f.get("text", ""), re.I) and f.get("kind") in ("weakness", "opportunity") and not f.get("looked"):
            look("finding %r says that something is not there: \"looked\" says where one looked" % f.get("text", "")[:40])
    own = {p.get("id") for p in b["products"] if p.get("own")}
    has_own = any(e.get("product") in own for e in b["evidence"])
    factors = b.get("factors") or FACTORS
    if not isinstance(factors, dict) or not factors or any(type(v) not in (int, float) or v <= 0 for v in factors.values()):
        stop("factors: a name and a weight above 0 for each")
    for o in b["opportunities"]:
        i = o.get("id")
        if not o.get("title") or EMPTY_WORDS.search(o.get("title", "")):
            stop("%s: %r would fit any product. Say what is improved, for whom, where" % (i, o.get("title")))
        for k in ("problem", "who", "improvement", "downside", "validate"):
            if not o.get(k):
                look("%s: nothing on \"%s\"" % (i, k))
        if o.get("gap") not in GAPS:
            stop("%s: gap %r is none of %s" % (i, o.get("gap"), ", ".join(GAPS)))
        if o.get("gap") in ("parity", "quality", "advantage") and not has_own:
            stop("%s: a comparison with our own product needs evidence of our own product (\"own\": true)" % i)
        if o.get("gap") == "need" and not o.get("research"):
            stop("%s: a need is shown by research with people, not by what others built. Name it under \"research\", or take another kind" % i)
        refs = o.get("evidence", []) + o.get("findings", [])
        if any(x not in evidence and x not in named for x in refs):
            stop("%s names evidence or findings that do not exist" % i)
        if not refs:
            look("%s names no evidence: it is shown as a hypothesis" % i)
        for k, v in (o.get("scores") or {}).items():
            if k not in factors:
                stop("%s: %r is none of the factors" % (i, k))
            elif v is not None and (type(v) not in (int, float) or not 1 <= v <= 5):
                stop("%s: %s is 1 to 5, or null when it is not known" % (i, k))
        if (o.get("scores") or {}).get("feasibility") is not None and not o.get("feasibility_from"):
            stop("%s: who said how feasible it is? Give \"feasibility_from\", or null" % i)
    return out


def ranked(b):
    """[(opportunity, weighted mean or None, share covered)]: what must be dealt with whatever its score first, then by mean; the unknown last."""
    factors = b.get("factors") or FACTORS
    whole, out = sum(factors.values()), []
    for o in b["opportunities"]:
        held = {k: v for k, v in (o.get("scores") or {}).items() if v is not None}
        got = sum(factors[k] for k in held)
        out.append((o, sum(factors[k] * v for k, v in held.items()) / got if got and got / whole >= b.get("least_coverage", 0.6) else None, got / whole))
    return sorted(out, key=lambda x: (not x[0].get("must"), -(x[1] or 0)))


def totals(b):
    """{product: (weighted mean or None, share of the weights that is covered)}"""
    whole, out = sum(c.get("weight", 1) for c in b["criteria"]), {}
    weight = {c["id"]: c.get("weight", 1) for c in b["criteria"]}
    for p in b["products"]:
        held = {s["criterion"]: s["score"] for s in b["scores"] if s.get("product") == p["id"] and s.get("score") is not None}
        got = sum(weight[c] for c in held)
        cover = got / whole if whole else 0
        out[p["id"]] = (sum(weight[c] * v for c, v in held.items()) / got if got and cover >= b.get("least_coverage", 0.6) else None, cover)
    return out


# ---------------------------------------------------------------- the page
CSS = """
:root{--ink:#1c1f23;--soft:#57606a;--line:#d0d7de;--paper:#fff;--ground:#f6f7f8;font-synthesis:none}
*{box-sizing:border-box}body{margin:0;background:var(--ground);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",sans-serif}
main,.top>div{max-width:1480px;margin:0 auto;padding:0 32px}header.page{background:var(--paper);padding:56px 0 32px;border-bottom:1px solid var(--line)}header.page>div{max-width:1480px;margin:0 auto;padding:0 32px}
h1{font-size:38px;line-height:1.15;letter-spacing:-.015em;margin:0 0 12px;max-width:24em;text-wrap:balance}h2{font-size:26px;line-height:1.25;margin:0 0 6px;letter-spacing:-.01em;text-wrap:balance}h3{font-size:18px;line-height:1.35;margin:0 0 6px}p{margin:0 0 12px;max-width:72ch}
.lead{font-size:19px;max-width:62ch}.soft{color:var(--soft)}section{padding:48px 0 8px}section>p{margin-bottom:20px}.small,figcaption,td .soft{font-size:14px;line-height:1.45}
.top{position:sticky;top:0;z-index:3;background:var(--paper);border-bottom:1px solid var(--line)}.top>div{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;padding-top:10px;padding-bottom:10px}
.top fieldset{display:flex;flex-wrap:wrap;gap:4px 14px;border:0;margin:0;padding:0}.top legend{float:left;line-height:32px;padding:0;margin-right:10px;font-weight:600}label{display:inline-flex;gap:7px;align-items:center;min-height:32px;cursor:pointer}input{width:18px;height:18px;margin:0;accent-color:#1c1f23}
:focus-visible{outline:3px solid #0b5cad;outline-offset:2px}
.row{display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start;margin-bottom:28px}figure{margin:0;min-width:0}.row>figure{flex:var(--r) 1 calc(var(--r)*300px);max-width:calc(var(--r)*640px)}
.shot{position:relative;display:block;width:100%;padding:0;border:1px solid var(--line);background:#fff;cursor:zoom-in;font:inherit;color:inherit;text-align:left}.shot img{display:block;width:100%;height:auto}.shot svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
figcaption{padding-top:8px}figcaption strong{font-size:16px}
.study{display:grid;grid-template-columns:minmax(0,var(--w)) minmax(280px,1fr);gap:32px;margin-bottom:48px;align-items:start}.notes{list-style:none;margin:0;padding:0}.notes li{display:grid;grid-template-columns:30px 1fr;gap:12px;padding:12px 0;border-top:1px solid var(--line)}.notes li:first-child{border-top:0;padding-top:0}
.mark{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--c);color:#fff;font-weight:700;font-size:14px}.kind{color:var(--c);font-weight:600}.notes p{margin:2px 0 4px}
.film{display:flex;gap:12px;overflow-x:auto;padding-bottom:12px;margin-bottom:28px;align-items:flex-start}.film figure{flex:0 0 auto;width:calc(var(--r)*340px);max-width:78vw;min-width:150px}.film .gap{width:190px;border:2px dashed var(--soft);padding:16px;min-height:150px;background:var(--paper)}
.table{overflow-x:auto;margin-bottom:24px;background:var(--paper);border:1px solid var(--line)}table{border-collapse:collapse;width:100%;font-size:15px}th,td{padding:10px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}thead th{background:var(--ground);font-size:14px}tr:last-child>*{border-bottom:0}td b{font-variant-numeric:tabular-nums;font-size:18px}
ul.plain{margin:0 0 20px;padding-left:20px;max-width:80ch}ul.plain li{margin-bottom:8px}.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:12px 48px}
.ours{border:2px solid var(--ink);padding:24px;background:var(--paper);margin-bottom:24px}.empty{border:2px dashed var(--soft);padding:16px;background:var(--paper);margin-bottom:12px}
.chance{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:12px 40px;padding:24px 0;border-top:1px solid var(--line)}.chance h3{font-size:20px}.chance dl{display:grid;grid-template-columns:130px 1fr;gap:6px 16px;margin:0}dt{font-weight:600}dd{margin:0}.must{color:#a3180d}.map td{height:76px;width:28%}section>h2+.row,section>h2+.study,section>h2+div,section>h2+h3{margin-top:18px}
@media(max-width:860px){.chance{grid-template-columns:minmax(0,1fr)}.chance dl{grid-template-columns:1fr}dd{margin-bottom:6px}}
body.clean .shot svg{display:none}[hidden]{display:none!important}
dialog{border:0;padding:0;width:100vw;height:100vh;max-width:none;max-height:none;background:#22262b;color:#fff}dialog .bar{display:flex;gap:16px;align-items:center;justify-content:space-between;padding:10px 20px;position:sticky;top:0;left:0;background:#22262b;z-index:1}dialog button{font:inherit;padding:8px 16px;min-height:44px;background:#fff;color:#1c1f23;border:0;cursor:pointer}dialog .big{position:relative;width:max-content;margin:0 auto}dialog .big img{display:block}dialog .big svg{position:absolute;inset:0;width:100%;height:100%}
@media(max-width:860px){main,.top>div,header.page>div{padding-left:16px;padding-right:16px}h1{font-size:28px}.study{grid-template-columns:minmax(0,1fr)}.top{position:static}.row>figure{flex-basis:min(100%,calc(var(--r)*300px))}}
@media print{.top,dialog{display:none}body{background:#fff}section{break-before:page;padding-top:0}figure,.notes li,tr{break-inside:avoid}.film{flex-wrap:wrap}.shot{cursor:auto}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
"""
JS = """
const $=(s,r=document)=>[...r.querySelectorAll(s)];
document.getElementById('notes').addEventListener('change',e=>document.body.classList.toggle('clean',!e.target.checked));
$('input[name=product]').forEach(i=>i.addEventListener('change',()=>{const on=new Set($('input[name=product]:checked').map(x=>x.value));$('[data-product]').forEach(x=>x.hidden=!on.has(x.dataset.product))}));
const box=document.querySelector('dialog'),big=box.querySelector('.big'),name=box.querySelector('.name');
$('.shot').forEach(b=>b.addEventListener('click',()=>{big.replaceChildren(...[...b.children].map(c=>c.cloneNode(true)));name.textContent=b.getAttribute('aria-label');const i=big.querySelector('img');i.style.width=Math.max(i.naturalWidth/(window.devicePixelRatio||1),Math.min(i.naturalWidth,innerWidth-48))+'px';box.showModal()}));
box.querySelector('button').addEventListener('click',()=>box.close());
"""
esc = lambda t: html.escape(str(t if t is not None else ""), quote=True)


def places(notes, w, h):
    """[(note, number, box in pixels, centre of the marker)]. A marker stands at a corner of its box, beside the content, inside the picture and apart from the others."""
    r = max(14.0, min(w, h) * 0.03, w * 0.016)
    out, taken = [], []
    for n, a in enumerate(notes, 1):
        x, y, bw, bh = a["region"][0] * w, a["region"][1] * h, a["region"][2] * w, a["region"][3] * h
        spots = [(x - r * .4, y - r * .4), (x + bw + r * .4, y - r * .4), (x - r * .4, y + bh + r * .4), (x + bw + r * .4, y + bh + r * .4), (x + bw / 2, y - r * 1.2), (x + bw / 2, y + bh + r * 1.2), (x - r * 1.3, y + bh / 2), (x + bw + r * 1.3, y + bh / 2)]
        keep = lambda v, top: min(max(v, r + 2), top - r - 2)
        spots = [(keep(a_, w), keep(b_, h)) for a_, b_ in spots]
        apart = lambda s: all((s[0] - t[0]) ** 2 + (s[1] - t[1]) ** 2 >= (2.15 * r) ** 2 for t in taken)
        free = [s for s in spots if apart(s)]
        if not free:             # many notes on one spot: the nearest free place around the box
            step = r * 1.1
            free = sorted((s for i in range(int(w / step) + 1) for j in range(int(h / step) + 1) for s in [(keep(i * step, w), keep(j * step, h))] if apart(s)), key=lambda s: (s[0] - spots[0][0]) ** 2 + (s[1] - spots[0][1]) ** 2)
        spot = (free or spots)[0]
        taken.append(spot)
        out.append((a, n, (x, y, bw, bh), spot))
    return out, r


def layer(notes, w, h):
    if not notes:
        return ""
    placed, r = places(notes, w, h)
    line = max(2.0, r * .16)
    out = ['<svg viewBox="0 0 %d %d" aria-hidden="true" font-family="system-ui,sans-serif">' % (w, h)]
    for a, n, (x, y, bw, bh), (cx, cy) in placed:
        colour = KINDS[a["kind"]][2]
        dash = "" if a["basis"] == "seen" else ' stroke-dasharray="%.1f %.1f"' % (line * 4, line * 2.5)
        shape = 'x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="none"' % (x, y, bw, bh, line * 1.5)
        out.append('<g data-note="%s"><rect %s stroke="#fff" stroke-width="%.1f"/><rect class="box" %s stroke="%s" stroke-width="%.1f"%s/>' % (esc(a["id"]), shape, line * 2.2, shape, colour, line, dash))
        if a.get("to"):
            tx, ty, sx, sy = a["to"][0] * w, a["to"][1] * h, x + bw / 2, y + bh / 2
            d = max(((tx - sx) ** 2 + (ty - sy) ** 2) ** .5, 1)
            ux, uy = (tx - sx) / d, (ty - sy) / d
            head = "M%.1f %.1fL%.1f %.1fL%.1f %.1fZ" % (tx, ty, tx - ux * r - uy * r * .6, ty - uy * r + ux * r * .6, tx - ux * r + uy * r * .6, ty - uy * r - ux * r * .6)
            for col, wide in (("#fff", line * 2.4), (colour, line * 1.2)):
                out.append('<path d="M%.1f %.1fL%.1f %.1f" stroke="%s" stroke-width="%.1f"/><path d="%s" fill="%s"/>' % (sx, sy, tx - ux * r * .8, ty - uy * r * .8, col, wide, head, col))
        out.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#fff" stroke-width="%.1f"/><text x="%.1f" y="%.1f" text-anchor="middle" dominant-baseline="central" fill="#fff" font-weight="700" font-size="%.1f">%d</text></g>' % (cx, cy, r, colour, line, cx, cy, r * 1.15, n))
    return "".join(out) + "</svg>"


def shot(b, e, notes, products):
    kind, w, h, raw = e["_pic"]
    what = "%s: %s" % (products[e["product"]]["name"], e.get("state") or e.get("feature") or e["id"])
    if e["id"] not in b["_shown"]:
        b["_shown"][e["id"]] = "data:%s;base64,%s" % (kind, base64.b64encode(raw).decode())
    return '<button type="button" class="shot" aria-label="%s. Show in full size"><img src="%s" width="%d" height="%d" alt="%s">%s</button>' % (esc(what), b["_shown"][e["id"]], w, h, esc(e.get("alt") or what), layer(notes, w, h))


def caption(e, products, more=""):
    facts = [e.get("version") and "version %s" % e["version"] or "version not known", e.get("platform"), e.get("market"), *("%s %s" % x for x in (e.get("facts") or {}).items()), e.get("captured") and "captured %s" % e["captured"] or e.get("published") and "published %s" % e["published"] or "date not known", e.get("timestamp") and "at %s" % e["timestamp"]]
    warn = "" if e["source_type"] in ("direct", "user", "documentation") else " <strong class=\"small\">%s</strong>." % {"marketing": "Marketing picture, may differ from the product", "review": "From a review by others", "secondary": "Second-hand picture", "unverified": "Not verified"}[e["source_type"]]
    return "<figcaption><strong>%s</strong><br>%s%s<br><span class=\"soft\">%s · <a href=\"#%s\">%s</a></span>%s</figcaption>" % (esc(products[e["product"]]["name"]), esc(e.get("state") or ""), more, esc(", ".join(x for x in facts if x)), esc(e["id"]), esc(e["id"]), warn)


def rests(f):
    return " <span class=\"soft small\">%s</span>" % (", ".join('<a href="#%s">%s</a>' % (esc(i), esc(i)) for i in f["evidence"]) if f.get("evidence") else "Hypothesis: no picture shows it")


def build(b):
    products, ev = {p["id"]: p for p in b["products"]}, {e["id"]: e for e in b["evidence"]}
    b["_shown"] = {}
    of = collections.defaultdict(list)
    for a in b["annotations"]:
        of[a["evidence"]].append(a)
    say = lambda k: b.get("words", {}).get(k, k)
    parts = []

    def section(title, body, intro=""):
        parts.append("<section><h2>%s</h2>%s%s</section>" % (esc(say(title)), "<p class=\"soft\">%s</p>" % esc(intro) if intro else "", body))
    found = lambda *k: [f for f in b["findings"] if f["kind"] in k]
    lines = lambda fs: "<ul class=\"plain\">%s</ul>" % "".join("<li>%s%s</li>" % (esc(f["text"]), rests(f) if f["kind"] != "summary" or f.get("evidence") else "") for f in fs)
    if found("summary"):
        section("What we found", lines(found("summary")))
    if b["opportunities"]:
        order, factors, body = ranked(b), b.get("factors") or FACTORS, ""
        for o, mean, cover in order:
            facts = "".join("<dt>%s</dt><dd>%s</dd>" % (esc(say(t)), esc(o[k])) for k, t in (("problem", "Problem"), ("who", "For whom, when"), ("benefit", "What it may bring"), ("downside", "What it may cost"), ("alternative", "Another way"), ("constraints", "Limits"), ("validate", "How to find out"), ("metric", "How to measure")) if o.get(k))
            score = "%.1f, %s %d%%" % (mean, say("known:"), round(100 * cover)) if mean is not None else "%s %d%%" % (say("not ranked, known:"), round(100 * cover))
            body += '<article id="%s" class="chance"><div><h3>%s</h3><p class="small"><strong>%s</strong> · %s%s</p>%s<p>%s</p></div><dl class="small">%s</dl></article>' % (
                esc(o["id"]), esc(o["title"]), esc(say(GAPS[o["gap"]])), esc(score if not o.get("must") else say("outside the ranking")), " · " + esc(o["priority"]) if o.get("priority") else "",
                "<p class=\"must\"><strong>! %s</strong></p>" % esc(o["must"]) if o.get("must") else "", esc(o.get("improvement", "")) + rests({"evidence": o.get("evidence", []) + o.get("findings", [])}), facts)
        level = lambda v: 0 if v >= 3.67 else 1 if v >= 2.34 else 2
        grid, loose = [[[] for _ in range(3)] for _ in range(3)], []
        for o, _, _ in order:
            s = o.get("scores") or {}
            (grid[level(s["impact"])][2 - level(s["evidence"])] if s.get("impact") and s.get("evidence") else loose).append(o)
        link = lambda o: '<a href="#%s">%s</a>' % (esc(o["id"]), esc(o["title"]))
        if any(c for row in grid for c in row):
            body += '<h3>%s</h3><div class="table" tabindex="0" role="region" aria-label="%s"><table class="map"><thead><tr><th></th>%s</tr></thead><tbody>%s</tbody></table></div>%s' % (
                esc(say("Effect against evidence")), esc(say("Effect against evidence")), "".join('<th scope="col">%s</th>' % esc(say(x)) for x in ("Weak evidence", "Some evidence", "Strong evidence")),
                "".join('<tr><th scope="row">%s</th>%s</tr>' % (esc(say(t)), "".join("<td>%s%s</td>" % ("<br>".join(map(link, c)), "<br><span class=\"soft\">%s</span>" % esc(say(hint)) if c and hint else "") for c, hint in zip(row, hints))) for t, row, hints in zip(("Great effect", "Some effect", "Little effect"), grid, (("Find out first", "", "Do it"), ("", "", ""), ("Leave it", "", "")))),
                "<p class=\"small\">%s: %s</p>" % (esc(say("Not placed, because effect or evidence is not known")), ", ".join(map(link, loose))) if loose else "")
        body += "<p class=\"small soft\">%s: %s. %s</p>" % (esc(say("Weights")), esc(", ".join("%s %g" % (say(FACTOR_NAMES.get(k, k)), v) for k, v in factors.items())), esc(say("Unknown factors are left out and lower what is known. What concerns access, law, privacy or safety stands outside the ranking.")))
        section("Where we can do better", body)
    if any(f.get("gives") or f.get("costs") for f in b["findings"]):
        rows = "".join('<tr id="%s"><th scope="row">%s</th><td>%s%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (esc(f.get("id", "")), esc({"strength": "✓ ", "weakness": "! "}.get(f["kind"], "") + f["text"]), esc(f.get("gives", "")), rests(f), esc(f.get("costs", "")),
                       esc(" ".join(x for x in (f.get("works_when") and say("Works when") + " " + f["works_when"] + ".", f.get("fails_when") and say("Fails when") + " " + f["fails_when"] + ".") if x)), esc(" ".join(x for x in (f.get("alternative"), f.get("cause") and "%s: %s" % (say("Possible reason, not confirmed") if f["cause_basis"] == "hypothesis" else say("Reason given by the maker"), f["cause"])) if x))) for f in b["findings"] if f.get("gives") or f.get("costs"))
        section("What each way gives and costs", '<div class="table" tabindex="0" role="region" aria-label="%s"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (esc(say("What each way gives and costs")), "".join('<th scope="col">%s</th>' % esc(say(x)) for x in ("Finding", "Gives", "Costs", "When", "Another way, and why it may be so")), rows))
    for c in b["comparisons"]:
        figures = "".join('<figure data-product="%s" style="--r:%.4f">%s%s</figure>' % (esc(e["product"]), e["_pic"][1] / e["_pic"][2], shot(b, e, of[e["id"]], products), caption(e, products)) if e.get("_pic") else
                          '<figure class="empty" data-product="%s" style="--r:.6"><strong>%s</strong><p>%s</p>%s</figure>' % (esc(e["product"]), esc(products[e["product"]]["name"]), esc(say("No picture could be obtained")), caption(e, products)) for e in (ev[i] for i in c["evidence"]))
        section(c.get("title", ""), '<div class="row">%s</div>' % figures, c.get("note", ""))
    study = "".join('<div class="study" data-product="%s" style="--w:%dpx"><figure>%s%s</figure><ol class="notes">%s</ol></div>' % (
        esc(e["product"]), min(900, max(360, round(640 * e["_pic"][1] / e["_pic"][2]))), shot(b, e, of[i], products), caption(e, products),
        "".join('<li style="--c:%s"><span class="mark">%d</span><div><span class="kind">%s %s</span> <span class="soft small">%s · %s</span><p>%s</p>%s%s%s</div></li>' % (
            KINDS[a["kind"]][2], n, KINDS[a["kind"]][1], esc(say(KINDS[a["kind"]][0])), esc(a["id"]), esc(say(BASIS[a["basis"]]) + (", measured with " + a["measured_by"] if a.get("measured_by") else "") + (", " + a["confidence"] if a.get("confidence") else "")), esc(a["observation"]),
            '<p class="small">%s</p>' % esc(a["impact"]) if a.get("impact") else "", '<p class="small"><strong>%s</strong> %s</p>' % (esc(say("For us:")), esc(a["recommendation"])) if a.get("recommendation") else "",
            '<p class="small"><a href="#%s">%s</a></p>' % (esc(a["for"]), esc(a["for"])) if a.get("for") else "") for n, a in enumerate(of[i], 1))) for i, e in ev.items() if of[i])
    if study:
        section("Screen by screen", study)
    if b["sequences"]:
        rows = ""
        for q in b["sequences"]:
            steps = ""
            for n, s in enumerate(q["steps"], 1):
                e = ev.get(s.get("evidence"))
                text = "%d. %s" % (n, esc(s.get("action", "")))
                if e:
                    steps += '<figure style="--r:%.4f">%s<figcaption><strong>%s</strong><br>%s<br><span class="soft">%s · <a href="#%s">%s</a></span></figcaption></figure>' % (e["_pic"][1] / e["_pic"][2], shot(b, e, [], products), text, esc(s.get("response", "")), esc(say(BASIS.get(s.get("basis"), "inferred")) + (", at " + s["timestamp"] if s.get("timestamp") else "")), esc(e["id"]), esc(e["id"]))
                else:
                    steps += '<figure class="gap"><strong>%s</strong><p class="small">%s</p></figure>' % (text, esc(s.get("response") or say("Not seen: this step is not in the material")))
            rows += '<div data-product="%s"><h3>%s: %s</h3><p class="small soft">%s</p><div class="film" tabindex="0" role="group" aria-label="%s">%s</div></div>' % (esc(q["product"]), esc(products[q["product"]]["name"]), esc(q.get("title", "")), esc("%d steps, seen from start to end" % q["count"] if q.get("count") is not None else q.get("note") or say("Not seen from start to end, so the steps are not counted")), esc(q.get("title", "")), steps)
        section("Step by step", rows)
    if b["criteria"]:
        score = {(s["product"], s["criterion"]): s for s in b["scores"]}
        sums = totals(b)
        head = "<tr><th scope=\"col\">%s</th><th scope=\"col\">%s</th>%s</tr>" % (esc(say("Criterion")), esc(say("Weight")), "".join('<th scope="col" data-product="%s">%s</th>' % (esc(p["id"]), esc(p["name"])) for p in b["products"]))
        body = ""
        for c in b["criteria"]:
            cells = ""
            for p in b["products"]:
                s = score.get((p["id"], c["id"]))
                cells += '<td data-product="%s">%s</td>' % (esc(p["id"]), "<b>%s</b> %s%s%s" % (esc(s["score"]), esc(s.get("why", "")), rests(s), "<br><span class=\"soft\">%s</span>" % esc(s["confidence"]) if s.get("confidence") else "") if s and s.get("score") is not None else "<span class=\"soft\">%s</span>" % esc(s.get("why") if s and s.get("why") else say("Not known")))
            body += "<tr><th scope=\"row\">%s<br><span class=\"soft small\">%s</span></th><td>%s</td>%s</tr>" % (esc(c.get("name", c["id"])), esc(" · ".join("%s = %s" % x for x in sorted(c["anchors"].items())) if isinstance(c.get("anchors"), dict) else c.get("anchors", "")), esc(c.get("weight", 1)), cells)
        body += "<tr><th scope=\"row\">%s</th><td></td>%s</tr>" % (esc(say("Weighted mean of what is known")), "".join('<td data-product="%s">%s<br><span class="soft">%s %d%%</span></td>' % (esc(p["id"]), "<b>%.1f</b>" % sums[p["id"]][0] if sums[p["id"]][0] is not None else esc(say("Too little evidence for a mean")), esc(say("evidence covers")), round(100 * sums[p["id"]][1])) for p in b["products"]))
        uneven = len({round(v[1], 2) for v in sums.values()}) > 1
        section("Comparison", '<div class="table" tabindex="0" role="region" aria-label="%s"><table><thead>%s</thead><tbody>%s</tbody></table></div>' % (esc(say("Comparison")), head, body), "1 to 5. Unknown criteria are left out of the mean, not counted as weak." + (" The means rest on different criteria, so do not read them as a ranking." if uneven else ""))
    groups = [("Strengths", ("strength",)), ("Weaknesses", ("weakness",)), ("Patterns", ("pattern",)), ("Opportunities", ("opportunity",)), ("Principles for our design", ("principle",)), ("Better not", ("avoid",))]
    held = [(t, [f for f in found(*k) if not (f.get("gives") or f.get("costs"))]) for t, k in groups]
    held = [(t, fs) for t, fs in held if fs]
    if held:
        section("What follows", '<div class="cols">%s</div>' % "".join("<div><h3>%s</h3>%s</div>" % (esc(say(t)), lines(fs)) for t, fs in held))
    if b["concepts"]:
        body = ""
        for c in b["concepts"]:
            pic = ""
            if c.get("file"):
                kind, w, h, raw = picture(file_of(b, dict(c, id=c.get("title"))))
                pic = '<img style="max-width:100%%;height:auto" src="data:%s;base64,%s" width="%d" height="%d" alt="%s">' % (kind, base64.b64encode(raw).decode(), w, h, esc(c.get("alt") or c.get("title")))
            body += '<div class="ours"><h3>%s</h3><p>%s</p>%s%s</div>' % (esc(c.get("title", "")), esc(c.get("idea", "")), pic, "<p class=\"small\">%s</p>" % esc(c["differs"]) if c.get("differs") else "")
        section("Our own proposals", body, "Made for this project. Nothing here shows a product of others.")
    if b["missing"]:
        section("What could not be shown", "".join('<div class="empty"><strong>%s</strong>: %s</div>' % (esc(products.get(m.get("product"), {}).get("name", m.get("product", ""))), esc("%s. %s" % (m.get("what", ""), m.get("why", "")))) for m in b["missing"]), "Not found does not mean that a product does not have it.")
    rows = "".join('<tr id="%s" data-product="%s"><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
        esc(i), esc(e["product"]), esc(i), esc(products[e["product"]]["name"]), esc("; ".join(str(x) for x in (e.get("feature"), e.get("state"), e.get("timestamp") and "at " + e["timestamp"]) if x)),
        esc(", ".join(str(x) for x in ("version " + str(e["version"]) if e.get("version") else "version not known", e.get("platform"), e.get("market"), e.get("language"), e.get("viewport"), *("%s %s" % x for x in (e.get("facts") or {}).items())) if x)),
        esc(SOURCES[e["source_type"]]) + ("<br><a href=\"%s\" rel=\"noreferrer\">%s</a>" % (esc(e["url"]), esc(re.sub(r"^https?://", "", e["url"])[:60])) if re.match(r"https?://", str(e.get("url", ""))) else "") + "<br><span class=\"soft\">%s</span>" % esc(", ".join(x for x in ("captured " + e["captured"] if e.get("captured") else "", "published " + e["published"] if e.get("published") else "", e.get("method", "")) if x)),
        esc("; ".join(str(x) for x in (e.get("limits"), e.get("restrictions")) if x))) for i, e in ev.items())
    section("Sources", '<div class="table" tabindex="0" role="region" aria-label="%s"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (esc(say("Sources")), "".join("<th scope=\"col\">%s</th>" % esc(say(t)) for t in ("ID", "Product", "Shows", "Version and place", "Source", "Limits and use")), rows))
    legend = " ".join('<span class="small" style="--c:%s;white-space:nowrap"><span class="kind">%s</span> %s</span>' % (c, s, esc(say(t))) for k, (t, s, c) in KINDS.items() if any(a["kind"] == k for a in b["annotations"]))
    bar = '<div class="top"><div><label><input type="checkbox" id="notes" checked> %s</label><fieldset><legend>%s</legend>%s</fieldset>%s</div></div>' % (esc(say("Notes on the pictures")), esc(say("Products")), "".join('<label><input type="checkbox" name="product" value="%s" checked> %s</label>' % (esc(p["id"]), esc(p["name"])) for p in b["products"]), legend)
    return "<!DOCTYPE html><html lang=\"%s\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>%s</title><style>%s</style></head><body><header class=\"page\"><div><h1>%s</h1><p class=\"lead\">%s</p><p class=\"soft\">%s</p></div></header>%s<main>%s<p class=\"small soft\" style=\"padding:24px 0 48px\">%s</p></main><dialog aria-label=\"Picture\"><div class=\"bar\"><span class=\"name\"></span><button type=\"button\">%s</button></div><div class=\"big\"></div></dialog><script>%s</script></body></html>" % (
        esc(b.get("language", "en")), esc(b["title"]), CSS + (MARK if b.get("watermark", True) else ""), esc(b["title"]), esc(b["objective"]), esc(" · ".join(x for x in (b.get("date"), ", ".join(p["name"] for p in b["products"]), b.get("scope")) if x)), bar, "".join(parts),
        esc(b.get("use") or say("Pictures of products of others are shown for comparison, with their source. For internal use; check the rights before it is published.")), esc(say("Close")), JS)


def plan(b):
    """Frames in pixels for a design tool. The picture stays one layer, every note its own group."""
    ev, of, frames, x = {e["id"]: e for e in b["evidence"]}, collections.defaultdict(list), [], 0
    for a in b["annotations"]:
        of[a["evidence"]].append(a)
    for i, e in ev.items():
        if not e.get("_pic"):
            continue
        _, w, h, _ = e["_pic"]
        placed, r = places(of[i], w, h)
        frames.append({"name": "%s / %s / %s" % (e["product"], e.get("state") or "screen", i), "x": x, "y": 0, "width": w, "height": h, "picture": {"file": e["file"], "keep_proportions": True, "locked": True}, "caption": re.sub(r"<[^>]+>", " ", caption(e, {p["id"]: p for p in b["products"]})).strip(),
                       "source": e.get("url", ""), "notes": [{"name": "Note / %s" % a["id"], "number": n, "kind": KINDS[a["kind"]][0], "symbol": KINDS[a["kind"]][1], "colour": KINDS[a["kind"]][2], "dashed": a["basis"] != "seen", "box": [round(v, 1) for v in box], "marker": {"x": round(c[0], 1), "y": round(c[1], 1), "radius": round(r, 1)}, "arrow_to": [round(a["to"][0] * w, 1), round(a["to"][1] * h, 1)] if a.get("to") else None, "text": a["observation"], "impact": a.get("impact", ""), "recommendation": a.get("recommendation", "")} for a, n, box, c in placed]})
        x += w + 160
    return {"about": "Build each frame with the picture as a locked layer and every note as a component instance of its own; captions and texts stay text.", "title": b["title"], "frames": frames}


def seconds(t):
    try:
        v = 0.0
        for x in t.strip().split(":"):
            v = v * 60 + float(x)
        return v
    except ValueError:
        raise Wrong("%r is no time; write 0:07.5" % t)


def frames(video, out, at, changes, most):
    if not shutil.which("ffmpeg"):
        print("ffmpeg is not there: no frame was taken. Take screenshots of the video by hand and note the time of each")
        return 3
    if not video.is_file():
        raise Wrong("%s is not there" % video)
    if out.exists() and any(out.iterdir()):
        raise Wrong("%s is not empty" % out)
    out.mkdir(parents=True, exist_ok=True)
    made, seen = [], {}
    if changes:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(video), "-vf", "select='eq(n,0)+gt(scene,0.02)',showinfo", "-fps_mode", "vfr", "-frames:v", str(most * 4), str(out / "raw-%04d.png")], capture_output=True, text=True)
        times = [float(x) for x in re.findall(r"pts_time:\s*([\d.]+)", r.stderr)]
        shots = list(zip(times, sorted(out.glob("raw-*.png"))))
    else:
        shots = []
        for n, t in enumerate(at):
            p = out / ("raw-%04d.png" % n)
            r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-ss", "%.3f" % t, "-i", str(video), "-frames:v", "1", str(p)], capture_output=True, text=True)
            if p.exists():
                shots.append((t, p))
            else:
                print("nothing at %.1f s: is the video that long?" % t)
    if not shots:
        raise Wrong("no frame could be taken from %s: %s" % (video, r.stderr.strip().split("\n")[-1]))
    for t, p in shots:
        sign = hashlib.sha256(p.read_bytes()).hexdigest()
        if sign in seen or len(made) >= most:
            p.unlink()
            continue
        name = out / ("frame-%02d-%06.2fs.png" % (len(made) + 1, t))
        p.rename(name)
        seen[sign] = name
        made.append({"file": name.name, "timestamp": "%d:%05.2f" % (t // 60, t % 60)})
    (out / "frames.json").write_text(json.dumps({"video": video.name, "frames": made}, indent=1) + "\n", encoding="utf-8")
    for m in made:
        print("%-10s %s" % (m["timestamp"], m["file"]))
    print("%d frames. A cut or a changed speed in the video cannot be seen from this: take no durations from it" % len(made))
    return 0


# ---------------------------------------------------------------- an invented example: screens drawn here, pixel by pixel
def draw(w, h, boxes, ground=(255, 255, 255)):
    import zlib
    rows = [bytearray(bytes(ground) * w) for _ in range(h)]
    for x, y, bw, bh, c in boxes:
        for yy in range(max(0, y), min(h, y + bh)):
            rows[yy][3 * x:3 * min(w, x + bw)] = bytes(c) * (min(w, x + bw) - x)
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(b"".join(b"\0" + bytes(r) for r in rows))) + chunk(b"IEND", b"")


def example(folder):
    folder.mkdir(parents=True)
    ink, soft, blue, green, sand = (40, 44, 52), (205, 210, 216), (36, 92, 160), (52, 122, 86), (240, 232, 218)
    lines = lambda x, y, w, n: [(x, y + 26 * i, w - 40 * (i % 2), 12, soft) for i in range(n)]
    a = [(0, 0, 390, 64, ink), (24, 96, 240, 26, ink)] + lines(24, 144, 340, 4) + [(24, 280, 342, 120, sand), (24, 740, 342, 60, blue)]
    a2 = [(0, 0, 390, 64, ink), (24, 96, 200, 26, ink), (24, 160, 342, 56, soft), (24, 236, 342, 56, soft), (24, 740, 342, 60, blue)]
    b_ = [(0, 0, 820, 72, green), (32, 110, 320, 30, ink)] + lines(32, 170, 480, 6) + [(560, 110, 228, 200, sand), (560, 330, 228, 44, soft), (560, 384, 228, 44, green)]
    a0 = [(0, 0, 390, 64, (92, 60, 110)), (24, 96, 300, 26, ink), (24, 140, 342, 40, sand)] + lines(24, 206, 340, 9) + [(24, 470, 150, 40, soft), (190, 470, 150, 40, soft), (24, 530, 316, 40, soft)]
    for n, d in (("our-tool.png", draw(390, 844, a0)), ("tern-tool.png", draw(390, 844, a)), ("tern-form.png", draw(390, 844, a2)), ("moss-tool.png", draw(820, 600, b_))):
        (folder / n).write_bytes(d)
    board = {"title": "How two invented tool libraries let people reserve", "objective": "Decide where our own reserve button goes, and what has to stand beside it.", "date": "2026-01-15", "language": "en", "scope": "Everything here is invented",
             "products": [{"id": "ours", "name": "Our tool library", "own": True}, {"id": "tern", "name": "Tern Tools"}, {"id": "moss", "name": "Moss Shed"}],
             "evidence": [{"id": "VE-01", "product": "tern", "file": "tern-tool.png", "feature": "Reserve", "state": "Page of one tool", "platform": "phone", "version": "3.2", "captured": "2026-01-10", "source_type": "direct", "url": "https://tern.example/tools/12", "method": "screenshot in a browser"},
                          {"id": "VE-02", "product": "tern", "file": "tern-form.png", "feature": "Reserve", "state": "Choose a day", "platform": "phone", "version": "3.2", "captured": "2026-01-10", "source_type": "direct", "url": "https://tern.example/tools/12/reserve", "method": "screenshot in a browser"},
                          {"id": "VE-03", "product": "moss", "file": "moss-tool.png", "feature": "Reserve", "state": "Page of one tool", "platform": "tablet", "version": "1.0", "captured": "2026-01-11", "source_type": "marketing", "url": "https://moss.example/press", "limits": "A picture from the press page"},
                          {"id": "VE-04", "product": "ours", "file": "our-tool.png", "feature": "Reserve", "state": "Page of one tool", "platform": "phone", "version": "1.4", "captured": "2026-01-12", "source_type": "user"}],
             "annotations": [{"id": "AN-01", "evidence": "VE-01", "region": [0.06, 0.877, 0.877, 0.071], "kind": "works", "basis": "seen", "observation": "One large button at the lower edge, the only filled area in that colour.", "impact": "The next step is found without reading the page.", "recommendation": "Keep one filled button for each page.", "confidence": "high", "for": "FI-01"},
                             {"id": "AN-02", "evidence": "VE-01", "region": [0.06, 0.332, 0.877, 0.142], "kind": "risk", "basis": "hypothesis", "observation": "The box with the rules of the loan stands above the button but looks like an advertisement.", "impact": "People may pass over it.", "for": "OP-02"},
                             {"id": "AN-03", "evidence": "VE-03", "region": [0.683, 0.64, 0.278, 0.073], "kind": "problem", "basis": "seen", "observation": "The button is as wide as the field above it and has the colour of the header.", "impact": "It does not stand out as the next step.", "confidence": "medium", "for": "FI-02"},
                             {"id": "AN-04", "evidence": "VE-04", "region": [0.061, 0.557, 0.811, 0.118], "kind": "problem", "basis": "seen", "observation": "Three grey buttons of the same weight; none is the next step.", "for": "OP-01"},
                             {"id": "AN-05", "evidence": "VE-04", "region": [0.061, 0.166, 0.877, 0.047], "kind": "works", "basis": "seen", "observation": "The rule of the loan stands directly under the name.", "for": "OP-03"}],
             "comparisons": [{"title": "The page of one tool", "evidence": ["VE-04", "VE-01", "VE-03"], "note": "A phone beside a tablet: compare what stands together, not how much fits."}],
             "sequences": [{"title": "Reserve a tool", "product": "tern", "steps": [{"evidence": "VE-01", "action": "Opens the tool", "basis": "seen"}, {"evidence": "VE-02", "action": "Touches the button", "response": "A form with two fields opens", "basis": "seen"}, {"action": "Confirmation", "response": "Not seen: it needs an account", "basis": "inferred"}]}],
             "criteria": [{"id": "find", "name": "The way to reserve is found at once", "weight": 2, "anchors": {"1": "below several screens", "5": "seen first"}}, {"id": "rules", "name": "The rules are clear before reserving", "weight": 1, "anchors": {"1": "nowhere", "5": "beside the button, in one sentence"}}],
             "scores": [{"product": "tern", "criterion": "find", "score": 5, "evidence": ["VE-01"], "why": "Only filled button.", "confidence": "high"}, {"product": "tern", "criterion": "rules", "score": 3, "evidence": ["VE-01"], "why": "There, but looks like an advertisement.", "confidence": "medium"}, {"product": "moss", "criterion": "find", "score": 3, "evidence": ["VE-03"], "why": "Visible, not prominent.", "confidence": "low, marketing picture"}, {"product": "moss", "criterion": "rules", "score": None}, {"product": "ours", "criterion": "find", "score": 2, "evidence": ["VE-04"], "why": "Three equal buttons."}, {"product": "ours", "criterion": "rules", "score": 5, "evidence": ["VE-04"], "why": "Under the name, one line."}],
             "findings": [{"kind": "summary", "text": "Put reserving at the lower edge on the phone and say the rule in one sentence beside it."}, {"id": "FI-01", "kind": "strength", "text": "Tern Tools shows one next step for each page", "evidence": ["VE-01", "VE-02"], "gives": "Nobody has to choose.", "costs": "Other actions, such as asking about the tool, need a second place.", "works_when": "most visitors come to reserve", "fails_when": "people want to compare first", "alternative": "One filled button and a quiet link beside it."},
                          {"id": "FI-02", "kind": "weakness", "text": "At Moss Shed the button looks like the header", "evidence": ["VE-03"], "gives": "One colour, a calm page.", "costs": "The next step has to be looked for.", "fails_when": "somebody is there for the first time", "cause": "One brand colour for everything", "cause_basis": "hypothesis"},
                          {"kind": "principle", "text": "What binds people stands where they decide.", "evidence": ["VE-01"]}],
             "opportunities": [{"id": "OP-01", "title": "One clear next step on the page of a tool", "gap": "quality", "problem": "Three equal buttons leave the choice to the visitor.", "who": "Members who come to reserve, on a phone", "improvement": "Fill the button for reserving, at the lower edge; make the two others links.", "benefit": "Fewer visits that end without a reservation, if this is the reason.", "downside": "Asking about a tool is noticed less.", "alternative": "Keep all three and order them by use.", "validate": "Five people reserve on both versions; then compare the share that finishes.", "metric": "Reservations begun of visits to a tool", "evidence": ["VE-04", "VE-01"], "findings": ["FI-01"], "scores": {"impact": 4, "evidence": 3, "difference": 2, "strategy": None, "frequency": 5, "feasibility": None}, "priority": "Should"},
                               {"id": "OP-02", "title": "Say until when the tool is kept, beside the button", "gap": "shared", "problem": "In what we saw, the rule of the loan stands apart from the decision.", "who": "First-time borrowers", "improvement": "One sentence with the date under the button.", "downside": "One more line on a small screen.", "validate": "Ask five people after reserving when they have to bring it back.", "evidence": ["VE-01"], "scores": {"impact": 4, "evidence": 2, "difference": 4, "strategy": None, "frequency": 5, "feasibility": None}, "priority": "Should"},
                               {"id": "OP-03", "title": "Keep the rule under the name", "gap": "advantage", "problem": "It would be lost if the page followed the others.", "who": "Everybody who borrows", "improvement": "Leave it where it is.", "downside": "None seen.", "validate": "Nothing to do.", "evidence": ["VE-04"], "scores": {}, "priority": "Keep"}],
             "missing": [{"product": "moss", "what": "The steps after the button", "why": "Only a press picture was public"}]}
    (folder / "board.json").write_text(json.dumps(board, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="job", required=True)
    for name in ("check", "build", "plan"):
        a = sub.add_parser(name); a.add_argument("board"); a.add_argument("--out", type=pathlib.Path)
    a = sub.add_parser("frames"); a.add_argument("video", type=pathlib.Path); a.add_argument("--at", default=""); a.add_argument("--changes", action="store_true"); a.add_argument("--out", type=pathlib.Path, required=True); a.add_argument("--most", type=int, default=12)
    a = sub.add_parser("example"); a.add_argument("folder", type=pathlib.Path)
    try:
        o = ap.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "example":
            example(o.folder)
            print("%s written: an invented board" % (o.folder / "board.json"))
            return 0
        if o.job == "frames":
            if bool(o.at) == o.changes:
                raise Wrong("give either --at with times or --changes")
            return frames(o.video, o.out, [seconds(t) for t in o.at.split(",") if t.strip()], o.changes, o.most)
        b = load(o.board)
        found = check(b)
        for level, text in found:
            print("%-5s %s" % (level, text))
        stops = sum(l == "stop" for l, _ in found)
        print("%d pictures, %d notes, %d to put right, %d to look at" % (sum(bool(e.get("_pic")) for e in b["evidence"]), len(b["annotations"]), stops, len(found) - stops))
        if o.job == "check" or stops:
            if o.job != "check":
                print("nothing was written")
            return 1 if stops else 0
        if not o.out:
            raise Wrong("--out is missing")
        o.out.write_text(build(b) if o.job == "build" else json.dumps(plan(b), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("%s written, %d KB" % (o.out, o.out.stat().st_size // 1024))
        return 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError, Wrong) as err:
        print("cannot do this: %s" % (err if not isinstance(err, KeyError) else "field %s is missing" % err))
        return 2


if __name__ == "__main__":
    sys.exit(main())
