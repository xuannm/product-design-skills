// Reads a document that is already in a Figma file and says where it is no page: too long, letters too small, too full, cut off. Changes nothing.
// Run it with the tool that runs code in the file. IDS: frames to look at; empty: every frame that lies directly on the page PAGE (empty: the present page).
const PAGE = '', IDS = [];
if (PAGE) await figma.setCurrentPageAsync(await figma.getNodeByIdAsync(PAGE));
const frames = IDS.length ? await Promise.all(IDS.map(i => figma.getNodeByIdAsync(i))) : figma.currentPage.children.filter(n => n.type === 'FRAME' || n.type === 'SECTION'), out = [];
for (const f of frames) {
  if (!f || !('findAllWithCriteria' in f)) { out.push({name: String(f && f.name), finding: 'not found or no frame'}); continue; }
  const tall = f.height > f.width, unit = (tall ? 1240 : 1920) / f.width, long = f.height / f.width, say = [];     // letters are compared as if the page were 1920 or 1240 wide
  if (long > 1.6) say.push('PAG-01 ' + Math.round(f.width) + ' x ' + Math.round(f.height) + ': ' + (long / 1.414).toFixed(1) + ' A4 pages in one frame; divide it');
  else if (f.width / f.height > 2.4) say.push('PAG-01 ' + (f.width / f.height / 1.778).toFixed(1) + ' slides side by side in one frame; divide it');
  let words = 0, small = 0, least = null, cut = 0; const box = f.absoluteBoundingBox;
  for (const t of f.findAllWithCriteria({types: ['TEXT']})) {
    if (!t.visible || !t.characters.trim()) continue;
    words += t.characters.trim().split(/\s+/).length;
    for (const g of t.getStyledTextSegments(['fontSize'])) { const s = g.fontSize * unit; if (s < 20) small++; if (!least || s < least.size) least = {size: Math.round(s * 10) / 10, text: g.characters.trim().slice(0, 40), id: t.id}; }
    const b = t.absoluteBoundingBox; if (b && box && (b.x + b.width > box.x + box.width + 2 || b.y + b.height > box.y + box.height + 2 || b.x < box.x - 2 || b.y < box.y - 2)) cut++;
  }
  if (small) say.push('PAG-02 ' + small + ' texts below 20 px (measured on a page ' + (tall ? 1240 : 1920) + ' wide); the smallest: ' + least.size + ' "' + least.text + '" ' + least.id);
  if (words > (tall ? 260 : 170)) say.push('PAG-03 ' + words + ' words on one page');
  if (cut) say.push('PAG-01 ' + cut + ' texts reach over the edge');
  out.push({id: f.id, name: f.name, size: Math.round(f.width) + ' x ' + Math.round(f.height), words, smallest: least && least.size, findings: say});
}
return {pages: out.length, good: out.filter(x => x.findings && !x.findings.length).length, look_at: out.filter(x => !x.findings || x.findings.length)};
