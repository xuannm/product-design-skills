// Looks over the pages of a deck that stands in a Figma file and says what the eye stumbles over: texts that touch, a text that leaves its box or its page or is cut by its group, a text that is covered, a place nobody filled in, a wrong page number. Changes nothing.
// Run it with the tool that runs code in the file, after building, after each change and after a translation. page: ID of the Figma page (empty: the present one). ids: only these frames (empty: all frames of the page).
// skip: copied screens, whose own letters are not judged. template: true when places to fill in are meant to be there.
// pins: comments of the file as {id, node, x, y, w, h}; figma_comments.py writes them. For each comes back what stands under it and beside it.
// It measures places, not taste, and does not see whether a sentence is right: look at every page as a picture all the same.
const LOOK = /*LOOK*/{page: '', ids: [], skip: '^Screen', template: false, pins: []};
const NEAR = 8, FILL = /<[^<>]{2,30}>|^LOGO$|lorem ipsum|^(Place the screen here|Screen)$/i, skip = new RegExp(LOOK.skip || '^$', 'i');
const home = LOOK.page && await figma.getNodeByIdAsync(LOOK.page);
if (LOOK.page && (!home || home.type !== 'PAGE')) throw new Error('page is not the ID of a page');
if (home) await figma.setCurrentPageAsync(home);
const wanted = LOOK.ids && LOOK.ids.length ? await Promise.all(LOOK.ids.map(i => figma.getNodeByIdAsync(i))) : figma.currentPage.children.filter(n => n.type === 'FRAME' && n.visible);
const paints = n => Array.isArray(n.fills) && n.fills.some(p => p.visible !== false && (p.opacity ?? 1) > .9) && (n.opacity ?? 1) > .9;
const right = b => b.x + b.width, low = b => b.y + b.height, over = (a, b) => [Math.min(right(a), right(b)) - Math.max(a.x, b.x), Math.min(low(a), low(b)) - Math.max(a.y, b.y)];
const has = (b, x, y) => x >= b.x && x <= right(b) && y >= b.y && y <= low(b), cutTo = (s, n = 42) => { s = String(s).replace(/\s+/g, ' ').trim(); return s.length > n ? s.slice(0, n - 1) + '…' : s; };
const read = f => { const texts = [], shapes = []; let at = 0; const walk = (n, up, lid) => { if (!n.visible || (n.opacity ?? 1) < .05) return; const i = at++, b = n.absoluteBoundingBox; if (!b) return;
    if (n.type === 'TEXT') { if (n.characters.trim()) texts.push({n, at: i, up, lid, whole: b, s: n.characters, box: n.absoluteRenderBounds || b}); return; }
    const copy = n !== f && skip.test(n.name); if (n !== f && (paints(n) || copy)) shapes.push({n, at: i, box: b, copy}); if (!copy) for (const c of n.children || []) walk(c, up.concat(n.id), n !== f && n.clipsContent ? n : lid); };
  walk(f, [], null); return {texts, shapes}; };
const pages = [], found = [], say = (f, code, what, ...n) => found.push({page: f.name, code, what, nodes: n.map(x => x.id)});
for (const f of wanted) {
  if (!f || !('children' in f)) { found.push({page: '', code: 'LOOK-00', what: 'a frame that was named is not there', nodes: []}); continue; }
  const P = f.absoluteBoundingBox, {texts, shapes} = read(f); pages.push({f, texts, shapes});
  texts.forEach((a, i) => { for (const b of texts.slice(i + 1)) { const [x, y] = over(a.box, b.box), line = y > .4 * Math.min(a.box.height, b.box.height); if (x > 2 && y > 3) say(f, 'LOOK-01', '"' + cutTo(a.s) + '" and "' + cutTo(b.s) + '" lie on each other', a.n, b.n); else if (line && x > -NEAR) say(f, 'LOOK-01', '"' + cutTo(a.s) + '" and "' + cutTo(b.s) + '" touch: ' + Math.max(0, Math.round(-x)) + ' px between them', a.n, b.n); } });
  for (const t of texts) { const b = t.box, cx = b.x + b.width / 2, cy = b.y + b.height / 2;
    const room = shapes.filter(s => !s.copy && s.at < t.at && s.box.height >= 24 && s.box.width >= 40 && (has(s.box, cx, cy) || has(s.box, b.x + 2, b.y + 2))).sort((p, q) => p.box.width * p.box.height - q.box.width * q.box.height)[0];
    if (room) { const out = Math.round(Math.max(low(b) - low(room.box), room.box.y - b.y, right(b) - right(room.box), room.box.x - b.x)); if (out > 1) say(f, 'LOOK-02', '"' + cutTo(t.s) + '" leaves its box by ' + out + ' px', t.n, room.n); }
    if (t.lid) { const c = t.lid.absoluteBoundingBox, w = t.whole, less = Math.round(Math.max(low(w) - low(c), c.y - w.y, right(w) - right(c), c.x - w.x)); if (less > 2) say(f, 'LOOK-02', '"' + cutTo(t.s) + '" is cut by "' + cutTo(t.lid.name) + '", ' + less + ' px are missing', t.n, t.lid); }
    const gone = Math.round(Math.max(low(b) - low(P), P.y - b.y, right(b) - right(P), P.x - b.x)); if (gone > 1) say(f, 'LOOK-03', '"' + cutTo(t.s) + '" leaves the page by ' + gone + ' px', t.n);
    const lid = shapes.find(s => { const [x, y] = over(s.box, b); return s.at > t.at && !t.up.includes(s.n.id) && x > 0 && y > 0 && x * y > .15 * b.width * b.height; }); if (lid) say(f, 'LOOK-04', '"' + cutTo(t.s) + '" is covered by "' + cutTo(lid.n.name) + '"', t.n, lid.n); }
  const empty = [...new Set(texts.filter(t => FILL.test(t.s.trim())).map(t => cutTo(t.s)))]; if (empty.length && !LOOK.template) say(f, 'LOOK-05', 'not filled in: ' + empty.join(', '), ...texts.filter(t => FILL.test(t.s.trim())).map(t => t.n));
  const no = texts.find(t => /^page( number)?$/i.test(t.n.name) && /^\d+$/.test(t.s.trim())), own = /^\d+/.exec(f.name); if (no && own && +no.s !== +own[0]) say(f, 'LOOK-06', 'the foot says ' + no.s.trim() + ', the name of the page ' + own[0], no.n);
}
const pins = []; for (const p of LOOK.pins || []) { const n = p.node && await figma.getNodeByIdAsync(p.node); if (!n || !n.absoluteBoundingBox) { pins.push({id: p.id, place: 'the layer it was pinned to is gone'}); continue; }
  let f = n; while (f.parent && f.parent.type !== 'PAGE' && f.parent.type !== 'SECTION') f = f.parent; const q = n.absoluteBoundingBox, x = q.x + (p.x || 0), y = q.y + (p.y || 0), area = {x, y, width: p.w || 0, height: p.h || 0};
  const {texts, shapes} = read(f), far = b => Math.hypot(Math.max(b.x - right(area), 0, area.x - right(b)), Math.max(b.y - low(area), 0, area.y - low(b)));
  const near = texts.map(t => [far(t.box), t]).filter(t => t[0] < 160).sort((a, b) => a[0] - b[0]).slice(0, 4), under = shapes.filter(s => has(s.box, x, y) && s.box.width * s.box.height < .9 * f.width * f.height).sort((a, b) => a.box.width * a.box.height - b.box.width * b.box.height)[0];
  pins.push({id: p.id, page: f.name, on: under ? under.n.name : 'the page itself', near: near.map(([d, t]) => ({text: cutTo(t.s, 60), px: Math.round(d), node: t.n.id}))}); }
return {looked_at: pages.length, found, pins};
