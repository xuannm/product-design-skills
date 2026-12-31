// Builds a swimlane diagram in a Figma design file as layers that can be edited: steps are instances of components, colours are variables, texts are text.
// swimlane.py puts the drawing in place of MODEL; run the result with a tool that runs code in the file and may write.
// Adds one new frame beside what is there, and the parts it needs; changes nothing else. Lines are drawn: they do not follow a step that is moved.
const M = /*MODEL*/null, HEX = M.colors, SET = 'Process diagram';
if (figma.editorType !== 'figma') throw new Error('This code is for a design file, not for a board or slides. Nothing was changed.');
const have = (await figma.listAvailableFontsAsync()).filter(f => f.fontName.family === M.font).map(f => f.fontName.style), pick = (...s) => s.find(x => have.includes(x));
const R = pick('Regular', 'Book', 'Roman'), B = pick('Semi Bold', 'SemiBold', 'Bold', 'Medium');
if (!R || !B) throw new Error('The font ' + M.font + ' is not here in regular and bold. Name another in "font". Nothing was changed.');
const reg = {family: M.font, style: R}, bold = {family: M.font, style: B}; await figma.loadFontAsync(reg); await figma.loadFontAsync(bold);
const cols = await figma.variables.getLocalVariableCollectionsAsync(), V = {}, made = [], over = [], name = {};
let col = cols.find(c => c.name === SET); if (!col) col = figma.variables.createVariableCollection(SET);
for (const id of col.variableIds) { const v = await figma.variables.getVariableByIdAsync(id); V[v.name] = v; }
for (const k in HEX) if (!V[k]) { V[k] = figma.variables.createVariable(k, col, 'COLOR'); V[k].scopes = ['ALL_FILLS', 'STROKE_COLOR']; V[k].setValueForMode(col.modes[0].modeId, figma.util.rgb(HEX[k])); }
const C = k => figma.variables.setBoundVariableForPaint({type: 'SOLID', color: figma.util.rgb(HEX[k])}, 'color', V[k]);
const right = figma.currentPage.children.reduce((m, n) => Math.max(m, n.x + n.width), -120) + 120;
const box = (p, title, b, fill, line) => { const f = figma.createFrame(); f.name = title; f.resize(b[2], b[3]); p.appendChild(f); f.x = b[0]; f.y = b[1]; f.fills = fill ? [C(fill)] : []; f.clipsContent = false; if (line) { f.strokes = [C(line)]; f.strokeWeight = 1; } return f; };
const T = (p, s, size, font, c, x, y) => { const t = figma.createText(); t.fontName = font; t.fontSize = size; t.characters = s; t.fills = [C(c)]; t.name = s.slice(0, 40); p.appendChild(t); t.x = x; t.y = y; return t; };
const middle = f => { f.layoutMode = 'VERTICAL'; f.primaryAxisSizingMode = f.counterAxisSizingMode = 'FIXED'; f.primaryAxisAlignItems = f.counterAxisAlignItems = 'CENTER'; };
const words = (f, s, size, c, w) => { const t = T(f, s, size, bold, c, 0, 0); t.textAlignHorizontal = 'CENTER'; t.lineHeight = {unit: 'PERCENT', value: 130}; t.textAutoResize = 'HEIGHT'; t.resize(w, t.height); return t; };

// one component for each kind of shape on this page; a later diagram on the page takes the same ones
let shelf = figma.currentPage.children.find(n => n.type === 'FRAME' && n.name === SET + ' parts'); const PART = {};
if (shelf) for (const c of shelf.children) if (c.type === 'COMPONENT') PART[c.name] = c;
function part(n) {
  const [, , w, h] = n.box, bar = n.kind === 'fork' || n.kind === 'join', diamond = n.type === 'decision', failed = n.kind === 'failure', plain = !n.number && !bar && n.kind !== 'start' && n.kind !== 'end';
  const title = bar ? (w > h ? 'Bar' : 'Bar upright') : (failed && diamond ? 'Failure decision' : n.kind[0].toUpperCase() + n.kind.slice(1)) + (plain ? ' without number' : ''); if (PART[title]) return PART[title];
  if (!shelf) { shelf = figma.createAutoLayout('VERTICAL'); shelf.name = SET + ' parts'; shelf.itemSpacing = 16; shelf.paddingTop = shelf.paddingBottom = shelf.paddingLeft = shelf.paddingRight = 24; shelf.cornerRadius = 12; shelf.fills = [C('paper')]; figma.currentPage.appendChild(shelf); shelf.x = right + M.width + 80; shelf.y = 0; }
  const c = figma.createComponent(); c.name = title; c.resize(w, h); shelf.appendChild(c); PART[title] = c; c.fills = []; c.clipsContent = false;
  if (bar) { c.fills = [C('ink')]; c.cornerRadius = 3; return c; }
  if (n.kind === 'start' || n.kind === 'end') { const ring = (d, fill, line) => { const e = figma.createEllipse(); e.resize(d, d); e.fills = [C(fill)]; if (line) { e.strokes = [C('ink')]; e.strokeWeight = 1.6; } c.appendChild(e); e.x = e.y = (w - d) / 2; e.name = line ? 'Ring' : 'Dot'; }; if (n.kind === 'start') ring(20, 'ink'); else { ring(22, 'paper', true); ring(12, 'ink'); } return c; }
  let on = c; middle(c);
  if (diamond) { on = figma.createVector(); on.name = 'Diamond'; on.vectorPaths = [{windingRule: 'NONZERO', data: `M 0 ${h / 2} L ${w / 2} 0 L ${w} ${h / 2} L ${w / 2} ${h} Z`}]; c.appendChild(on); on.layoutPositioning = 'ABSOLUTE'; on.x = on.y = 0; on.strokeJoin = 'ROUND'; } else c.cornerRadius = n.kind === 'object' ? 3 : 10;
  on.fills = [C(n.kind)]; on.strokes = [C(n.kind + 'line')]; on.strokeWeight = 1.5; if (failed) on.dashPattern = [5, 3];
  const own = (t, k) => { t.name = k; t.componentPropertyReferences = {characters: c.addComponentProperty(k, 'TEXT', k === 'Number' ? '1' : k)}; };
  own(words(c, 'Label', diamond ? 12 : 13, n.kind + 'ink', diamond ? 104 : w - 40), 'Label');
  if (!plain) { const t = T(c, '1', 11, bold, n.kind + 'ink', 0, 0); t.layoutPositioning = 'ABSOLUTE'; t.x = diamond ? 30 : 9; t.y = diamond ? 3 : 4; own(t, 'Number'); }
  return c;
}

// an event or a gateway of BPMN, drawn as layers of one frame
const sign = (p, s, title) => {
  const pts = [...s.circles.flatMap(c => [[c[0] - c[2], c[1] - c[2]], [c[0] + c[2], c[1] + c[2]]]), ...s.shapes.flatMap(q => q[0])], x0 = Math.min(...pts.map(q => q[0])), y0 = Math.min(...pts.map(q => q[1])), ink = s.red ? 'failureline' : 'ink';
  const f = box(p, title, [x0, y0, Math.max(...pts.map(q => q[0])) - x0, Math.max(...pts.map(q => q[1])) - y0]);
  const rings = () => { for (const [x, y, r, w, dash, full] of s.circles) { const e = figma.createEllipse(); f.appendChild(e); e.resize(2 * r, 2 * r); e.x = x - r - x0; e.y = y - r - y0; e.fills = [C(full ? ink : 'paper')]; e.strokes = [C(ink)]; e.strokeWeight = w; e.strokeAlign = 'CENTER'; if (dash) e.dashPattern = [4, 2.5]; e.name = 'Ring'; } };
  const gate = title.startsWith('Gateway'); if (!gate) rings();
  s.shapes.forEach(([q, closed, full], i) => { const a = Math.min(...q.map(z => z[0])), b = Math.min(...q.map(z => z[1])), v = figma.createVector(); f.appendChild(v); v.vectorPaths = [{windingRule: closed ? 'NONZERO' : 'NONE', data: 'M ' + q.map(z => (z[0] - a) + ' ' + (z[1] - b)).join(' L ') + (closed ? ' Z' : '')}]; v.x = a - x0; v.y = b - y0; v.fills = closed ? [C(full === true ? ink : 'paper')] : []; v.strokes = [C(full === 'paper' ? 'paper' : ink)]; v.strokeWeight = 1.2; v.strokeJoin = 'ROUND'; v.name = 'Mark'; if (gate && !i) rings(); });
  return f;
};

for (const n of M.nodes) name[n.id] = n.label || n.kind;
const root = box(figma.currentPage, M.title || 'Process', [right, 0, M.width, M.height], 'paper'); made.push(root.id);
if (M.title) T(root, M.title, 20, bold, 'ink', 32, 28).name = 'Title'; if (M.subtitle) T(root, M.subtitle, 13, reg, 'muted', 32, 58).name = 'Version';
const pool = box(root, 'Lanes', M.pool, 'lane1', 'edge'); pool.cornerRadius = 12; pool.clipsContent = true;
for (const [i, l] of M.lanes.entries()) {
  const at = b => [b[0] - M.pool[0], b[1] - M.pool[1], b[2], b[3]], f = box(pool, 'Lane: ' + l.name, at(l.box), 'lane' + (l.shade + 1)), h = box(f, 'Name', [0, 0, l.head[2], l.head[3]], l.outside ? 'muted' : 'head'); middle(h);
  const t = words(h, l.name, 13, 'paper', l.head[2] - 24); if (t.height > l.head[3]) over.push(l.name);
  const rule = (p, c) => { p.strokes = [C(c)]; p.strokeTopWeight = p.strokeRightWeight = p.strokeBottomWeight = p.strokeLeftWeight = 0; if (i) p[M.portrait ? 'strokeLeftWeight' : 'strokeTopWeight'] = 1; }; rule(f, 'edge'); rule(h, 'headline');
  if (l.apart) box(root, 'Between two pools', M.portrait ? [l.box[0] - 4, l.box[1], 8, l.box[3]] : [l.box[0], l.box[1] - 4, l.box[2], 8], 'edge');
}
const flow = box(root, 'Lines', [0, 0, M.width, M.height]), steps = box(root, 'Steps', [0, 0, M.width, M.height]), outs = box(root, 'Outcomes', [0, 0, M.width, M.height]);
for (const l of M.lines) {
  const xs = l.points.map(p => p[0]), ys = l.points.map(p => p[1]), x = Math.min(...xs), y = Math.min(...ys), v = figma.createVector(), last = l.points.length - 1; flow.appendChild(v); v.name = name[l.from] + ' → ' + name[l.to];
  await v.setVectorNetworkAsync({vertices: l.points.map((p, i) => ({x: p[0] - x, y: p[1] - y, strokeCap: i === last ? (l.message ? 'ARROW_LINES' : 'ARROW_EQUILATERAL') : 'NONE', cornerRadius: i && i < last ? 10 : 0})), segments: l.points.slice(1).map((p, i) => ({start: i, end: i + 1})), regions: []});
  v.x = x; v.y = y; v.fills = []; v.strokes = [C(l.failure ? 'failureline' : 'line')]; v.strokeWeight = 1.5; if (l.message) { v.dashPattern = [6, 4]; v.name = 'Message: ' + v.name; }
  if (l.label) { const f = box(outs, 'Outcome: ' + l.label, l.at, 'paper', 'edge'); f.cornerRadius = 10; middle(f); f.layoutMode = 'HORIZONTAL'; f.paddingLeft = f.paddingRight = 7; f.primaryAxisSizingMode = 'AUTO'; T(f, l.label, 12, bold, l.failure ? 'failureink' : 'ink', 0, 0); f.x = l.at[0] + (l.at[2] - f.width) / 2; }
}
for (const n of M.nodes) {
  if (n.symbol) { sign(steps, n.symbol, (n.kind === 'gateway' ? 'Gateway' : 'Event') + (n.label ? ': ' + n.label : '')); if (n.words) { const t = T(steps, n.symbol.text.join('\n'), 12, bold, 'ink', n.words[0], n.words[1]); t.name = 'Words: ' + n.label; if (!M.portrait) { t.textAlignHorizontal = 'CENTER'; t.x = n.box[0] + n.box[2] / 2 - t.width / 2; } } continue; }
  const c = part(n), i = c.createInstance(); steps.appendChild(i); i.x = n.box[0]; i.y = n.box[1]; i.name = n.label || n.kind; if (n.thick) i.strokeWeight = 3.5;
  const own = {}; for (const k of Object.keys(c.componentPropertyDefinitions)) own[k] = k.startsWith('Number') ? String(n.number) : n.label; if (Object.keys(own).length) i.setProperties(own);
  const t = i.findOne(x => x.type === 'TEXT' && x.name === 'Label'); if (t) { if (n.size === 11) t.fontSize = 11; if (t.height > n.box[3] * (n.type === 'decision' ? 0.6 : 0.95)) over.push(n.label); }
}
for (const s of [...M.attached, ...(M.marks || [])]) sign(steps, s, s.name || 'Event on the edge: ' + s.label);
if (M.mark) T(root, 'xnm', 11, bold, 'muted', M.width - 54, M.height - 24);
return {id: root.id, name: root.name, size: [M.width, M.height], lanes: pool.children.length, steps: M.nodes.length, lines: flow.children.length, outcomes: outs.children.length, parts: shelf ? shelf.id : null, made, over};
