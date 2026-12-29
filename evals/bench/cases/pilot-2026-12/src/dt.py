import json, copy, csv, io, colorsys
from ui import cr, crs, write_case, ROOT
STEPS = {50: 1.06, 100: 1.16, 200: 1.38, 300: 1.8, 400: 2.65, 500: 3.65, 600: 5.0, 700: 7.2, 800: 10.2, 900: 14}


def ramp(h, s, steps=STEPS):
    out = {}
    for k, target in steps.items():
        lo, hi = 0.0, 1.0
        for _ in range(40):
            m = (lo + hi) / 2
            c = colorsys.hls_to_rgb(h / 360, m, s); hx = "#%02X%02X%02X" % tuple(round(v * 255) for v in c)
            if cr(hx, "#FFFFFF") > target: lo = m
            else: hi = m
        out[str(k)] = hx
    return out


def col(h, alpha=None):
    v = {"colorSpace": "srgb", "components": [round(int(h[i:i + 2], 16) / 255, 4) for i in (1, 3, 5)]}
    if alpha is not None: v["alpha"] = alpha
    v["hex"] = h
    return v


dim = lambda n, u="px": {"value": n, "unit": u}
T = lambda v, d=None: {"$value": v, **({"$description": d} if d else {})}


def core(name, brand, sat, neutral=(215, .10)):
    c = {"$description": f"{name} core tokens. Core colours are never used directly in components."}
    n = ramp(*neutral, {**STEPS, 950: 17.2}); n = {"0": "#FFFFFF", **n}
    c["color"] = {"$type": "color", "neutral": {k: T(col(v)) for k, v in n.items()}}
    for nm, (h, s) in {"brand": (brand, sat), "blue": (214, .75), "green": (150, .6), "amber": (36, .85), "red": (4, .68)}.items():
        c["color"][nm] = {k: T(col(v)) for k, v in ramp(h, s).items()}
    c["space"] = {"$type": "dimension", **{str(i): T(dim(v)) for i, v in enumerate([0, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64])}}
    c["radius"] = {"$type": "dimension", **{k: T(dim(v)) for k, v in dict(none=0, sm=4, md=8, lg=12, full=999).items()}}
    c["border-width"] = {"$type": "dimension", **{k: T(dim(v)) for k, v in dict(thin=1, thick=2, focus=3).items()}}
    c["size"] = {"$type": "dimension", "icon": {k: T(dim(v)) for k, v in dict(sm=16, md=20, lg=24).items()}, "control": {k: T(dim(v)) for k, v in dict(sm=36, md=44, lg=52).items()}}
    c["font"] = {"family": {"$type": "fontFamily", "body": T(["Inter", "Arial", "sans-serif"]), "code": T(["Fira Mono", "monospace"])},
                 "weight": {"$type": "fontWeight", **{k: T(v) for k, v in dict(regular=400, medium=500, semibold=600, bold=700).items()}},
                 "size": {"$type": "dimension", **{k: T(dim(v)) for k, v in dict(xs=12, sm=14, md=16, lg=18, xl=20, xxl=24, display=32).items()}},
                 "line-height": {"$type": "number", **{k: T(v) for k, v in dict(tight=1.2, snug=1.35, normal=1.5).items()}}}
    c["typography"] = {"$type": "typography", **{k: T({"fontFamily": "{font.family.body}", "fontSize": "{font.size.%s}" % s, "fontWeight": "{font.weight.%s}" % w, "lineHeight": "{font.line-height.%s}" % l, "letterSpacing": dim(0)})
                       for k, (s, w, l) in dict(display=("display", "bold", "tight"), heading=("xxl", "bold", "tight"), title=("lg", "semibold", "snug"), body=("md", "regular", "normal"), label=("sm", "medium", "snug"), caption=("xs", "regular", "normal")).items()}}
    c["duration"] = {"$type": "duration", **{k: T(dim(v, "ms")) for k, v in dict(none=0, fast=120, normal=200, slow=320).items()}}
    c["easing"] = {"$type": "cubicBezier", "standard": T([0.2, 0, 0, 1]), "exit": T([0.4, 0, 1, 1])}
    sh = lambda y, b, a: T({"color": col(n["900"], a), "offsetX": dim(0), "offsetY": dim(y), "blur": dim(b), "spread": dim(0)})
    c["shadow"] = {"$type": "shadow", "low": sh(1, 3, .16), "medium": sh(4, 12, .18), "high": sh(12, 32, .24)}
    return c


A = lambda p: T("{color.%s}" % p)
SEM = {  # name: (light, dark)
    "surface.default": ("neutral.0", "neutral.900"), "surface.raised": ("neutral.0", "neutral.800"), "surface.sunken": ("neutral.50", "neutral.950"), "surface.inverse": ("neutral.900", "neutral.50"),
    "text.default": ("neutral.900", "neutral.50"), "text.muted": ("neutral.600", "neutral.300"), "text.disabled": ("neutral.400", "neutral.500"), "text.link": ("brand.600", "brand.300"), "text.on-action": ("neutral.0", "neutral.0"), "text.on-danger": ("neutral.0", "neutral.0"), "text.inverse": ("neutral.0", "neutral.900"),
    "border.subtle": ("neutral.200", "neutral.700"), "border.default": ("neutral.300", "neutral.600"), "border.strong": ("neutral.500", "neutral.400"), "border.focus": ("blue.600", "blue.300"),
    "action.primary.default": ("brand.600", "brand.600"), "action.primary.hover": ("brand.700", "brand.700"), "action.primary.pressed": ("brand.800", "brand.800"), "action.primary.disabled": ("neutral.200", "neutral.700"),
    "action.secondary.default": ("neutral.0", "neutral.800"), "action.secondary.hover": ("neutral.100", "neutral.700"), "action.secondary.pressed": ("neutral.200", "neutral.600"),
    "action.danger.default": ("red.600", "red.600"), "action.danger.hover": ("red.700", "red.700"),
}
for st, h in dict(info="blue", success="green", warning="amber", danger="red").items():
    SEM[f"status.{st}.bg"] = (f"{h}.50", f"{h}.900"); SEM[f"status.{st}.text"] = (f"{h}.700", f"{h}.200"); SEM[f"status.{st}.border"] = (f"{h}.600", f"{h}.400")


def setp(d, path, v):
    *p, l = path.split(".")
    for k in p: d = d.setdefault(k, {})
    d[l] = v


def getp(d, path):
    for k in path.split("."): d = d[k]
    return d


def themes(name):
    out = []
    for i, m in enumerate(["light", "dark"]):
        t = {"$description": f"{name} {m} theme. Same names in both themes.", "color": {"$type": "color"}}
        for k, v in SEM.items(): setp(t, "color." + k, A(v[i]))
        t["shape"] = {"$type": "dimension", "control-radius": T("{radius.md}"), "card-radius": T("{radius.lg}"), "chip-radius": T("{radius.full}")}
        out.append(t)
    return out


COMP = [r.split(",") for r in """Button primary,background,default,color.action.primary.default,color.surface.default
Button primary,label,default,color.text.on-action,color.action.primary.default
Button primary,background,hover,color.action.primary.hover,color.surface.default
Button primary,label,hover,color.text.on-action,color.action.primary.hover
Button primary,label,pressed,color.text.on-action,color.action.primary.pressed
Button primary,background,disabled,color.action.primary.disabled,color.surface.default
Button primary,label,disabled,color.text.disabled,color.action.primary.disabled
Button primary,corner,all,shape.control-radius,
Button primary,height,all,size.control.md,
Button secondary,label,default,color.text.default,color.action.secondary.default
Button secondary,label,hover,color.text.default,color.action.secondary.hover
Button secondary,border,default,color.border.strong,color.surface.default
Button danger,label,default,color.text.on-danger,color.action.danger.default
Button danger,label,hover,color.text.on-danger,color.action.danger.hover
All controls,focus ring,focus,color.border.focus,color.surface.default
All controls,focus ring width,focus,border-width.focus,
Text field,value,default,color.text.default,color.surface.default
Text field,hint,default,color.text.muted,color.surface.default
Text field,border,default,color.border.strong,color.surface.default
Text field,border,error,color.status.danger.border,color.surface.default
Text field,message,error,color.status.danger.text,color.status.danger.bg
Text field,padding inline,all,space.3,
Card,background,default,color.surface.raised,color.surface.sunken
Card,title,default,color.text.default,color.surface.raised
Card,meta text,default,color.text.muted,color.surface.raised
Card,divider,default,color.border.subtle,color.surface.raised
Card,corner,all,shape.card-radius,
Card,padding,all,space.6,
Card,shadow,all,shadow.low,
Link,label,default,color.text.link,color.surface.default
Banner info,text,default,color.status.info.text,color.status.info.bg
Banner success,text,default,color.status.success.text,color.status.success.bg
Banner warning,text,default,color.status.warning.text,color.status.warning.bg
Banner danger,text,default,color.status.danger.text,color.status.danger.bg
Banner danger,border,default,color.status.danger.border,color.surface.default
Chip,label,default,color.text.default,color.surface.sunken
Chip,corner,all,shape.chip-radius,
Tooltip,text,default,color.text.inverse,color.surface.inverse
Sheet,background,default,color.surface.raised,color.surface.default
Sheet,shadow,all,shadow.high,
Sheet,opening,all,duration.normal,
Table,header text,default,color.text.muted,color.surface.sunken
Table,row line,default,color.border.subtle,color.surface.default
Table,cell padding,all,space.4,""".split("\n")]


def walk(d, pre="", ty=None):
    ty = d.get("$type", ty)
    if "$value" in d: yield pre, d, ty; return
    for k, v in d.items():
        if not k.startswith("$") and isinstance(v, dict): yield from walk(v, f"{pre}.{k}".strip("."), ty)


def check(co, themes_, comp, quiet=False):
    """independent check of what is really in the files"""
    P = []; res = {}
    names = [{p for p, _, _ in walk(t)} for t in themes_]
    for a, b, m in ((0, 1, "dark"), (1, 0, "light")):
        for p in sorted(names[a] - names[b]): P.append(("missing", m, p))
    for i, m in enumerate(["light", "dark"]):
        tab = {p: (d, ty) for t in (co, themes_[i]) for p, d, ty in walk(t)}

        def r(p, seen=()):
            if p in seen: return ("CIRCLE", " > ".join(seen + (p,)))
            if p not in tab: return ("BROKEN", p)
            v, ty = tab[p][0]["$value"], tab[p][1]
            if isinstance(v, str) and v.startswith("{"):
                q = v[1:-1]
                if q in tab and tab[q][1] != ty: P.append(("type", m, p, ty, q, tab[q][1]))
                return r(q, seen + (p,))
            return (ty, v)
        for p in tab:
            x = r(p)
            if x[0] in ("CIRCLE", "BROKEN"): P.append((x[0], m, p, x[1]))
            if x[0] == "color" and isinstance(x[1], dict):
                hx = "#%02X%02X%02X" % tuple(round(c * 255) for c in x[1]["components"])
                if hx != x[1]["hex"]: P.append(("hex", m, p, hx, x[1]["hex"]))
                res[m, p] = x[1]["hex"]
            if x[0] == "dimension" and not isinstance(x[1], dict): P.append(("format", m, p, x[1]))
        for row in comp:
            c, part, st, tok, on = row[:5]
            for q in (tok, on):
                if q and q not in tab: P.append(("component token missing", m, c, part, q))
                if q in {p for p, _, _ in walk(co)} and q.startswith("color"): P.append(("core used", m, c, part, q))
            if on and (m, tok) in res and (m, on) in res:
                v = cr(res[m, tok], res[m, on]); txt = part in ("label", "value", "hint", "message", "title", "meta text", "text", "header text")
                need = 4.5 if txt else 3 if part in ("border", "focus ring") else 0
                if v < need: P.append(("contrast", m, c, part, st, tok, res[m, tok], on, res[m, on], round(v, 2)))
    P = sorted(set(map(lambda x: tuple(map(str, x)), P)))
    if not quiet:
        for p in P: print("   ", p)
    return P, res


def files(co, li, da, comp, extra=None):
    J = lambda x: json.dumps(x, ensure_ascii=False, indent=2) + "\n"
    b = io.StringIO(); w = csv.writer(b, lineterminator="\n"); w.writerow(["component", "part", "state", "token", "sits_on"])
    w.writerows([(r + [""] * 5)[:5] for r in comp])
    return {"tokens.core.json": J(co), "theme.light.json": J(li), "theme.dark.json": J(da), "components.csv": b.getvalue(), **(extra or {})}


if __name__ == "__main__":
    c = core("X", 165, .55); l, d = themes("X")
    print({k: len(list(walk(x))) for k, x in dict(core=c, light=l, dark=d).items()}); check(c, (l, d), COMP)
