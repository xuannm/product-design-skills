// Reads a document that is already in a Figma file and says where it is no page: too long, letters too small, too full, too empty, cut off, without a picture, full of codes. Changes nothing.
// Run it with the tool that runs code in the file. IDS: frames to look at; empty: every frame that lies directly on the page PAGE (empty: the present page).
// READ: 'report' (each person reads it on a screen, main text about 16) or 'slide' (projected). Letters inside copied screens (frames named "Screen: ...") are not counted.
const PAGE = '', IDS = [], READ = 'report';
const LEAST = READ === 'slide' ? 20 : 14, MANY = READ === 'slide' ? 170 : 380, CODE = /[(\[](?:[^()\[\]]*[^\p{L}])?(?:nos?\.?|nr\.?|#|findings?|issues?|errors?|defects?|lỗi|mục|befunde?|fehler)\s*#?\d+(?:\s*(?:,|–|-|and|và|und)\s*\d+)*[^()\[\]]*[)\]]/iu;
if (PAGE) await figma.setCurrentPageAsync(await figma.getNodeByIdAsync(PAGE));
const frames = IDS.length ? await Promise.all(IDS.map(i => figma.getNodeByIdAsync(i))) : figma.currentPage.children.filter(n => n.type === 'FRAME' || n.type === 'SECTION'), out = [];
for (const f of frames) {
  if (!f || !('findAllWithCriteria' in f)) { out.push({name: String(f && f.name), finding: 'not found or no frame'}); continue; }
  const tall = f.height > f.width, unit = (tall ? 1240 : 1920) / f.width, long = f.height / f.width, say = [];     // letters are compared as if the page were 1920 or 1240 wide
  const whole = READ === 'report' && f.width >= 1900 && f.findOne(n => /^(table|bảng)/i.test(n.name) && n.height > f.height * .6);     // one table may make a report page high
  if (long > 1.6 && !whole) say.push('PAG-01 ' + Math.round(f.width) + ' x ' + Math.round(f.height) + ': ' + (long / 1.414).toFixed(1) + ' A4 pages in one frame; one subject a page');
  else if (f.width / f.height > 2.4) say.push('PAG-01 ' + (f.width / f.height / 1.778).toFixed(1) + ' slides side by side in one frame; divide it');
  let words = 0, small = 0, least = null, cut = 0, codes = 0, low = 0; const box = f.absoluteBoundingBox;
  const inScreen = n => { for (let q = n.parent; q && q !== f; q = q.parent) if (q.name.startsWith('Screen: ')) return true; return false; };
  const shows = f.findOne(n => n.visible && (n.name.startsWith('Screen: ') || n.type === 'VECTOR' && n.width > 200 || Array.isArray(n.fills) && n.fills.some(p => p.type === 'IMAGE' && p.visible !== false) && n.width * n.height > f.width * f.height * .04));
  for (const n of f.findAll(n => n.visible && !('children' in n) || n.name.startsWith('Screen: '))) { const b = n.absoluteBoundingBox; if (b && box && b.y + b.height < box.y + box.height * .94) low = Math.max(low, (b.y + b.height - box.y) / box.height); }
  for (const t of f.findAllWithCriteria({types: ['TEXT']})) {
    if (!t.visible || !t.characters.trim() || inScreen(t)) continue;
    if (CODE.test(t.characters)) codes++;
    words += t.characters.trim().split(/\s+/).length;
    for (const g of t.getStyledTextSegments(['fontSize'])) { const s = g.fontSize * unit; if (s < LEAST - .01) small++; if (!least || s < least.size) least = {size: Math.round(s * 10) / 10, text: g.characters.trim().slice(0, 40), id: t.id}; }
    const b = t.absoluteBoundingBox; if (b && box && (b.x + b.width > box.x + box.width + 2 || b.y + b.height > box.y + box.height + 2 || b.x < box.x - 2 || b.y < box.y - 2)) cut++;
  }
  if (small) say.push('PAG-02 ' + small + ' texts below ' + LEAST + ' px (measured on a page ' + (tall ? 1240 : 1920) + ' wide); the smallest: ' + least.size + ' "' + least.text + '" ' + least.id);
  if (words > (tall ? 260 : MANY)) say.push('PAG-03 ' + words + ' words on one page');
  if (low && low < .62 && long <= 1.6) say.push('PAG-09 content ends at ' + Math.round(low * 100) + ' % of the height; a larger picture, or two pages in one');
  if (codes) say.push('PAG-10 ' + codes + ' texts send the reader to look up a number; say and show the thing itself');
  if (cut) say.push('PAG-01 ' + cut + ' texts reach over the edge');
  out.push({id: f.id, name: f.name, size: Math.round(f.width) + ' x ' + Math.round(f.height), words, smallest: least && least.size, picture: !!shows, findings: say});
}
const bare = out.filter(x => x.picture === false).length;
return {pages: out.length, without_picture: bare, note: bare * 2 > out.length ? 'PAG-04 more than half of the pages show no picture' : '', good: out.filter(x => x.findings && !x.findings.length).length, look_at: out.filter(x => !x.findings || x.findings.length)};
