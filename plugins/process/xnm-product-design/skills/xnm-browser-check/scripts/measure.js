/* Measurements inside the page. Returns plain facts; page_check.py decides what they mean. Nothing in the page is changed for good. */
(() => {
  const CONTROL = 'a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=checkbox],[role=switch],[role=radio],[role=tab],[role=menuitem],[role=option],[role=slider],[role=combobox],[tabindex]:not([tabindex="-1"]),[onclick]';
  const box = e => { const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; };
  const round = b => ({ x: Math.round(b.x + scrollX), y: Math.round(b.y + scrollY), w: Math.round(b.w), h: Math.round(b.h) });
  const style = e => getComputedStyle(e);
  const parents = function* (e) { for (let p = e.parentElement; p; p = p.parentElement) yield p; };
  function shown(e) {
    if (e.checkVisibility && !e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true })) return false;
    const b = box(e); return b.w > 0 && b.h > 0;
  }
  // drawn on the screen although it is only there for screen readers: 1 pixel boxes, clipped away
  const readerOnly = e => { for (let p = e; p; p = p.parentElement) { const s = style(p), b = box(p); if ((b.w <= 1.5 || b.h <= 1.5) && s.overflow !== 'visible' || /inset\(50%|rect\((0|1)px/.test(s.clipPath + s.clip)) return true; } return false; };
  // put outside the page on purpose, as a skip link is until it gets the focus
  const offPage = e => { const b = box(e), rtl = document.documentElement.dir === 'rtl'; return ![e, ...parents(e)].some(p => style(p).position === 'fixed') && (b.y + b.h + scrollY <= 0 || (rtl ? b.x >= document.documentElement.clientWidth : b.x + b.w + scrollX <= 0)); };
  const disabled = e => e.disabled || e.getAttribute('aria-disabled') === 'true' || !!e.closest('fieldset:disabled,[inert]') || !!(e.labels === undefined && e.closest('button:disabled'));
  const text = e => (e.innerText || e.textContent || '').replace(/\s+/g, ' ').trim();
  function name(e) {
    const by = (e.getAttribute('aria-labelledby') || '').split(/\s+/).map(i => document.getElementById(i)).filter(Boolean).map(x => x.textContent).join(' ').trim();
    const pics = [...e.querySelectorAll('img[alt],svg title,[aria-label]')].map(x => x.getAttribute('alt') || x.getAttribute('aria-label') || x.textContent).join(' ').trim();
    const label = e.labels && e.labels.length ? [...e.labels].map(text).join(' ') : '';
    return (by || e.getAttribute('aria-label') || label || (/^(INPUT)$/.test(e.tagName) && /^(submit|button|reset)$/.test(e.type) ? e.value || (e.type === 'button' ? '' : e.type) : '') || (/^(INPUT|SELECT|TEXTAREA)$/.test(e.tagName) ? '' : text(e)) || pics || e.getAttribute('title') || '').trim();
  }
  function where(e) {
    if (e.id && document.querySelectorAll('#' + CSS.escape(e.id)).length === 1) return '#' + CSS.escape(e.id);
    const out = [];
    const alone = () => { try { return document.querySelectorAll(out.join(' > ')).length < 2; } catch (_) { return true; } };
    for (let x = e; x && x !== document.documentElement && (out.length < 6 || !alone()); x = x.parentElement) {   // two deep places never share a name
      if (x !== e && x.id) { out.unshift('#' + CSS.escape(x.id)); break; }
      const same = x.parentElement ? [...x.parentElement.children].filter(s => s.tagName === x.tagName) : [x];
      out.unshift(x.tagName.toLowerCase() + (same.length > 1 ? ':nth-of-type(' + (same.indexOf(x) + 1) + ')' : ''));
    }
    return out.join(' > ');
  }
  // what makes two elements the same component: tag, role and classes, without numbers that only count
  const kin = e => e.tagName.toLowerCase() + (e.type && e.tagName === 'INPUT' ? '[' + e.type + ']' : '') + (e.getAttribute('role') ? '[' + e.getAttribute('role') + ']' : '') + [...e.classList].filter(c => !/\d{3,}|^(is|has|js)-/.test(c)).sort().map(c => '.' + c).join('');
  // for an element without a class: its way up to the next element with one, without positions, so that equal rows of a list are one component
  const shape = e => { const out = []; for (let x = e; x && x !== document.body && out.length < 5; x = x.parentElement) { out.unshift(kin(x)); if (x !== e && x.classList.length) break; } return out.join(' > '); };
  const pinned = e => [e, ...parents(e)].some(p => /fixed|sticky/.test(style(p).position));
  const fact = (e, more) => Object.assign({ where: where(e), kin: kin(e), shape: shape(e), label: (name(e) || text(e)).slice(0, 80), box: round(box(e)), pinned: pinned(e) }, more);
  const ignored = e => !!e.closest('[data-check-ignore]');
  const scrolls = (e, axis) => { const v = style(e)['overflow' + axis]; return (v === 'auto' || v === 'scroll') && (axis === 'X' ? e.scrollWidth > e.clientWidth + 1 : e.scrollHeight > e.clientHeight + 1); };
  const clips = (e, axis) => /hidden|clip/.test(style(e)['overflow' + axis]);
  const all = sel => [...document.querySelectorAll(sel)].filter(e => !ignored(e));
  const modal = () => { const open = [...document.querySelectorAll('dialog[open],[role=dialog][aria-modal=true],[role=alertdialog][aria-modal=true]')].filter(shown); return open[open.length - 1] || null; };
  const inPlay = e => { const m = modal(); return !m || m.contains(e); };

  // ---- colours
  function rgba(s) {
    const c = rgba.c || (rgba.c = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true }));
    c.clearRect(0, 0, 1, 1); c.fillStyle = '#000'; c.fillStyle = s; c.fillRect(0, 0, 1, 1);
    const d = c.getImageData(0, 0, 1, 1).data, m = /[\d.]+%?\)$/.exec(s), a = /^(rgba|hsla)|\//.test(s) && m ? (m[0].includes('%') ? parseFloat(m[0]) / 100 : parseFloat(m[0])) : s === 'transparent' ? 0 : 1;
    if (a === 0) return [0, 0, 0, 0];
    if (a < 1) { const n = (s.match(/[\d.]+/g) || []).map(Number); if (/^rgba?\(/.test(s)) return [n[0], n[1], n[2], a]; c.clearRect(0, 0, 1, 1); c.fillStyle = s; c.fillRect(0, 0, 1, 1); const x = c.getImageData(0, 0, 1, 1).data; return [x[0], x[1], x[2], a]; }
    return [d[0], d[1], d[2], 1];
  }
  const over = (top, below) => { const a = top[3] + below[3] * (1 - top[3]); return a === 0 ? [0, 0, 0, 0] : [0, 1, 2].map(i => (top[i] * top[3] + below[i] * below[3] * (1 - top[3])) / a).concat(a); };
  const lum = c => { const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
  const hex = c => '#' + c.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  const base = () => { const dark = matchMedia('(prefers-color-scheme:dark)').matches && /dark/.test(style(document.documentElement).colorScheme); return dark ? [18, 18, 18, 1] : [255, 255, 255, 1]; };
  /* The colour behind an element, or the reason why it cannot be said. Elements that are not ancestors but lie behind are found by position. */
  function behind(e, self = true) {
    const b = box(e), px = Math.min(Math.max(b.x + b.w / 2, 0), innerWidth - 1), py = Math.min(Math.max(b.y + b.h / 2, 0), innerHeight - 1);
    const stack = document.elementsFromPoint(px, py), at = stack.indexOf(e);
    const list = at >= 0 ? stack.slice(at) : [e, ...parents(e)];
    if (!self) list.shift();
    let c = [0, 0, 0, 0];
    for (const x of list) {
      const s = style(x);
      if (s.backgroundImage !== 'none') return { why: /gradient/.test(s.backgroundImage) ? 'a gradient lies behind it' : 'a picture lies behind it' };
      if (/^(IMG|VIDEO|CANVAS|PICTURE|IFRAME)$/.test(x.tagName) && x !== e) return { why: 'a picture lies behind it' };
      if (s.backdropFilter && s.backdropFilter !== 'none') return { why: 'a blurred layer lies behind it' };
      if (s.mixBlendMode !== 'normal' || s.filter !== 'none') return { why: 'a filter or blend mode changes the colours' };
      const bg = rgba(s.backgroundColor);
      if (bg[3] > 0) c = over(c, bg);
      if (c[3] >= 0.999) return { colour: c };
    }
    return { colour: over(c, base()) };
  }
  const opacity = e => { let o = +style(e).opacity; for (const p of parents(e)) o *= +style(p).opacity; return o; };

  function textParts() {
    const out = new Map(), walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) { const e = walk.currentNode.parentElement;
      if (walk.currentNode.data.trim() && e && !out.has(e) && !/^(SCRIPT|STYLE|NOSCRIPT|OPTION|TEMPLATE|TITLE)$/.test(e.tagName) && !ignored(e) && shown(e) && !readerOnly(e)) out.set(e, walk.currentNode); }
    return [...out.keys()];
  }

  const M = {};
  M.runtime = () => ({ lang: document.documentElement.getAttribute('lang') || '', dir: document.documentElement.dir || 'ltr', title: document.title, fonts: document.fonts ? [...document.fonts].filter(f => f.status === 'error').map(f => f.family.replace(/["']/g, '')) : [] });

  M.sideways = () => {
    const w = document.documentElement.clientWidth, root = document.scrollingElement;
    if (root.scrollWidth <= w + 1 || clips(document.documentElement, 'X') || clips(document.body, 'X')) return { extra: 0, items: [] };
    const wide = all('body *').filter(e => shown(e) && box(e).x + box(e).w + scrollX > w + 1 && ![...parents(e)].some(p => scrolls(p, 'X') || clips(p, 'X')) && style(e).position !== 'fixed');
    return { extra: root.scrollWidth - w, items: wide.filter(e => ![...e.children].some(c => wide.includes(c))).slice(0, 5).map(e => fact(e, { over: Math.round(box(e).x + box(e).w + scrollX - w) })) };
  };

  M.cut = () => {
    const out = [];
    for (const e of textParts()) {
      const s = style(e), range = document.createRange(); range.selectNodeContents(e);
      const t = range.getBoundingClientRect(); if (!t.width) continue;
      for (const p of [e, ...parents(e)]) {
        if (p === document.body || p === document.documentElement) break;
        if (scrolls(p, 'X') || scrolls(p, 'Y')) break;                       // what scrolls can be read
        const b = p.getBoundingClientRect(), ps = style(p);
        const gone = t.right <= b.left + 1 || t.left >= b.right - 1 || t.bottom <= b.top + 1 || t.top >= b.bottom - 1;
        if (gone && (clips(p, 'X') || clips(p, 'Y'))) break;                  // a closed panel or another slide; a lost control is asked for below
        const x = clips(p, 'X') ? Math.max(t.right - b.right, b.left - t.left) : 0, y = clips(p, 'Y') ? Math.max(t.bottom - b.bottom, b.top - t.top) : 0;
        const dots = ps.textOverflow === 'ellipsis' || s.webkitLineClamp !== 'none' && s.webkitLineClamp || ps.webkitLineClamp !== 'none' && ps.webkitLineClamp;
        const line = parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2;
        const empty = Math.max(0, (line - parseFloat(s.fontSize)) / 2);       // air above and below the letters may go
        if (x > 2 || y > Math.max(empty + 2, line * 0.4)) { if (b.width <= 2 || b.height <= 2) break;
          out.push(fact(e, { by: where(p), x: Math.max(0, Math.round(x)), y: Math.max(0, Math.round(y)), dots: !!dots, full: !!(e.title || e.getAttribute('aria-label') || p.title), text: text(e).slice(0, 80) })); break; }
      }
    }
    return out;
  };

  /* Marks of letters (Ẩ, Ệ, ự) that stick out of a box which cuts. The ink of the text is measured with the font in use. */
  M.marks = () => {
    const c = document.createElement('canvas').getContext('2d'), out = [];
    for (const e of textParts()) {
      const s = style(e), t = text(e); if (!t || e.children.length) continue;
      c.font = [s.fontStyle, s.fontWeight, s.fontSize, s.fontFamily].join(' ');
      const m = c.measureText(t), size = parseFloat(s.fontSize), line = parseFloat(s.lineHeight) || m.fontBoundingBoxAscent + m.fontBoundingBoxDescent;
      const half = (line - m.fontBoundingBoxAscent - m.fontBoundingBoxDescent) / 2, up = m.actualBoundingBoxAscent - m.fontBoundingBoxAscent - half, low = m.actualBoundingBoxDescent - m.fontBoundingBoxDescent - half;
      if (Math.max(up, low) <= 0.75) continue;
      const cut = [e, ...parents(e)].find(p => p !== document.body && clips(p, 'Y')); if (!cut) continue;
      const cb = cut.getBoundingClientRect(), r = document.createRange(); r.selectNodeContents(e); const rects = [...r.getClientRects()]; if (!rects.length) continue;
      const inkTop = Math.min(...rects.map(q => (q.top + q.bottom) / 2)) - line / 2 - Math.max(up, 0), inkLow = Math.max(...rects.map(q => (q.top + q.bottom) / 2)) + line / 2 + Math.max(low, 0);
      const lost = Math.max(up > 0.75 ? cb.top - inkTop : 0, low > 0.75 ? inkLow - cb.bottom : 0);
      if (lost > 0.75) out.push(fact(e, { by: where(cut), lost: Math.round(lost * 10) / 10, size, line: Math.round(line * 10) / 10, text: t.slice(0, 60) }));
    }
    return out;
  };

  M.controls = () => {
    const list = all(CONTROL).filter(e => inPlay(e)), out = [];
    for (const e of list) {
      const s = style(e), b = box(e), label = e.labels && e.labels[0];
      const off = shown(e) && offPage(e), drawn = shown(e) && !readerOnly(e) && !off;
      // a hidden checkbox whose label is drawn is pressed through its label
      const stand = !drawn && label && shown(label) ? label : null;
      const f = fact(e, { drawn, off, stand: !!stand, disabled: disabled(e), name: name(e), tag: e.tagName, type: e.type || '', role: e.getAttribute('role') || '', tab: e.tabIndex, placeholder: e.getAttribute('placeholder') || '',
        look: { height: Math.round(b.h), radius: s.borderTopLeftRadius, size: s.fontSize, weight: s.fontWeight, fill: s.backgroundColor, ink: s.color, side: s.paddingLeft } });
      const t = stand || e, tb = box(t); f.box = round(tb);
      if ((drawn || stand) && !f.disabled) {
        const L = tb.x, T = tb.y, fixed = [t, ...parents(t)].some(p => style(p).position === 'fixed');
        const frame = [...parents(t)].find(p => scrolls(p, 'Y') || scrolls(p, 'X') || clips(p, 'Y') || clips(p, 'X'));
        const seenBy = frame && frame !== document.body && frame !== document.documentElement ? box(frame) : null;
        const canScroll = frame && (scrolls(frame, 'Y') || scrolls(frame, 'X'));
        const outOf = (r) => L + tb.w <= r.x + 1 || L >= r.x + r.w - 1 || T + tb.h <= r.y + 1 || T >= r.y + r.h - 1;
        f.lost = !!(seenBy && !canScroll && outOf(seenBy)) || !!(fixed && outOf({ x: 0, y: 0, w: innerWidth, h: innerHeight }));
        f.partly = !f.lost && !!(seenBy && !canScroll && (T + tb.h - (seenBy.y + seenBy.h) > tb.h / 2));
        if (!f.lost) {
          const was = [scrollX, scrollY], holds = [...parents(t)].map(p => [p, p.scrollLeft, p.scrollTop]);
          t.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' });
          for (const [p, l, u] of holds) if (p !== document.scrollingElement && p !== document.body && !scrolls(p, 'X') && !scrolls(p, 'Y')) { p.scrollLeft = l; p.scrollTop = u; }   // a person cannot scroll these
          const n = box(t), pts = [[.5, .5], [.2, .5], [.8, .5], [.5, .25], [.5, .75]].map(([i, j]) => [n.x + n.w * i, n.y + n.h * j]).filter(([x, y]) => x >= 0 && y >= 0 && x < innerWidth && y < innerHeight);
          const top = pts.map(([x, y]) => document.elementFromPoint(x, y));
          const mine = h => h && (h === t || t.contains(h) || label && (label === h || label.contains(h)) || h.closest('label') && h.closest('label').control === e || h.shadowRoot);
          const hits = top.map(h => mine(h)), cover = top.find((h, i) => !hits[i]);
          f.reached = pts.length ? hits.filter(Boolean).length / pts.length : 1; f.middle = pts.length ? !!hits[0] : true;
          if (cover) f.cover = { where: where(cover), control: !!cover.closest(CONTROL) && inPlay(cover) };
          for (const [p, l, u] of holds) if (p !== document.scrollingElement) { p.scrollLeft = l; p.scrollTop = u; } scrollTo(was[0], was[1]);
        }
        // the pressable area: the control together with its label
        const parts = [tb]; if (label && shown(label) && !stand && /^(checkbox|radio)$/.test(e.type)) parts.push(box(label));
        const u = parts.reduce((a, r) => ({ x: Math.min(a.x, r.x), y: Math.min(a.y, r.y), r: Math.max(a.r, r.x + r.w), b: Math.max(a.b, r.y + r.h) }), { x: 1e9, y: 1e9, r: -1e9, b: -1e9 });
        f.area = { x: u.x, y: u.y, w: u.r - u.x, h: u.b - u.y };
        f.inline = s.display === 'inline' && e.tagName === 'A' && !!e.parentElement && text(e.parentElement).length > text(e).length + 10;
        f.composite = (e.closest('[role=tablist],[role=listbox],[role=menu],[role=menubar],[role=radiogroup],[role=grid],[role=tree],[role=toolbar]') || null) && true;
      }
      out.push(f);
    }
    return out;
  };

  M.contrast = root => {
    const out = [];
    for (const e of textParts()) {
      if (!inPlay(e) || root && !root.contains(e)) continue;
      const s = style(e), size = parseFloat(s.fontSize), weight = +s.fontWeight || 400, big = size >= 24 || size >= 18.66 && weight >= 700;
      const off = !!e.closest('[aria-hidden=true]') || [e, ...parents(e)].some(p => disabled(p) && p.matches(CONTROL)) || !!(e.closest('label') && e.closest('label').control && disabled(e.closest('label').control));
      const f = fact(e, { size, weight, need: big ? 3 : 4.5, exempt: off, text: text(e).slice(0, 60) });
      const o = opacity(e), back = behind(e);
      if (back.why || s.backgroundClip === 'text' || s.webkitTextFillColor !== s.color && s.webkitTextFillColor) { f.why = back.why || 'the letters are filled in a special way'; out.push(f); continue; }
      if (o < 0.999) { const outer = [e, ...parents(e)].filter(p => +style(p).opacity < 0.999); if (outer.length > 1) { f.why = 'several transparent layers lie on each other'; out.push(f); continue; }
        const under = behind(outer[0], false); if (under.why) { f.why = under.why; out.push(f); continue; }
        const ink = over(rgba(s.color), back.colour), k = +style(outer[0]).opacity; f.ink = hex(over([...ink.slice(0, 3), k], under.colour)); f.back = hex(over([...back.colour.slice(0, 3), k], under.colour)); }
      else { f.ink = hex(over(rgba(s.color), back.colour)); f.back = hex(back.colour); }
      const n = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
      f.ratio = Math.floor(ratio(n(f.ink), n(f.back)) * 100) / 100; f.state = e.closest(CONTROL) ? 'control' : 'text'; out.push(f);
    }
    return out;
  };

  M.edges = () => all('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range]),select,textarea').filter(e => shown(e) && !readerOnly(e) && !disabled(e) && inPlay(e)).map(e => {
    const s = style(e), out = behind(e, false), fill = behind(e), f = fact(e);
    if (out.why || fill.why) return Object.assign(f, { why: out.why || fill.why });
    const line = ['Top', 'Right', 'Bottom', 'Left'].filter(k => parseFloat(s['border' + k + 'Width']) >= 1 && s['border' + k + 'Style'] !== 'none').map(k => over(rgba(s['border' + k + 'Color']), out.colour));
    const own = Math.max(ratio(fill.colour, out.colour), ...line.map(c => ratio(c, out.colour)), s.boxShadow !== 'none' ? 99 : 0);
    // the visible box may be drawn by an element that closely surrounds this one field, for example with a currency beside it
    const around = [...parents(e)].slice(0, 2).filter(p => p !== document.body && p.querySelectorAll('input:not([type=hidden]),select,textarea').length === 1 && box(p).h - box(e).h <= 24 && box(p).w - box(e).w <= 160).map(p => {
      const q = style(p), o = behind(p, false), g = behind(p);
      if (o.why || g.why) return 0;
      const drawn = ['Top', 'Bottom'].filter(k => parseFloat(q['border' + k + 'Width']) >= 1 && q['border' + k + 'Style'] !== 'none').map(k => ratio(over(rgba(q['border' + k + 'Color']), o.colour), o.colour));
      return Math.max(ratio(g.colour, o.colour), q.boxShadow !== 'none' ? 99 : 0, ...drawn);
    });
    const best = Math.max(own, ...around);
    return Object.assign(f, { ratio: Math.floor(best * 100) / 100, back: hex(out.colour), edge: line[0] ? hex(line[0]) : 'none' });
  });

  M.lines = () => textParts().filter(e => { const s = style(e), h = box(e).h, l = parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2; return h > l * 2.5 && text(e).length > 120; })
    .map(e => { const s = style(e); return fact(e, { rel: Math.round((parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2) / parseFloat(s.fontSize) * 100) / 100 }); });

  /* var(--x) without a value and without a second choice, where the rule applies to something on the page */
  M.variables = () => {
    const out = new Map();
    const visit = rules => { for (const r of rules) {
      if (r.cssRules && r.media && !matchMedia(r.media.mediaText).matches) continue;
      if (r.selectorText && r.style) { let first; try { first = document.querySelector(r.selectorText.replace(/::?(before|after|placeholder|marker|selection|backdrop|-[\w-]+)(\([^)]*\))?/g, '').replace(/:(hover|focus|focus-visible|active|focus-within|disabled|checked|enabled|visited)\b/g, '') || '*'); } catch (x) { continue; }
        for (const part of first ? r.style.cssText.split(';') : []) { const [p, ...v] = part.split(':'), m = /var\(\s*(--[\w-]+)\s*\)/g; let k; while (k = m.exec(v.join(':'))) if (!style(first).getPropertyValue(k[1]).trim() && !p.trim().startsWith('--')) out.set(k[1], fact(first, { variable: k[1], rule: r.selectorText.slice(0, 80), property: p.trim() })); } }
      if (r.cssRules) visit(r.cssRules); } };
    for (const sheet of document.styleSheets) { try { visit(sheet.cssRules); } catch (x) { /* a style sheet of another origin cannot be read */ } }
    return [...out.values()];
  };

  const MOVES = /transform|translate|rotate|scale|left|right|top|bottom|margin|offset|width|height|background-position/i;
  M.motion = () => document.getAnimations().filter(a => a.playState === 'running' && a.effect && a.effect.getTiming().iterations === Infinity).map(a => ({ a, e: a.effect.target, keys: a.effect.getKeyframes().flatMap(k => Object.keys(k)) }))
    .filter(x => x.e && shown(x.e) && !ignored(x.e) && x.keys.some(k => MOVES.test(k))).map(x => fact(x.e, { animation: x.a.animationName || 'script', busy: !!x.e.closest('[role=progressbar],[aria-busy=true]') }));
  M.visibleText = () => textParts().map(e => ({ where: where(e), text: text(e).slice(0, 60) }));

  M.focused = () => { let e = document.activeElement; while (e && e.shadowRoot && e.shadowRoot.activeElement) e = e.shadowRoot.activeElement; if (!e || e === document.body || e === document.documentElement) return null;
    const b = box(e), drawn = shown(e) && !readerOnly(e) && !offPage(e), pts = [[.5, .5], [.1, .5], [.9, .5], [.5, .1], [.5, .9]].map(([i, j]) => [b.x + b.w * i, b.y + b.h * j]);
    const inside = pts.filter(([x, y]) => x >= 0 && y >= 0 && x < innerWidth && y < innerHeight), label = e.labels && e.labels[0];
    const seen = inside.filter(([x, y]) => { const h = document.elementFromPoint(x, y); return h && (h === e || e.contains(h) || h.contains(e) || label && label.contains(h)); });
    const m = modal(); return fact(e, { drawn, view: { x: b.x, y: b.y, w: b.w, h: b.h }, hidden: drawn && b.w > 0 && !seen.length, dialog: !!(m && m.contains(e)), disabled: disabled(e) }); };
  M.dialog = () => { const m = modal(); return m ? fact(m, {}) : null; };

  // ---- how the page is put together: facts for the eye, not verdicts
  M.pictures = () => all('img').filter(e => e.getAttribute('src') && !e.closest('[hidden]') && style(e).display !== 'none' && style(e).visibility !== 'hidden' && e.complete && !e.naturalWidth)
    .map(e => fact(e, { src: (e.getAttribute('src') || '').slice(0, 80), alt: e.alt || '' }));

  /* The first family that a text asks for, when this computer does not have it: with it and without it the letters are equally wide. Names that only exist on some systems are left out. */
  const SYSTEM = /^(-apple-system|blinkmacsystemfont|system-ui|ui-[\w-]+|segoe ui.*|sf .*|san francisco|helvetica.*|arial.*|roboto|times.*|georgia|courier.*|menlo|monaco|consolas|cantarell|oxygen|ubuntu|apple .*|noto .*|serif|sans-serif|monospace|cursive|fantasy|math|emoji|inherit)$/i;
  M.families = () => { const c = document.createElement('canvas').getContext('2d'), probe = 'mmmWWWiiilll 0123456789 &@', out = new Map(), wide = f => { c.font = '40px ' + f; return c.measureText(probe).width; };
    const plain = { serif: wide('serif'), 'sans-serif': wide('sans-serif'), monospace: wide('monospace') };
    for (const e of textParts()) { const first = style(e).fontFamily.split(',')[0].trim().replace(/^["']|["']$/g, ''); if (!first || SYSTEM.test(first) || out.has(first)) continue;
      out.set(first, Object.keys(plain).every(g => Math.abs(wide('"' + first.replace(/"/g, '') + '",' + g) - plain[g]) < 0.01) ? fact(e, { family: first }) : null); }
    return [...out.values()].filter(Boolean); };

  /* Blocks above each other in one parent whose left edges are 1 to 3 pixels apart: too little to be meant. */
  M.nearly = () => { const out = [];
    for (const p of new Set(textParts().flatMap(e => [e.parentElement, e.parentElement && e.parentElement.parentElement]))) { if (!p || /^(TABLE|THEAD|TBODY|TR|SVG)$/i.test(p.tagName) || p.closest('svg')) continue;
      const kids = [...p.children].filter(e => shown(e) && !readerOnly(e) && !ignored(e) && text(e) && !/absolute|fixed/.test(style(e).position) && !/^inline/.test(style(e).display) && style(e).transform === 'none' && !/center|right|end/.test(style(e).textAlign));
      for (let i = 1; i < kids.length; i++) { const a = box(kids[i - 1]), b = box(kids[i]), d = Math.abs(a.x - b.x);
        const own = e => { const s = style(e); return parseFloat(s.borderLeftWidth) || (s.backgroundColor !== 'rgba(0, 0, 0, 0)' ? 1 : 0); };
        if (b.y >= a.y + a.h - 1 && d >= 0.9 && d <= 3.1 && !own(kids[i]) && !own(kids[i - 1]) && !/^(H1|H2)$/.test(kids[i].tagName + '') && !/^(H1|H2)$/.test(kids[i - 1].tagName)) out.push(fact(kids[i], { off: Math.round(d * 10) / 10, to: where(kids[i - 1]) })); } }
    return out.slice(0, 20); };

  M.values = () => { const count = (list) => { const m = new Map(); for (const v of list) m.set(v, (m.get(v) || 0) + 1); return [...m].sort((a, b) => b[1] - a[1]); }, parts = textParts(), boxes = all('body *').filter(e => shown(e) && !e.closest('svg'));
    return { sizes: count(parts.map(e => Math.round(parseFloat(style(e).fontSize) * 10) / 10)), families: count(parts.map(e => style(e).fontFamily.split(',')[0].replace(/["']/g, ''))), weights: count(parts.map(e => style(e).fontWeight)),
      corners: count(boxes.map(e => { const s = style(e), b = box(e), r = parseFloat(s.borderTopLeftRadius); return !r ? 0 : /%/.test(s.borderTopLeftRadius) ? r >= 50 ? 'round' : r + '%' : r >= Math.min(b.w, b.h) / 2 - 0.5 ? 'round' : Math.round(r * 10) / 10; }).filter(Boolean)),
      shadows: count(boxes.map(e => style(e).boxShadow).filter(s => s !== 'none')), boxed: boxes.filter(e => { const s = style(e), b = box(e); return b.w > 60 && b.h > 40 && (parseFloat(s.borderTopWidth) > 0 && parseFloat(s.borderLeftWidth) > 0 || s.boxShadow !== 'none' || parseFloat(s.borderTopLeftRadius) > 0 && s.backgroundColor !== 'rgba(0, 0, 0, 0)') && !e.matches(CONTROL); }).map(e => [...parents(e)].length && fact(e)).length }; };

  // ---- composition and finish: places to look at, never a verdict
  const lines = e => { const r = document.createRange(), out = [], found = [], walk = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) if (walk.currentNode.data.trim() && !walk.currentNode.parentElement.closest('svg')) { r.selectNodeContents(walk.currentNode); found.push(...r.getClientRects()); }
    for (const c of found) { if (c.width < 1 || c.height < 1) continue; const same = out.find(o => Math.abs((o.y + o.h / 2) - (c.top + c.height / 2)) < Math.max(o.h, c.height) * 0.6); if (same) { const x2 = Math.max(same.x + same.w, c.right); same.x = Math.min(same.x, c.left); same.w = x2 - same.x; } else out.push({ x: c.left, y: c.top, w: c.width, h: c.height }); }
    return out.sort((a, b) => a.y - b.y); };
  const seen = e => shown(e) && !readerOnly(e) && !offPage(e);
  const own_text = e => [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim());

  /* Short labels of a bar or a button that break: the row is too narrow for what stands in it. */
  M.squeezed = () => all('header a[href],nav a[href],[role=tablist] [role=tab],button,[role=button],header span,header p').filter(e => seen(e) && !e.closest('table') && (own_text(e) || e.matches('a,button,[role]'))).map(e => {
    const t = text(e); if (!t || t.length > 28 || t.split(' ').length > 4 || [...e.children].some(c => /block|flex|grid/.test(style(c).display) && text(c))) return null;
    const n = lines(e).length; return n > 1 ? fact(e, { text: t, n }) : null; }).filter(Boolean);

  /* A heading that stands nearer to what came before than to what it is the heading of. */
  M.adrift = () => all('h1,h2,h3,h4').filter(seen).map(h => { const near = (e, way) => { for (let x = e; x && x !== document.body; x = x.parentElement) { let s = x[way]; while (s && (!seen(s) || /absolute|fixed/.test(style(s).position))) s = s[way]; if (s) return s; const p = x.parentElement; if (!p) return null; const ps = style(p); if (parseFloat(ps.borderTopWidth) > 0 || ps.backgroundColor !== 'rgba(0, 0, 0, 0)' || ps.backgroundImage !== 'none') return null; } return null; };
    const prev = near(h, 'previousElementSibling'), next = near(h, 'nextElementSibling'); if (!prev || !next) return null;
    const b = box(h), p = box(prev), n = box(next), side = (a, c) => a.x < c.x + c.w - 1 && c.x < a.x + a.w - 1; if (!side(b, p) || !side(b, n)) return null;
    const ink = parseFloat(style(h).lineHeight) ? (parseFloat(style(h).lineHeight) - parseFloat(style(h).fontSize)) / 2 : 0; const above = b.y - (p.y + p.h) + ink, below = n.y - (b.y + b.h) + ink;
    return p.y + p.h <= b.y + 1 && n.y >= b.y + b.h - 1 && (text(prev).length > 24 || prev.children.length > 1) && above + 3 < below ? fact(h, { above: Math.round(above), below: Math.round(below) }) : null; }).filter(Boolean);

  /* A small picture beside one line of text whose middles do not meet. */
  M.middles = () => all('svg,img,[class*=icon]').filter(e => { const b = box(e); return seen(e) && !e.parentElement.closest('svg,[class*=icon]') && b.w >= 8 && b.w <= 40 && b.h >= 8 && b.h <= 40; }).map(e => {
    const p = e.closest('button,a,[role],li,label,p,div,span:not([class*=icon])'), i = box(e); if (!p || !/flex|inline/.test(style(p).display) && !p.matches('button,a') || style(p).flexDirection === 'column') return null;
    const l = lines(p).filter(r => r.h < 60 && (r.x >= i.x + i.w - 1 || r.x + r.w <= i.x + 1)); if (!text(p) || l.length !== 1) return null;
    const off = (i.y + i.h / 2) - (l[0].y + l[0].h / 2); return Math.abs(off) > 2.5 && Math.abs(off) < 20 && /center|normal/.test(style(p).alignItems) ? fact(e, { off: Math.round(off * 10) / 10, label: text(p).slice(0, 60) }) : null; }).filter(Boolean);

  /* A box close inside a rounded box whose corner is as round or rounder: the two curves drift apart. */
  M.nested = () => all('body *').filter(seen).map(e => { const p = e.parentElement; if (!p || p === document.body) return null; const s = style(e), q = style(p), b = box(e), o = box(p), r = parseFloat(s.borderTopLeftRadius) || 0, R = parseFloat(q.borderTopLeftRadius) || 0;
    const paints = x => x.backgroundColor !== 'rgba(0, 0, 0, 0)' || x.backgroundImage !== 'none' || parseFloat(x.borderTopWidth) > 0; if (!paints(s) && e.tagName !== 'IMG' || !paints(q) || R < 6 || r < 4 || r * 2 >= b.h - 1 || R * 2 >= o.h - 1 || /%/.test(s.borderTopLeftRadius)) return null;
    const x = b.x - o.x, y = b.y - o.y, d = Math.max(x, y); return x > 1 && y > 1 && d <= 14 && Math.abs(x - y) <= 6 && r > R - d + 2 ? fact(e, { inner: r, outer: R, gap: Math.round(d), fit: Math.max(0, Math.round(R - d)) }) : null; }).filter(Boolean);

  /* The last line of a title holds one short word. */
  M.lone = () => all('h1,h2').filter(seen).map(h => { const l = lines(h), words = text(h).split(' '); if (l.length < 2 || words.length < 4) return null; const most = Math.max(...l.map(x => x.w)), last = l[l.length - 1]; return last.w < most * 0.25 ? fact(h, { word: words[words.length - 1], n: l.length }) : null; }).filter(Boolean);

  /* Columns of numbers that are not set to be compared. */
  M.columns = () => { const out = []; for (const t of all('table').filter(seen)) { const rows = [...t.querySelectorAll('tbody tr')].filter(seen); if (rows.length < 3) continue;
      for (let c = 0; c < rows[0].cells.length; c++) { const cells = rows.map(r => r.cells[c]).filter(x => x && text(x)); const num = cells.filter(x => /^[^\p{L}\d]{0,3}[\d][\d\s.,'’%:]*\s?[^\d\s]{0,4}$/u.test(text(x)) && !/^\d{1,2}:\d{2}$/.test(text(x))); if (num.length < 3 || num.length < cells.length * 0.8 || new Set(num.map(x => text(x).length)).size < 2) continue;
        const s = style(num[0]), rtl = s.direction === 'rtl', right = /right|end/.test(s.textAlign) || rtl && /start|left/.test(s.textAlign); const cx = document.createElement('canvas').getContext('2d'); cx.font = s.fontWeight + ' ' + s.fontSize + ' ' + s.fontFamily; const even = Math.abs(cx.measureText('1111').width - cx.measureText('8888').width) < 0.5 || /tabular/.test(s.fontVariantNumeric) || /tnum/.test(s.fontFeatureSettings);
        if (!right || !even) out.push(fact(num[0], { head: t.tHead && t.tHead.rows[0] && t.tHead.rows[0].cells[c] ? text(t.tHead.rows[0].cells[c]) : String(c + 1), right, even })); } } return out; };

  /* What the first view leads with: the largest texts and how far they stand above the rest. */
  M.leads = () => { const parts = all('body *').filter(e => own_text(e) && seen(e) && !e.closest('svg')).map(e => ({ e, b: box(e), size: parseFloat(style(e).fontSize), bold: +style(e).fontWeight >= 600 })).filter(x => x.b.y + x.b.h / 2 < innerHeight && x.b.y >= 0 && x.b.x < innerWidth && x.b.x + x.b.w > 0);
    if (parts.length < 8) return null; const top = Math.max(...parts.map(x => x.size)), big = parts.filter(x => x.size > top * 0.95), rest = parts.filter(x => x.size <= top * 0.95).map(x => x.size).sort((a, b) => b - a), next = rest[0] || 0;
    const counted = {}; for (const x of parts) counted[x.size] = (counted[x.size] || 0) + text(x.e).length; const body = +Object.entries(counted).sort((a, b) => b[1] - a[1])[0][0];
    return { top, same: big.length, next, body, first: big.slice(0, 4).map(x => text(x.e).slice(0, 40)), item: fact(big[0].e) }; };

  /* Controls for which no rule says what changes under a pointer. A script may still do it. */
  M.answers = () => { const rules = []; const visit = list => { for (const r of list) { if (r.selectorText && /:(hover|active)/.test(r.selectorText)) rules.push(r.selectorText.replace(/:(hover|active|focus-visible|focus|focus-within)(?![\w-])/g, '').replace(/::?(before|after)/g, '')); if (r.cssRules) visit(r.cssRules); } };
    let blind = false; for (const s of document.styleSheets) { try { visit(s.cssRules); } catch (x) { blind = true; } }
    const hit = e => rules.some(q => { try { return e.matches(q.trim() || '*') || !!e.querySelector(q); } catch (x) { return true; } });
    const some = all('button,[role=button],a[href]').filter(e => shown(e) && !readerOnly(e) && !offPage(e) && !disabled(e) && inPlay(e));
    return { blind, asked: some.length, items: some.filter(e => !hit(e)).map(e => fact(e)) }; };

  // ---- under a pointer. page_check.py moves a real one; this says where to and measures what is then there.
  /* What a rule with :hover asks to be pointed at, and all controls, since a script may answer too. Equal ones are asked once. */
  M.hoverable = () => { const found = new Set(), all_rules = (list, up) => { for (const r of list) {
      if (r.media && !matchMedia(r.media.mediaText).matches) continue;
      const own = r.selectorText ? up ? r.selectorText.replace(/&/g, ':is(' + up + ')') : r.selectorText : up;
      if (r.selectorText && own.includes(':hover')) for (const m of own.matchAll(/:hover/g)) { let q = own.slice(0, m.index), deep = 0, from = 0;      // the part before :hover, back to its comma
        for (let i = q.length - 1; i >= 0; i--) { if (q[i] === ')') deep++; if (q[i] === '(') { if (!deep) { from = i + 1; break; } deep--; } if (q[i] === ',' && !deep) { from = i + 1; break; } }
        q = q.slice(from).trim().replace(/:(focus-visible|focus-within|focus|active)(?![\w-])/g, ''); if (!q || /[>+~\s]$/.test(q)) q += '*';
        try { if (q !== '*') document.querySelectorAll(q).forEach(e => found.add(e)); } catch (x) { /* half of a selector that cannot stand alone */ } }
      if (r.cssRules) all_rules(r.cssRules, own); } };
    for (const s of document.styleSheets) { try { all_rules(s.cssRules, ''); } catch (x) { /* a style sheet of another origin cannot be read */ } }
    all(CONTROL).forEach(e => found.add(e));
    const kinds = new Map();
    for (const e of found) { if (e === document.body || e === document.documentElement || ignored(e) || !shown(e) || readerOnly(e) || offPage(e) || disabled(e) || !inPlay(e) || !text(e)) continue;
      const s = style(e), key = [e.classList.length ? kin(e) : shape(e), s.color, s.backgroundColor, s.fontSize].join('|'); if (!kinds.has(key)) kinds.set(key, e); }
    window.__hover = [...kinds.values()]; return window.__hover.length; };
  M.hoverAt = n => { const e = window.__hover[n]; if (!e.isConnected) return null; e.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' }); const rects = [...e.getClientRects()].filter(r => r.width && r.height);
    for (const r of rects) for (const [i, j] of [[.5, .5], [.1, .5], [.9, .5], [.5, .15], [.5, .85]]) { const x = r.left + r.width * i, y = r.top + r.height * j, h = x >= 0 && y >= 0 && x < innerWidth && y < innerHeight && document.elementFromPoint(x, y); if (h && (h === e || e.contains(h))) return { x, y }; }
    return null; };
  M.hoverSeen = n => { const e = window.__hover[n]; for (const a of document.getAnimations()) try { if (a.effect && a.effect.getComputedTiming().endTime !== Infinity) a.finish(); } catch (x) { /* cannot be finished */ } return { on: e.matches(':hover'), parts: M.contrast(e) }; };

  // ---- structure and size of text
  /* Headings in the order of the page whose level goes down by more than one step. */
  M.levels = () => { const out = []; let last = 0, before = '';
    for (const e of all('h1,h2,h3,h4,h5,h6,[role=heading]')) { if (!shown(e) || e.closest('[aria-hidden=true]') || !inPlay(e) || !name(e)) continue; const role = e.getAttribute('role'); if (role && role !== 'heading') continue;
      const n = +e.getAttribute('aria-level') || (/^H[1-6]$/.test(e.tagName) ? +e.tagName[1] : 2); if (last && n > last + 1) out.push(fact(e, { level: n, last, before })); last = n; before = text(e).slice(0, 50); }
    return { asked: last > 0, items: out }; };

  /* Letters as they are drawn, small ones only. `runs`: a sentence and not a mark or a unit. */
  M.small = below => textParts().filter(e => inPlay(e) && !e.closest('svg,sup,sub,[aria-hidden=true],math') && !disabled(e)).map(e => { const own = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.data).join(' ').replace(/\s+/g, ' ').trim(), whole = /^(P|LI|TD|DD|FIGCAPTION|LABEL)$/.test(e.tagName) ? text(e) : own;
    return { e, own, size: parseFloat(style(e).fontSize), runs: /\p{L}/u.test(own) && (whole.split(' ').length >= 6 || whole.length >= 40 || /[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/.test(own) && whole.length >= 16) }; })
    .filter(x => x.size < below && x.own).map(x => fact(x.e, { size: Math.round(x.size * 10) / 10, runs: x.runs, text: x.own.slice(0, 60) }));

  // ---- patterns that make products look alike: what is there, never that it is wrong
  const clear = c => rgba(c)[3] < 0.05;
  const colourful = c => { const [r, g, b, a] = rgba(c), most = Math.max(r, g, b), least = Math.min(r, g, b); return a > 0.3 && most - least > 40 && (most - least) / most > 0.25; };
  const sides = ['Top', 'Right', 'Bottom', 'Left'], line = (s, k) => s['border' + k + 'Style'] === 'none' || clear(s['border' + k + 'Color']) ? 0 : parseFloat(s['border' + k + 'Width']);
  const outer_shadow = s => s.boxShadow !== 'none' && s.boxShadow.split(/,(?![^(]*\))/).some(x => !/inset/.test(x) && !clear((/(rgba?|color|oklch|oklab|lab|lch|hsla?)\([^)]*\)/.exec(x) || ['#000'])[0]));
  /* A box that is drawn: four lines, a shadow, or a ground of its own with round corners. Controls, tables, pictures and small marks are none. */
  const drawnBox = e => { const b = box(e); if (b.w < 100 || b.h < 40 || e === document.body || e.closest('svg') || e.matches(CONTROL + ',td,th,tr,table,thead,tbody,img,video,canvas,iframe,label,pre,code')) return false;
    const s = style(e), four = sides.every(k => line(s, k) > 0), round = parseFloat(s.borderTopLeftRadius) > 0; if (four || outer_shadow(s)) return true;
    if (!round || clear(s.backgroundColor)) return false; const below = behind(e, false), own = behind(e); return !below.why && !own.why && hex(below.colour) !== hex(own.colour); };

  M.gradientText = () => textParts().filter(e => { const s = style(e); const p = [e, ...parents(e)].find(x => /text/.test(style(x).webkitBackgroundClip || style(x).backgroundClip)); return p && /gradient/.test(style(p).backgroundImage) && (clear(s.color) || clear(s.webkitTextFillColor)); })
    .map(e => fact(e, { size: parseFloat(style(e).fontSize), text: text(e).slice(0, 60) }));

  /* A box with one thick coloured edge. A quotation, a message and the chosen one of a list are left alone. */
  M.stripes = () => all('body *').filter(e => { const b = box(e); return b.w >= 120 && b.h >= 40 && seen(e) && !e.closest('blockquote,q,nav,svg,table,[role=alert],[role=status],[role=note],[role=tablist],[role=navigation],[role=alertdialog]') && !e.matches('[aria-current]:not([aria-current=false]),[aria-selected=true],[aria-checked=true],hr,input,select,textarea,pre'); }).map(e => {
    const s = style(e), b = box(e), round = parseFloat(s.borderTopLeftRadius) > 0 || parseFloat(s.borderTopRightRadius) > 0, others = k => sides.filter(x => x !== k).map(x => line(s, x));
    const framed = k => round || outer_shadow(s) || others(k).every(w => w > 0) || !clear(s.backgroundColor) && hex(behind(e).colour || [0, 0, 0]) !== hex(behind(e, false).colour || [0, 0, 0]);
    let hit = null;
    for (const k of ['Left', 'Right']) { const w = line(s, k); if (w >= 3 && w <= 16 && colourful(s['border' + k + 'Color']) && Math.max(...others(k)) <= w / 2 && framed(k)) hit = { side: k.toLowerCase(), wide: w, ink: s['border' + k + 'Color'] }; }
    const inset = !hit && s.boxShadow.split(/,(?![^(]*\))/).find(x => /inset/.test(x)), px = inset && inset.replace(/\w+\([^)]*\)/g, '').match(/-?[\d.]+px/g), ink = inset && (/\w+\([^)]*\)/.exec(inset) || [''])[0];
    if (px && Math.abs(parseFloat(px[0])) >= 3 && Math.abs(parseFloat(px[0])) <= 16 && !parseFloat(px[1]) && !parseFloat(px[2]) && ink && colourful(ink)) hit = { side: parseFloat(px[0]) > 0 ? 'left' : 'right', wide: Math.abs(parseFloat(px[0])), ink };
    for (const pseudo of hit ? [] : ['::before', '::after']) { const q = getComputedStyle(e, pseudo), w = parseFloat(q.width), h = parseFloat(q.height); if (q.content !== 'none' && q.position === 'absolute' && w >= 3 && w <= 16 && h >= b.h * 0.75 && colourful(q.backgroundColor) && framed('Left')) hit = { side: parseFloat(q.left) <= 1 ? 'left' : 'right', wide: w, ink: q.backgroundColor }; }
    const bar = !hit && [...e.children].find(c => { const d = box(c); return d.w >= 3 && d.w <= 16 && d.h >= b.h * 0.9 && !text(c) && colourful(style(c).backgroundColor) && (Math.abs(d.x - b.x) <= 2 || Math.abs(d.x + d.w - b.x - b.w) <= 2); });
    if (bar && framed('Left')) hit = { side: box(bar).x - b.x <= 2 ? 'left' : 'right', wide: box(bar).w, ink: style(bar).backgroundColor };
    return hit && text(e) ? fact(e, { side: hit.side, wide: hit.wide, ink: hex(rgba(hit.ink)) }) : null; }).filter(Boolean);

  /* Boxes in boxes, three deep. The frame around the whole page and a dialog are not counted. */
  M.boxes = () => { const whole = text(document.body).length, frame = e => e.matches('main,dialog,[role=dialog],[role=alertdialog],[role=application]') || !!e.querySelector('main,[role=main]') || text(e).length >= whole * 0.9;
    const drawn = new Set(all('body *').filter(e => seen(e) && drawnBox(e) && text(e) && !frame(e))), depth = e => (drawn.has(e) ? 1 : 0) + [...parents(e)].filter(p => drawn.has(p)).length;
    const deep = [...drawn].filter(e => depth(e) === 3); const out = new Map();
    for (const e of deep) { const top = [...parents(e)].filter(p => drawn.has(p)).pop(); if (!out.has(top)) out.set(top, fact(top, { inner: where(e), n: 0 })); out.get(top).n++; }
    return [...out.values()]; };

  /* Three or more equal blocks beside or below each other, each with a small picture, then a heading, then text. */
  M.triplets = () => { const pic = e => { const b = box(e); if (b.w < 14 || b.w > 96 || b.h < 14 || b.h > 96 || Math.max(b.w, b.h) > Math.min(b.w, b.h) * 1.6) return false; const s = style(e), t = text(e);
        const photo = x => x.tagName === 'IMG' && !/\.svg|image\/svg/.test(x.src) || /url\((?!.*svg)/.test(style(x).backgroundImage); if (photo(e) || [...e.querySelectorAll('img')].some(photo)) return false;      // a person or a product, not a sign
        return /^(svg|IMG)$/i.test(e.tagName) || !!t && /^[^\p{L}\p{N}]{1,4}$/u.test(t) || !t && (!!e.querySelector('svg,img') || !clear(s.backgroundColor) || s.backgroundImage !== 'none') || /icon/i.test(e.getAttribute('class') || '') && t.length < 25 || /^\d{1,2}$/.test(t) && !clear(s.backgroundColor); };
    const build = c => { const b = box(c), own = [...c.querySelectorAll('*')].filter(e => seen(e) && !e.parentElement.closest('svg')); const p = own.find(pic); if (!p) return null; const pb = box(p);
      const words = own.filter(e => own_text(e) && !p.contains(e) && !e.contains(p) && text(e).length > 1), h = words[0]; if (!h || words.length < 2) return null; const hb = box(h), hs = style(h), rest = words.slice(1).filter(e => !h.contains(e)), n = rest[0]; if (!n) return null;
      const strong = /^H[1-6]$/.test(h.tagName) || +hs.fontWeight >= 600 || parseFloat(hs.fontSize) >= parseFloat(style(n).fontSize) * 1.15;
      return pb.y + pb.h <= hb.y + 2 && hb.y + hb.h <= box(n).y + 4 && strong && text(n).length >= 15 && pb.w < b.w * 0.6 ? { w: b.w, pic: pb.w } : null; };
    const out = [];
    for (const p of new Set(all('body *').filter(e => e.parentElement && e.parentElement.children.length >= 3).map(e => e.parentElement))) { if (p.closest('svg,table,nav,[role=listbox],[role=radiogroup],[role=tablist]')) continue;
      const kids = [...p.children].filter(e => seen(e) && !e.matches('button,label,[role=button],[role=radio],[role=option]')); let run = []; const take = () => { if (run.length >= 3) out.push(fact(p, { n: run.length, first: run.slice(0, 3).map(x => where(x.e)) })); run = []; };
      for (const e of kids) { const b = build(e), l = run[run.length - 1]; if (!b) { take(); continue; } if (l && (kin(l.e) !== kin(e) || Math.abs(l.w - b.w) > 4 || Math.abs(l.pic - b.pic) > 4)) take(); run.push({ e, ...b }); } take(); }
    return out; };

  // ---- type, colour and room: what a craftsman would measure. Limits come in as arguments; they stand in checks.json.
  const lab = c => { const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }, [r, g, b] = c.map(f);
    const l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459 * b), m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b), s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
    return [0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s, 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s]; };      // OKLab, B. Ottosson 2020
  const lch = c => { const [L, a, b] = lab(c.slice(0, 3)); return { L, C: Math.hypot(a, b), h: (Math.atan2(b, a) * 180 / Math.PI + 360) % 360 }; };
  const apart = (a, b) => Math.hypot(...lab(a).map((v, i) => v - lab(b)[i]));
  const wideScript = t => (t.match(/[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/g) || []).length > t.length * 0.3;
  const capitals = t => t === t.toUpperCase() && t !== t.toLowerCase();
  const spaced = s => (parseFloat(s.letterSpacing) || 0) / parseFloat(s.fontSize);
  const leading = s => (parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2) / parseFloat(s.fontSize);
  const inkOf = e => behind(e).colour ? over(rgba(style(e).color), behind(e).colour) : rgba(style(e).color);
  /* Blocks that hold text themselves and no other block: a paragraph with its links and bold words is one. */
  const blocks = () => blocks.kept || (blocks.kept = all('body *').filter(e => own_text(e) && seen(e) && inPlay(e) && !/^inline|contents/.test(style(e).display) && !e.closest('svg,pre,code,kbd,samp,textarea,select,[aria-hidden=true]') && ![...e.children].some(c => !/^inline|none|contents/.test(style(c).display) && text(c))));
  const isTitle = e => e.matches('h1,h2,h3,h4,h5,h6,[role=heading]');
  /* How many letters stand in the widest line. */
  const measureOf = e => { const l = lines(e), t = text(e), sum = l.reduce((n, r) => n + r.w, 0); return { n: l.length, letters: sum ? Math.round(Math.max(...l.map(r => r.w)) / (sum / t.length)) : 0, t }; };

  /* What there is to look at, so that a check without a subject is not called passed. */
  M.subjects = () => ({ text: blocks().length > 0, heads: all('h1,h2,h3,h4,h5,h6').some(seen), fields: all('input[placeholder],textarea[placeholder]').some(shown), links: all('p a[href],li a[href],dd a[href],td a[href]').some(seen), buttons: all('button,a[href],[role=button],input[type=submit]').some(shown), boxes: all('body *').some(e => seen(e)) });

  M.longLines = ([latin, wide]) => blocks().filter(e => !isTitle(e) && !e.matches('td,th')).map(e => { const m = measureOf(e), most = wideScript(m.t) ? wide : latin; return m.n > 1 && m.letters > most ? fact(e, { letters: m.letters, n: m.n, most }) : null; }).filter(Boolean);

  /* Two sizes of one family so near that the step cannot be seen. */
  M.steps = least => { const by = new Map(); for (const e of blocks()) { const s = style(e), f = s.fontFamily.split(',')[0], n = Math.round(parseFloat(s.fontSize) * 10) / 10; if (!by.has(f)) by.set(f, new Map()); const m = by.get(f); if (!m.has(n)) m.set(n, []); m.get(n).push(e); }
    const out = []; for (const m of by.values()) { const v = [...m.keys()].sort((a, b) => a - b); for (let i = 1; i < v.length; i++) if (v[i] / v[i - 1] < least) out.push(fact(m.get(v[i])[0], { small: v[i - 1], large: v[i], a: m.get(v[i - 1]).length, b: m.get(v[i]).length })); } return out; };

  /* Headings that are smaller than one of a lower rank, or look like the text they stand over. */
  M.ranks = () => { const h = all('h1,h2,h3,h4,h5,h6').filter(e => seen(e) && inPlay(e) && text(e)).map(e => ({ e, n: +e.tagName[1], size: parseFloat(style(e).fontSize) })), out = [];
    const group = e => e.closest('article,aside,nav,footer,section,dialog') || document.body;
    for (const x of h) { const low = h.find(y => y.n > x.n && y.size > x.size + 0.5 && (group(x.e) === group(y.e) || group(x.e).contains(y.e))); if (low) out.push(fact(x.e, { kind: 'order', n: x.n, size: x.size, other: low.n, bigger: low.size }));
      else { const p = x.e.nextElementSibling; if (p && p.matches('p,ul,ol') && seen(p)) { const a = style(x.e), t = p.matches('p') ? p : p.querySelector('li') || p, b = style(t); if (parseFloat(a.fontSize) <= parseFloat(b.fontSize) && +a.fontWeight <= +b.fontWeight && a.color === b.color && a.fontFamily === b.fontFamily && a.textTransform === b.textTransform && a.fontStyle === b.fontStyle) out.push(fact(x.e, { kind: 'plain', n: x.n, size: x.size })); } } }
    return out; };

  M.shouting = most => blocks().filter(e => { const t = text(e); return t.length > most && t.split(' ').length > 5 && capitals(t); }).map(e => fact(e, { n: text(e).length, text: text(e).slice(0, 60) }));

  M.spacing = ([loose, tight, title]) => blocks().map(e => { const s = style(e), t = text(e), v = spaced(s), size = parseFloat(s.fontSize), f = why => fact(e, { em: Math.round(v * 1000) / 1000, why, text: t.slice(0, 60) }); if (!v) return null;
    if (/[\u0600-\u06ff\u0750-\u077f]/.test(t)) return f('joined'); if (capitals(t) && v > 0) return null; if (size >= 24) return v < -title - 0.0005 ? f('title') : null;
    return t.length < 40 ? null : v > loose + 0.0005 ? f('loose') : v < -tight - 0.0005 ? f('tight') : null; }).filter(Boolean);

  M.justified = few => blocks().filter(e => style(e).textAlign === 'justify' && style(e).hyphens !== 'auto' && !wideScript(text(e))).map(e => { const m = measureOf(e); return m.n > 2 && m.letters < few ? fact(e, { letters: m.letters }) : null; }).filter(Boolean);

  /* Titles of several lines. Stacked marks (Ẩ, Ễ) need more room than plain letters. */
  M.titles = ([low, marks, high]) => blocks().filter(e => parseFloat(style(e).fontSize) >= 28 && lines(e).length > 1).map(e => { const v = leading(style(e)), least = /[ẤẦẨẪẬẮẰẲẴẶẾỀỂỄỆỐỒỔỖỘ]/.test(text(e)) ? marks : low; return v < least - 0.005 || v > high + 0.005 ? fact(e, { rel: Math.round(v * 100) / 100, least, high }) : null; }).filter(Boolean);

  M.centred = most => blocks().filter(e => /center/.test(style(e).textAlign) && !isTitle(e) && !e.matches('td,th,button,a')).map(e => { const n = lines(e).length; return n > most ? fact(e, { n }) : null; }).filter(Boolean);

  M.fieldText = least => all('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range]):not([type=color]):not([type=file]):not([type=submit]):not([type=button]):not([type=reset]):not([type=image]),select,textarea').filter(e => shown(e) && !readerOnly(e) && !disabled(e) && parseFloat(style(e).fontSize) < least - 0.05).map(e => fact(e, { size: Math.round(parseFloat(style(e).fontSize) * 10) / 10 }));

  /* A link inside a sentence that only its colour tells apart. */
  M.quietLinks = least => all('p a[href],li a[href],dd a[href],td a[href]').filter(e => seen(e) && inPlay(e) && text(e)).map(e => { const p = e.closest('p,li,dd,td'), rest = [...p.childNodes].filter(n => n.nodeType === 3).map(n => n.data).join('').trim(); if (rest.length < 20 || style(e).display !== 'inline') return null;
    const s = style(e), q = style(e.parentElement), bare = x => x.textDecorationLine === 'none' || clear(x.textDecorationColor);
    if (![e, ...e.querySelectorAll('*')].every(x => bare(style(x))) || parseFloat(s.borderBottomWidth) > 0 || s.backgroundImage !== 'none' || !clear(s.backgroundColor) || s.fontWeight !== q.fontWeight || s.fontStyle !== q.fontStyle || e.querySelector('svg,img') || ['::before', '::after'].some(k => !/^(none|normal)$/.test(getComputedStyle(e, k).content))) return null;
    const back = behind(e); if (back.why) return null; const a = over(rgba(s.color), back.colour), b = over(rgba(q.color), back.colour), r = Math.floor(ratio(a, b) * 100) / 100; return r < least ? fact(e, { ratio: r, ink: hex(a), beside: hex(b) }) : null; }).filter(Boolean);

  M.hints = least => all('input[placeholder],textarea[placeholder]').filter(e => shown(e) && !readerOnly(e) && !disabled(e) && inPlay(e) && !e.value && e.placeholder.trim()).map(e => { const s = getComputedStyle(e, '::placeholder'), back = behind(e), f = fact(e, { hint: e.placeholder.slice(0, 60) }); if (back.why) return Object.assign(f, { why: back.why });
    const c = rgba(s.color); if (c[3] * +s.opacity < 0.05) return null;      // kept invisible while a floating label stands there
    const ink = over([c[0], c[1], c[2], c[3] * +s.opacity], back.colour); f.ratio = Math.floor(ratio(ink, back.colour) * 100) / 100; f.ink = hex(ink); f.back = hex(back.colour); return f.ratio < least ? f : null; }).filter(Boolean);

  // ---- colours in use, by the job they do
  const used = () => { if (used.kept) return used.kept; const out = []; const put = (e, job, c) => { const v = rgba(c); if (v[3] > 0.02) out.push({ e, job, v, hex: hex(v) }); };
    for (const e of textParts()) put(e, 'text', style(e).color);
    for (const e of all('body,body *')) { if (e.closest('svg') || e !== document.body && !seen(e)) continue; const s = style(e); put(e, 'ground', s.backgroundColor); for (const k of sides) if (line(s, k) > 0) { put(e, 'line', s['border' + k + 'Color']); break; } }
    return used.kept = out; };
  const same = (a, b) => a.every((v, i) => i > 2 || Math.abs(v - b[i]) <= 2);

  M.offPalette = list => { const known = list.map(rgba), m = new Map(); for (const u of used()) if (!known.some(k => same(k, u.v))) { const key = u.job + u.hex; if (!m.has(key)) { const near = known.map((k, i) => [apart(k, u.v), list[i]]).sort((a, b) => a[0] - b[0])[0]; m.set(key, { first: u, near: near[1], n: 0 }); } if (m.has(u.job + u.hex)) m.get(u.job + u.hex).n++; }
    return [...m.values()].map(x => fact(x.first.e, { ink: x.first.hex, job: x.first.job, near: x.near, n: x.n })); };
  M.offType = ({ sizes, fonts }) => { const m = new Map(), put = (e, what, v) => m.has(what + v) || m.set(what + v, fact(e, { what, value: v })); const names = (fonts || []).map(f => f.toLowerCase());
    for (const e of textParts()) { const s = style(e), n = parseFloat(s.fontSize), f = s.fontFamily.split(',')[0].replace(/["']/g, '').trim(); if (sizes && !sizes.some(x => Math.abs(x - n) < 0.3)) put(e, 'size', Math.round(n * 10) / 10 + ' pixels'); if (fonts && !names.includes(f.toLowerCase())) put(e, 'font', f); } return [...m.values()]; };
  M.offScale = ({ spacing, corners }) => { const m = new Map(), put = (e, what, v) => { const k = what + v; if (!m.has(k)) m.set(k, fact(e, { what, value: v, n: 0 })); m.get(k).n++; };
    for (const e of all('body *')) { if (e.closest('svg') || !seen(e)) continue; const s = style(e), b = box(e);
      if (spacing) for (const [k, what] of [['paddingTop', 'inner space'], ['paddingRight', 'inner space'], ['paddingBottom', 'inner space'], ['paddingLeft', 'inner space'], ['marginTop', 'outer space'], ['marginBottom', 'outer space'], ['rowGap', 'gap'], ['columnGap', 'gap']]) { const v = Math.round(parseFloat(s[k]) * 10) / 10; if (v > 1 && !(/inline/.test(s.display) && /margin(T|B)|padding(T|B)/.test(k)) && !spacing.some(x => Math.abs(x - v) < 0.6)) put(e, what, v); }
      const r = parseFloat(s.borderTopLeftRadius); if (corners && r && !/%/.test(s.borderTopLeftRadius) && r < Math.min(b.w, b.h) / 2 - 0.5 && !corners.some(x => Math.abs(x - r) < 0.6)) put(e, 'corner', Math.round(r * 10) / 10); }
    return [...m.values()]; };

  /* Two colours with the same job that nobody can tell apart. */
  M.twins = most => { const out = []; for (const job of ['text', 'ground', 'line']) { const m = new Map(); for (const u of used()) if (u.job === job && u.v[3] > 0.99) { if (!m.has(u.hex)) m.set(u.hex, { u, n: 0 }); m.get(u.hex).n++; } const v = [...m.values()].sort((a, b) => b.n - a.n);
      for (let i = 0; i < v.length; i++) for (let j = i + 1; j < v.length; j++) { const d = apart(v[i].u.v, v[j].u.v); if (d < most) out.push(fact(v[j].u.e, { job, a: v[i].u.hex, na: v[i].n, b: v[j].u.hex, nb: v[j].n })); } } return out; };
  /* Families of strong hues. Messages and pictures are not counted. */
  M.hues = () => { const v = used().filter(u => u.v[3] > 0.5 && !u.e.closest('[role=alert],[role=status],[role=img],figure,[data-status]')).map(u => ({ u, c: lch(u.v) })).filter(x => x.c.C > 0.09).sort((a, b) => a.c.h - b.c.h); if (!v.length) return { n: 0 }; const f = [[v[0]]];
    for (const x of v.slice(1)) { const g = f[f.length - 1]; x.c.h - g[g.length - 1].c.h > 20 ? f.push([x]) : g.push(x); } if (f.length > 1 && v[0].c.h + 360 - v[v.length - 1].c.h <= 20) f[0].push(...f.pop());
    return { n: f.length, first: f.map(g => g[0].u.hex), item: fact(f[f.length - 1][0].u.e) }; };
  M.greyOnColour = () => textParts().filter(inPlay).map(e => { const back = behind(e); if (back.why || disabled(e)) return null; const i = lch(inkOf(e)), g = lch(back.colour); return i.C < 0.022 && i.L > 0.4 && i.L < 0.86 && g.C > 0.06 ? fact(e, { ink: hex(inkOf(e)), back: hex(back.colour) }) : null; }).filter(Boolean);

  // ---- more patterns that make products look alike
  const stops = s => (s.match(/(rgba?|color|oklch|oklab|lab|lch|hsla?)\([^()]*\)/g) || []).map(rgba).filter(c => c[3] > 0.3);
  M.violet = () => all('body,body *').filter(e => (e === document.body || seen(e)) && !e.closest('svg') && /gradient/.test(style(e).backgroundImage) && !/text/.test(style(e).webkitBackgroundClip || '') && box(e).w * box(e).h >= 1500).map(e => { const c = stops(style(e).backgroundImage), h = c.map(lch).filter(x => x.C > 0.1); if (h.length < 2 || !h.every(x => x.h > 250 && x.h < 345) || Math.max(...h.map(x => x.h)) < 280 || Math.max(...h.map(x => x.h)) - Math.min(...h.map(x => x.h)) < 12) return null; return fact(e, { from: hex(c[0]), to: hex(c[c.length - 1]) }); }).filter(Boolean);
  M.glow = () => all('body *').filter(e => seen(e) && style(e).boxShadow !== 'none').map(e => { for (const x of style(e).boxShadow.split(/,(?![^(]*\))/)) { const ink = (/\w+\([^)]*\)/.exec(x) || [''])[0], [dx, dy, blur] = (x.replace(/\w+\([^)]*\)/g, '').match(/-?[\d.]+px/g) || []).map(parseFloat); if (/inset/.test(x) || !ink || !(blur >= 12) || Math.max(Math.abs(dx), Math.abs(dy)) > blur / 4) continue; const c = rgba(ink); if (c[3] >= 0.2 && lch(c).C > 0.08) return fact(e, { ink: hex(c), blur }); } return null; }).filter(Boolean);
  /* A small label in capitals or wide letters above one heading after the other. */
  M.kickers = () => { const hit = all('h1,h2,h3').filter(seen).map(h => { const p = h.previousElementSibling; if (!p || !seen(p) || p.matches('nav,ol,ul,time,a,button') || p.querySelector('a,button,time')) return null; const s = style(p.children.length === 1 && !own_text(p) ? p.children[0] : p), t = text(p), a = box(p), b = box(h); return t && t.length <= 32 && lines(p).length === 1 && a.y + a.h <= b.y + 2 && b.y - a.y - a.h < 32 && parseFloat(s.fontSize) <= Math.min(15, parseFloat(style(h).fontSize) * 0.75) && (capitals(t) || spaced(s) >= 0.04) ? p : null; }).filter(Boolean);
    return hit.length > 2 ? [fact(hit[0], { n: hit.length, first: hit.slice(0, 3).map(text) })] : []; };

  // ---- room
  /* Text that nearly touches the side of the box it stands in. */
  M.cramped = ([least, enough]) => { const out = []; for (const e of blocks()) { if (e.closest('table,[role=grid],[role=table]')) continue; const l = lines(e); if (!l.length) continue; const size = parseFloat(style(e).fontSize); let at = null, side = [0, 0];
      for (const p of [e, ...parents(e)]) { if (p === document.body) break; const s = style(p); if (scrolls(p, 'X')) break; const own = k => line(s, k) > 0; let ground = false; if (!clear(s.backgroundColor)) { const o = behind(p, false), i = behind(p); ground = !o.why && !i.why && hex(o.colour) !== hex(i.colour); }
        if (ground || own('Left') && own('Right')) { at = p; side = ['Left', 'Right'].map(k => line(s, k)); break; } }
      if (!at || box(at).w < 48 || /inline$/.test(style(at).display)) continue; const b = box(at), x = Math.min(...l.map(r => r.x)) - b.x - side[0], y = b.x + b.w - side[1] - Math.max(...l.map(r => r.x + r.w)), rtl = style(e).direction === 'rtl', room = lines(e).length > 1 || /center/.test(style(e).textAlign) ? Math.min(x, y) : rtl ? y : x;
      if (room >= -1 && room < Math.min(size * least, enough) - 0.5) out.push(fact(e, { room: Math.round(Math.max(room, 0) * 10) / 10, size, by: where(at) })); } return out; };
  M.windowEdge = ([small, large]) => { const w = document.documentElement.clientWidth, least = w <= 480 ? small : large; return blocks().filter(e => text(e).length >= 20 && ![...parents(e)].some(p => scrolls(p, 'X') || p.matches('table'))).map(e => { const l = lines(e); if (l.length < 2 && !isTitle(e)) return null; const x = Math.min(Math.min(...l.map(r => r.x)), /center/.test(style(e).textAlign) || l.length > 1 ? w - Math.max(...l.map(r => r.x + r.w)) : 1e9); return x >= -1 && x < least - 0.5 ? fact(e, { room: Math.max(0, Math.round(x)), least }) : null; }).filter(Boolean); };
  /* Headings with as much room below as above, all over the page: nothing shows where a part begins. */
  M.evenRoom = () => { const got = all('h2,h3,h4').filter(seen).map(h => { const p = h.previousElementSibling, n = h.nextElementSibling; if (!p || !n || !seen(p) || !seen(n)) return null; const a = box(p), b = box(h), c = box(n), above = b.y - a.y - a.h, below = c.y - b.y - b.h; return above >= 0 && below >= 0 && b.y >= a.y + a.h - 1 && c.y >= b.y + b.h - 1 && !p.matches('h1,h2,h3,h4') && text(p).length > 24 ? { h, above, below } : null; }).filter(Boolean);
    const even = got.filter(x => Math.abs(x.above - x.below) <= Math.max(2, x.below * 0.15)); return got.length > 2 && even.length >= got.length * 0.8 ? [fact(even[0].h, { n: even.length, of: got.length, room: Math.round(even[0].above) })] : []; };
  /* Two or more filled buttons of one look side by side: which one is meant? */
  M.rivals = () => { const loud = e => { const o = behind(e, false), i = behind(e); return !clear(style(e).backgroundColor) && !o.why && !i.why && ratio(o.colour, i.colour) >= 3; }, out = []; const by = new Map();
    for (const e of all('button,a[href],[role=button],input[type=submit]')) if (shown(e) && !readerOnly(e) && !disabled(e) && inPlay(e) && !e.closest('[role=tablist],[role=toolbar],[role=group],[role=radiogroup],[role=menu],[role=listbox],nav,li,td') && !e.matches('[aria-pressed],[aria-selected],[role=tab],[aria-expanded]') && (text(e).length > 1 || e.tagName === 'INPUT') && loud(e)) { const p = e.parentElement; if (!by.has(p)) by.set(p, []); by.get(p).push(e); }
    for (const [p, list] of by) { const first = list.filter(e => style(e).backgroundColor === style(list[0]).backgroundColor); if (first.length > 1 && first.length < 5 && new Set(first.map(name)).size > 1) out.push(fact(p, { n: first.length, names: first.map(e => name(e).slice(0, 30)) })); } return out; };
  /* Where the neighbours of what is pointed at stand, on the page. */
  M.around = n => { const e = window.__hover[n], out = {}; let x = e; for (let i = 0; x && x !== document.body && i < 3; i++, x = x.parentElement) for (const s of x.parentElement ? x.parentElement.children : []) if (s !== x && shown(s) && !/absolute|fixed/.test(style(s).position) && ![s, ...parents(s)].some(p => p.getAnimations().length)) { const b = box(s); out[where(s)] = [b.x + scrollX, b.y + scrollY]; } return out; };
  M.hovered = n => fact(window.__hover[n]);

  // ---- longer texts, for the stress test. The page is reloaded afterwards.
  const WIDE = { a: 'ä', e: 'ë', i: 'ï', o: 'ö', u: 'ü', A: 'Ä', E: 'Ë', I: 'Ï', O: 'Ö', U: 'Ü' };
  M.stretch = how => { const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), nodes = [];
    while (walk.nextNode()) { const p = walk.currentNode.parentElement; if (walk.currentNode.data.trim() && p && !/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE)$/.test(p.tagName)) nodes.push(walk.currentNode); }
    for (const n of nodes) { const t = n.data; if (!/\p{L}/u.test(t)) continue;
      if (how === 'long') { const words = t.trim().split(/\s+/), extra = Math.max(1, Math.round(words.length * 0.4)); n.data = t.replace(t.trim(), t.trim().replace(/[aeiouAEIOU]/g, c => WIDE[c]) + ' ' + words.slice(0, extra).join(' ')); }
      if (how === 'vietnamese') n.data = t.replace(t.trim(), t.trim().split(/\s+/).map((w, i) => /\p{L}/u.test(w) ? ['Đặt', 'lại', 'cỡ', 'chữ', 'ngữ', 'Ẩm', 'thực', 'Nghiệp', 'vụ', 'được', 'chuyển'][i % 11] : w).join(' ') + (t.trim().length > 6 ? ' nữa' : '')); }
    if (how === 'rtl') document.documentElement.dir = 'rtl';
    if (how === 'large-text') { const sizes = new Map(); for (const e of document.querySelectorAll('body, body *')) sizes.set(e, parseFloat(style(e).fontSize)); for (const [e, s] of sizes) e.style.setProperty('font-size', s * 2 + 'px', 'important'); }
    return nodes.length; };

  window.__pageCheck = (what, arg) => M[what](arg);
})();
