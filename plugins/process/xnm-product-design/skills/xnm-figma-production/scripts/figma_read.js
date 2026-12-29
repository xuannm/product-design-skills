// Reads the structure of screens in a Figma file and changes nothing. Run it with the tool that runs plugin code in a file
// (such as use_figma). Put the IDs of the frames, or of one page, into ROOTS. Save what comes back as JSON for figma_qa.py.
const ROOTS = ["0:1"];
const LIMIT = 900;
const rows = [];
let cut = 0;
const hex = c => "#" + ["r", "g", "b"].map(k => Math.round(c[k] * 255).toString(16).padStart(2, "0")).join("");
const has = (n, k) => k in n;
const short = v => Math.round(v * 10) / 10;
async function visit(n, parent, depth, inInstance) {
  if (rows.length >= LIMIT) { cut++; return; }
  const r = { id: n.id, name: n.name, type: n.type, parent, depth };
  if (has(n, "width")) r.box = n.absoluteBoundingBox ? [n.absoluteBoundingBox.x, n.absoluteBoundingBox.y, n.absoluteBoundingBox.width, n.absoluteBoundingBox.height].map(short) : [short(n.x), short(n.y), short(n.width), short(n.height)];
  if (has(n, "visible") && !n.visible) r.hidden = true;
  if (inInstance) r.inInstance = true;
  if (has(n, "layoutMode")) r.layout = n.layoutMode;
  if (has(n, "layoutPositioning") && n.layoutPositioning === "ABSOLUTE") r.absolute = true;
  if (has(n, "layoutSizingHorizontal")) r.sizing = [n.layoutSizingHorizontal, n.layoutSizingVertical];
  if (has(n, "constraints")) r.constraints = [n.constraints.horizontal, n.constraints.vertical];
  if (has(n, "clipsContent") && n.clipsContent) r.clips = true;
  if (n.detachedInfo) r.detached = true;
  if (has(n, "minWidth") && (n.minWidth || n.maxWidth)) r.least = [n.minWidth, n.maxWidth];
  if (n.type === "COMPONENT_SET") r.variants = n.children.length;
  if (has(n, "placeholder") && n.placeholder) r.placeholder = true;
  const bound = Object.keys(n.boundVariables || {});
  if (bound.length) r.bound = bound;
  for (const key of ["fills", "strokes"]) {
    if (!has(n, key) || !Array.isArray(n[key])) continue;
    const seen = n[key].filter(p => p.visible !== false);
    if (seen.some(p => p.type === "IMAGE")) r.image = true;
    const raw = seen.filter(p => p.type === "SOLID" && !(p.boundVariables && p.boundVariables.color)).map(p => hex(p.color));
    const style = key === "fills" ? n.fillStyleId : n.strokeStyleId;
    if (raw.length && !style) r[key === "fills" ? "rawFill" : "rawStroke"] = raw;
  }
  if (n.type === "TEXT") {
    r.text = n.characters.slice(0, 80);
    r.resize = n.textAutoResize;
    if (n.textTruncation === "ENDING") r.truncates = true;
    if (n.hasMissingFont) r.missingFont = true;
    if (typeof n.textStyleId === "string" && n.textStyleId) r.textStyle = true;
    if (typeof n.fontSize === "number") r.size = n.fontSize;
  }
  if (n.type === "INSTANCE") {
    const main = await n.getMainComponentAsync();
    r.main = main ? (main.parent && main.parent.type === "COMPONENT_SET" ? main.parent.name : main.name) : null;
    if (main && main.remote) r.library = true;
    if (n.overrides) r.overrides = n.overrides.length;
  }
  if (n.type === "COMPONENT_SET" || (n.type === "COMPONENT" && n.parent.type !== "COMPONENT_SET")) {
    r.description = (n.description || "").slice(0, 80);
    r.properties = Object.entries(n.componentPropertyDefinitions).map(([k, v]) => k.split("#")[0] + ":" + v.type);
  }
  if (has(n, "reactions") && n.reactions.length) {
    r.links = [];
    for (const x of n.reactions) for (const a of x.actions || (x.action ? [x.action] : [])) if (a && a.type === "NODE") r.links.push(a.destinationId && (await figma.getNodeByIdAsync(a.destinationId)) ? a.destinationId : "gone");
  }
  rows.push(r);
  // What lies inside an instance belongs to its component: one level is enough to see changed texts.
  if (has(n, "children") && !(inInstance && depth > 12)) for (const c of n.children) await visit(c, n.id, depth + 1, inInstance || n.type === "INSTANCE");
}
for (const id of ROOTS) {
  const root = await figma.getNodeByIdAsync(id);
  if (!root) return { error: "no node " + id };
  if (root.type === "PAGE") { await figma.setCurrentPageAsync(root); }
  await visit(root, null, 0, false);
}
const pages = figma.root.children.map(p => ({ id: p.id, name: p.name }));
return { reader: 1, pages, roots: ROOTS, cut, nodes: rows };
