// Takes the inventory of a baseline from a Figma file and changes nothing. Run it with the tool that runs plugin code in a file (such as use_figma).
// Put the IDs of pages, sections or frames into ROOTS, of one page for each run. Save what comes back as JSON, then:
//   python inventory_join.py inventory.json --baseline "<name>" part-1.json part-2.json
// One answer of such a tool holds about 64 000 bytes. If `next` is not empty, run it again with ROOTS = next.
// PICTURES: a number for the picture of each frame, so that a change shows that is only seen (a colour, an icon). It takes time: false for very many frames.
const ROOTS = ["0:1"];
const PICTURES = true;
const BYTES = 45000;
const size = r => { let b = 1; for (const c of JSON.stringify(r)) b += c.charCodeAt(0) < 128 ? 1 : c.length > 1 ? 4 : 3; return b; };
const mark = bytes => { let h = 0x811c9dc5; for (const b of bytes) h = Math.imul(h ^ b, 0x01000193) >>> 0; return h.toString(16).padStart(8, "0") + "-" + bytes.length; };
const screens = [], frames = [], next = [];
const gather = n => { if (n.type === "PAGE" || n.type === "SECTION") n.children.forEach(gather); else if (n.type === "FRAME" || n.type === "INSTANCE") screens.push(n); };
let page = null;
for (const id of ROOTS) {
  const n = await figma.getNodeByIdAsync(id);
  if (!n) return { error: "no node " + id };
  let p = n; while (p.type !== "PAGE") p = p.parent;
  if (page && page.id !== p.id) return { error: "one page for each run: " + id + " stands on " + p.name };
  if (!page) { page = p; await figma.setCurrentPageAsync(p); }
  gather(n);
}
// Figma itself makes a start called "Flow 2" of every frame that has a link out and none in. Such a frame may be one nobody can reach:
// a start is one that somebody named or, where nobody named any, the first.
const flows = page.flowStartingPoints || [], named = flows.filter(f => !/^Flow \d+$/.test(f.name));
const starts = new Set((named.length ? named : flows.slice(0, 1)).map(f => f.nodeId)), perhaps = new Set(flows.map(f => f.nodeId));
const home = async id => { let n = await figma.getNodeByIdAsync(id); while (n && n.parent && n.parent.type !== "PAGE" && n.parent.type !== "SECTION") n = n.parent; return n ? n.id : id; };
let used = 0;
for (const f of screens) {
  if (used > BYTES) { next.push(f.id); continue; }
  const r = { id: f.id, page: page.name, section: "", name: f.name, width: Math.round(f.width * 100) / 100, height: Math.round(f.height * 100) / 100, texts: {}, components: [], links: [] };
  for (let p = f.parent; p.type === "SECTION"; p = p.parent) r.section = r.section ? p.name + " / " + r.section : p.name;
  if (f.devStatus) r.status = f.devStatus.type;
  if (starts.has(f.id)) r.start = true; else if (perhaps.has(f.id)) r.maybe_start = true;
  const visit = async n => {
    if (n.visible === false) return;
    if (n.type === "TEXT") r.texts[n.id] = n.characters;
    if (n.type === "INSTANCE") {
      const m = await n.getMainComponentAsync();
      r.components.push(m ? (m.parent && m.parent.type === "COMPONENT_SET" ? m.parent.name + " (" + m.name + ")" : m.name) : "(component is gone)");
    }
    for (const x of n.reactions || []) for (const a of x.actions || (x.action ? [x.action] : [])) {
      if (a && a.type === "NODE" && a.destinationId) r.links.push(await home(a.destinationId));
      if (a && (a.type === "BACK" || a.type === "CLOSE")) r.back = true;
    }
    for (const c of n.children || []) await visit(c);
  };
  await visit(f);
  r.links = [...new Set(r.links)];
  if (PICTURES) try { r.image_hash = mark(await f.exportAsync({ format: "PNG" })); } catch (e) { r.image_note = "no picture: " + String(e).slice(0, 80); }
  const b = size(r);
  if (frames.length && used + b > BYTES) { used = BYTES + 1; next.push(f.id); continue; }
  used += b;
  frames.push(r);
}
return { frames, next };
