// Reads how the parts and variables of a system are used in a Figma file, and changes nothing. Run it with the tool that runs plugin code in a
// file (such as use_figma), one page at a time: the ID of the page, or of frames of one page, goes into ROOTS. Save what comes back as JSON for
// system_map.py. One answer of such a tool holds about 64 000 bytes. If `next` is not empty, run it again with ROOTS = next, save the answer in
// another file and give all files to system_map.py together. What lies inside an instance belongs to its component; only what was changed there is told.
const ROOTS = ["0:1"];
const BYTES = 45000;
const uses = {}, hand = {}, binds = {}, shapes = {}, tokens = {}, parts = {}, detached = [], next = [], label = {};
let used = 0;
const has = (n, k) => k in n;
const size = r => { let b = 1; for (const c of JSON.stringify(r)) b += c.charCodeAt(0) < 128 ? 1 : c.length > 1 ? 4 : 3; return b; };
const hex = c => "#" + ["r", "g", "b"].map(k => Math.round(c[k] * 255).toString(16).padStart(2, "0")).join("");
function count(store, row, id) {
  const key = JSON.stringify(row);
  if (!store[key]) { store[key] = Object.assign({}, row, { n: 0, at: [] }); used += size(store[key]) + 30; }
  store[key].n++;
  if (store[key].at.length < 5) { store[key].at.push(id); used += id.length + 3; }
}
async function token(id, depth) {
  const v = await figma.variables.getVariableByIdAsync(id);
  if (!v) return "gone";
  if (label[id]) return label[id];
  const c = await figma.variables.getVariableCollectionByIdAsync(v.variableCollectionId), values = {};
  // Two variables of different collections can have one name: the second one carries its collection.
  const name = label[id] = tokens[v.name] ? v.name + " (" + (c ? c.name : id) + ")" : v.name;
  const t = tokens[name] = { collection: c ? c.name : "", values };
  if (v.description) t.description = v.description.slice(0, 100);
  for (const [m, x] of Object.entries(v.valuesByMode)) {
    const mode = c && c.modes.find(k => k.modeId === m), mine = mode ? mode.name : m;
    if (x && x.type === "VARIABLE_ALIAS") values[mine] = "{" + (depth < 6 ? await token(x.id, depth + 1) : "deeper") + "}";
    else values[mine] = x && typeof x === "object" ? hex(x) + (x.a < 1 ? Math.round(x.a * 255).toString(16).padStart(2, "0") : "") : x;
  }
  used += size(t) + name.length + 4;
  return name;
}
const DRAWN = ["VECTOR", "BOOLEAN_OPERATION", "STAR", "POLYGON"];
async function paints(n, key) {
  if (!has(n, key) || !Array.isArray(n[key])) return [];
  const out = [];
  for (const p of n[key]) {
    if (p.visible === false || p.type !== "SOLID") continue;
    const b = p.boundVariables && p.boundVariables.color;
    out.push(b ? { token: await token(b.id, 0) } : { raw: hex(p.color) });
  }
  return out;
}
const thin = n => has(n, "width") && Math.min(n.width, n.height) <= 2;
const place = (n, key) => n.type === "TEXT" ? "text" : DRAWN.includes(n.type) ? "icon" : key === "strokes" || n.type === "LINE" || thin(n) ? "border" : "ground";
// How a frame is built: T text, P picture, G drawing, <Name> an instance, H row, V column, F free. Equal neighbours count once.
async function build(n, deep) {
  if (n.type === "TEXT") return "T";
  if (n.type === "INSTANCE") return "<" + (await nameOf(n)).part + ">";
  if (DRAWN.includes(n.type) || n.type === "LINE") return "G";
  if (Array.isArray(n.fills) && n.fills.some(p => p.type === "IMAGE" && p.visible !== false)) return "P";
  if (!has(n, "children")) return "B";
  if (deep > 4) return "...";
  const list = [];
  for (const c of n.children) if (c.visible) { const s = await build(c, deep + 1); if (list[list.length - 1] !== s) list.push(s); }
  return (n.layoutMode === "HORIZONTAL" ? "H" : n.layoutMode === "VERTICAL" ? "V" : "F") + "(" + list.join(" ") + ")";
}
const telling = s => s.length < 300 && (s.match(/T|P|G|<[^>]*>/g) || []).length >= 3 && /T|</.test(s);
const known = {};
async function nameOf(n) {
  if (known[n.id]) return known[n.id];
  const m = await n.getMainComponentAsync(), set = m && m.parent && m.parent.type === "COMPONENT_SET";
  return known[n.id] = m ? { part: set ? m.parent.name : m.name, variant: set ? m.name : "", library: !!m.remote } : { part: "gone", variant: "", library: false };
}
const FIELDS = ["fills", "strokes", "effects", "opacity", "cornerRadius", "strokeWeight", "itemSpacing", "paddingLeft", "paddingTop", "paddingRight", "paddingBottom", "fontSize", "fontName", "textStyleId", "fillStyleId", "strokeStyleId", "effectStyleId", "width", "height", "minWidth", "maxWidth", "visible"];
async function changed(n, me, owner) {
  const seen = new Set();
  for (const o of n.overrides || []) {
    const c = o.id === n.id ? n : await figma.getNodeByIdAsync(o.id);
    if (!c) continue;
    for (const f of o.overriddenFields) {
      // The size of the instance itself is how it is placed, not a change of the part.
      if (!FIELDS.includes(f) || (c === n && (f === "width" || f === "height"))) continue;
      const p = f === "fills" || f === "strokes" ? (await paints(c, f))[0] : null;
      const to = p ? p.token || p.raw : typeof c[f] === "number" || typeof c[f] === "boolean" ? String(c[f]) : "";
      const layer = c === n ? "" : c.type === "TEXT" ? "text" : c.name, key = [layer, f, to].join("|");
      if (seen.has(key)) continue;
      seen.add(key);
      count(hand, { part: me.part, layer, field: f, to, owner }, n.id);
    }
  }
}
async function define(n) {
  const set = n.type === "COMPONENT_SET", first = set ? n.defaultVariant || n.children[0] : n;
  const p = { id: n.id, build: first ? await build(first, 0) : "", variants: set ? n.children.map(c => c.name) : [], description: (n.description || "").slice(0, 120) };
  p.properties = Object.entries(n.componentPropertyDefinitions || {}).map(([k, v]) => k.split("#")[0] + ":" + v.type);
  used += size(p) + n.name.length + 4;
  (parts[n.name] = parts[n.name] || []).push(p);
}
const stack = [];
for (const r of [...ROOTS].reverse()) {
  const [id, owner, variant, ground, inside] = Array.isArray(r) ? r : [r, "", "", "", ""], n = await figma.getNodeByIdAsync(id);
  if (!n) return { error: "no node " + id };
  stack.push([n, owner, variant, ground, inside]);
}
let page = stack[0][0];
while (page.type !== "PAGE") page = page.parent;
await figma.setCurrentPageAsync(page);
while (stack.length) {
  const [n, from, was, under, inside] = stack.pop();
  if (used > BYTES) { next.push([n.id, from, was, under, inside], ...stack.reverse().map(([m, ...rest]) => [m.id, ...rest])); break; }
  let owner = from, variant = was, ground = under, shape = inside;
  if (has(n, "visible") && !n.visible) continue;
  if (n.type === "COMPONENT_SET") { await define(n); owner = "part:" + n.name; }
  else if (n.type === "COMPONENT") { if (n.parent.type === "COMPONENT_SET") { variant = n.name; owner = "part:" + n.parent.name; } else { await define(n); owner = "part:" + n.name; variant = ""; } }
  else if (!owner && n.type !== "PAGE" && n.type !== "SECTION") owner = "screen:" + n.name + "#" + n.id;
  if (n.type === "INSTANCE") {
    const me = await nameOf(n);
    count(uses, { part: me.part, variant: me.variant, library: me.library, owner }, n.id);
    await changed(n, me, owner);
    continue;
  }
  if (n.detachedInfo) { const d = { id: n.id, name: n.name, owner, from: n.detachedInfo.componentKey || n.detachedInfo.componentId || "" }; detached.push(d); used += size(d); }
  if (owner && n.type !== "COMPONENT_SET") {
    for (const key of ["fills", "strokes"]) for (const p of await paints(n, key)) {
      const on = place(n, key);
      if (p.token) count(binds, on === "text" || on === "icon" ? { token: p.token, on, ground, owner, variant } : { token: p.token, on, owner, variant }, n.id);
      if (key === "fills" && on === "ground") ground = p.token || p.raw;
    }
    for (const [f, b] of Object.entries(n.boundVariables || {})) {
      const on = /Radius/.test(f) ? "radius" : /padding|Spacing/.test(f) ? "space" : /[wW]idth|[hH]eight/.test(f) && f !== "lineHeight" ? "size" : "";
      if (on && b && b.id) count(binds, { token: await token(b.id, 0), on, owner, variant }, n.id);
    }
  }
  if (n.type === "FRAME" && n.parent.type !== "PAGE" && n.parent.type !== "SECTION" && owner.startsWith("screen:")) {
    const s = await build(n, 0);
    if (telling(s)) { count(shapes, { build: s, owner, inside: shape }, n.id); shape = s; }
  }
  if (has(n, "children")) for (const c of [...n.children].reverse()) stack.push([c, owner, variant, ground, shape]);
}
return { reader: "system-map-1", roots: ROOTS.map(r => Array.isArray(r) ? r[0] : r), file: figma.root.name, page: page.name, pages: figma.root.children.map(p => p.name), next, parts, uses: Object.values(uses), hand: Object.values(hand), binds: Object.values(binds), shapes: Object.values(shapes), detached, tokens };
