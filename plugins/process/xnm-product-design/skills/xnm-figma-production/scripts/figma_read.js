// Reads the structure of screens in a Figma file and changes nothing. Run it with the tool that runs plugin code in a file
// (such as use_figma). Put the IDs of the frames, or of one page, into ROOTS. Save what comes back as JSON for figma_qa.py.
// One answer of such a tool holds about 64 000 bytes. If `next` comes back, run it again with ROOTS = next, save the second answer in a
// second file and give all files to figma_qa.py together. `cut` is the number of parts that were left for the next run.
const ROOTS = ["0:1"];
const BYTES = 45000;
const rows = [], next = [];
let used = 0;
const hex = c => "#" + ["r", "g", "b"].map(k => Math.round(c[k] * 255).toString(16).padStart(2, "0")).join("");
const has = (n, k) => k in n;
const short = v => Math.round(v * 10) / 10;
const size = r => { let b = 1; for (const c of JSON.stringify(r)) b += c.charCodeAt(0) < 128 ? 1 : c.length > 1 ? 4 : 3; return b; };
const PADS = ["paddingLeft", "paddingTop", "paddingRight", "paddingBottom"];
const BY_HAND = ["fills", "strokes", "effects", "opacity", "cornerRadius", "strokeWeight", "itemSpacing", "fontSize", "fontName", "textStyleId", "fillStyleId", "strokeStyleId", "effectStyleId", ...PADS];
const where = n => n.absoluteBoundingBox ? [n.absoluteBoundingBox.x, n.absoluteBoundingBox.y, n.absoluteBoundingBox.width, n.absoluteBoundingBox.height].map(short) : [short(n.x), short(n.y), short(n.width), short(n.height)];
// How far a text reaches out of the first frame above it that cuts. The box is asked, not the drawn area: Figma gives the drawn area as already cut.
function outside(n) {
  const a = n.absoluteBoundingBox;
  for (let p = n.parent; a && p && p.type !== "PAGE" && p.type !== "SECTION"; p = p.parent) {
    const b = p.absoluteBoundingBox;
    if (!p.clipsContent || !b) continue;
    const screen = p.parent.type === "PAGE" || p.parent.type === "SECTION", way = p.overflowDirection || "NONE";
    const x = way === "HORIZONTAL" || way === "BOTH" ? 0 : Math.max(b.x - a.x, a.x + a.width - b.x - b.width);
    const y = screen || way === "VERTICAL" || way === "BOTH" ? 0 : Math.max(b.y - a.y, a.y + a.height - b.y - b.height);
    if (Math.max(x, y) > 1) return [short(Math.max(x, y)), p.name];
    if (way !== "NONE") return null;
  }
  return null;
}
const shown = n => { for (let p = n; p && p.type !== "PAGE"; p = p.parent) if (p.visible === false) return false; return true; };
function words(n, r) {
  r.text = n.characters.slice(0, 80);
  r.resize = n.textAutoResize;
  if (n.textTruncation === "ENDING") r.truncates = true;
  if (n.hasMissingFont) r.missingFont = true;
  // One text can hold several styles: then the text itself answers with "mixed", and its parts are asked.
  const parts = n.characters ? n.getStyledTextSegments(["textStyleId", "fills", "fillStyleId", "fontSize"]) : [];
  if (parts.length ? parts.every(p => p.textStyleId) : typeof n.textStyleId === "string" && n.textStyleId) r.textStyle = true;
  if (typeof n.fontSize === "number") r.size = n.fontSize; else if (parts.length) r.size = Math.min(...parts.map(p => p.fontSize));
  if (!Array.isArray(n.fills)) {
    const raw = parts.filter(p => !p.fillStyleId).flatMap(p => p.fills).filter(p => p.visible !== false && p.type === "SOLID" && !(p.boundVariables && p.boundVariables.color)).map(p => hex(p.color));
    if (raw.length) r.rawFill = [...new Set(raw)];
  }
  const out = shown(n) ? outside(n) : null, ink = n.absoluteRenderBounds, box = n.absoluteBoundingBox;
  if (out) r.outside = out;
  if (n.textAutoResize === "NONE" && ink && box && ink.y + ink.height > box.y + box.height + 2) r.spills = short(ink.y + ink.height - box.y - box.height);
}
async function links(n) {
  const to = [];
  for (const x of n.reactions || []) for (const a of x.actions || (x.action ? [x.action] : [])) if (a && a.type === "NODE") to.push(a.destinationId && (await figma.getNodeByIdAsync(a.destinationId)) ? a.destinationId : "gone");
  return to;
}
async function row(n, parent, inInstance) {
  const r = { id: n.id, name: n.name, type: n.type, parent };
  if (has(n, "width")) r.box = where(n);
  if (has(n, "visible") && !n.visible) r.hidden = true;
  if (inInstance) r.inInstance = true;
  if (has(n, "layoutMode")) r.layout = n.layoutMode;
  if (has(n, "layoutPositioning") && n.layoutPositioning === "ABSOLUTE") r.absolute = true;
  if (has(n, "layoutSizingHorizontal") && (n.layoutSizingHorizontal !== "FIXED" || n.layoutSizingVertical !== "FIXED")) r.sizing = [n.layoutSizingHorizontal, n.layoutSizingVertical];
  if (has(n, "constraints") && (n.constraints.horizontal !== "MIN" || n.constraints.vertical !== "MIN")) r.constraints = [n.constraints.horizontal, n.constraints.vertical];
  if (has(n, "clipsContent") && n.clipsContent) r.clips = true;
  if (has(n, "overflowDirection") && n.overflowDirection !== "NONE") r.scrolls = n.overflowDirection;
  if (n.detachedInfo) r.detached = true;
  if (has(n, "minWidth") && (n.minWidth || n.maxWidth)) r.least = [n.minWidth, n.maxWidth];
  if (n.type === "COMPONENT_SET") r.variants = n.children.length;
  if (has(n, "placeholder") && n.placeholder) r.placeholder = true;
  const bound = Object.keys(n.boundVariables || {}), pads = PADS.every(p => bound.includes(p));
  if (bound.length) r.bound = pads ? bound.filter(b => !PADS.includes(b)).concat("padding") : bound;
  for (const key of ["fills", "strokes"]) {
    if (!has(n, key) || !Array.isArray(n[key])) continue;
    const seen = n[key].filter(p => p.visible !== false);
    if (seen.some(p => p.type === "IMAGE")) r.image = true;
    const raw = seen.filter(p => p.type === "SOLID" && !(p.boundVariables && p.boundVariables.color)).map(p => hex(p.color));
    const style = key === "fills" ? n.fillStyleId : n.strokeStyleId;
    if (raw.length && !style) r[key === "fills" ? "rawFill" : "rawStroke"] = raw;
  }
  if (n.type === "TEXT") words(n, r);
  if (n.type === "INSTANCE") {
    const main = await n.getMainComponentAsync();
    r.main = main ? (main.parent && main.parent.type === "COMPONENT_SET" ? main.parent.name : main.name) : null;
    if (main && main.parent && main.parent.type === "COMPONENT_SET") r.variant = main.name;
    if (main && main.remote) r.library = true;
    // A text set as a property is no override; a link or a width is one. Only looks that were changed by hand are told.
    const hand = [...new Set((n.overrides || []).flatMap(o => o.overriddenFields).filter(f => BY_HAND.includes(f)))];
    if (hand.length) r.byHand = hand;
  }
  if (n.type === "COMPONENT_SET" || (n.type === "COMPONENT" && n.parent.type !== "COMPONENT_SET")) {
    r.description = (n.description || "").slice(0, 80);
    r.properties = Object.entries(n.componentPropertyDefinitions).map(([k, v]) => k.split("#")[0] + ":" + v.type);
  }
  const to = await links(n);
  if (to.length) r.links = to;
  return r;
}
// What lies inside an instance belongs to its component. Its texts are kept on the instance, and only layers with a fault or a link get a row.
async function inner(n, holder, out) {
  for (const c of n.children || []) {
    if (!c.visible) continue;
    if (c.type === "TEXT") holder.words.push(c.characters.slice(0, 80));
    const r = await row(c, holder.id, true);
    if (r.missingFont || r.placeholder || r.outside || r.spills || r.links || r.main === null) out.push(r);
    await inner(c, holder, out);
  }
}
const stack = [];
for (const x of [...ROOTS].reverse()) {
  const [id, parent] = Array.isArray(x) ? x : [x, null];
  const n = await figma.getNodeByIdAsync(id);
  if (!n) return { error: "no node " + id };
  stack.push([n, parent]);
}
let page = stack[0][0];
while (page.type !== "PAGE") page = page.parent;
await figma.setCurrentPageAsync(page);
while (stack.length) {
  const [n, parent] = stack.pop();
  const r = await row(n, parent, false), more = [];
  if (n.type === "INSTANCE") { r.words = []; await inner(n, r, more); if (!r.words.length) delete r.words; }
  const b = [r, ...more].reduce((s, x) => s + size(x), 0);
  if (rows.length && used + b > BYTES) { stack.push([n, parent]); break; }
  used += b;
  rows.push(r, ...more);
  if (n.type !== "INSTANCE" && has(n, "children")) for (const c of [...n.children].reverse()) stack.push([c, n.id]);
}
for (const [n, parent] of stack.reverse()) next.push(parent ? [n.id, parent] : n.id);
const answer = { reader: 2, pages: figma.root.children.map(p => ({ id: p.id, name: p.name })), roots: ROOTS, cut: next.length, nodes: rows };
if (next.length) answer.next = next;
return answer;
