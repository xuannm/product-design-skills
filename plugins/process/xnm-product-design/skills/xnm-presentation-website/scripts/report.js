// One section at a time with its own address, two languages, pictures that open large.
{
  const D = JSON.parse(document.getElementById('data').textContent), all = s => [...document.querySelectorAll(s)], side = document.getElementById('side'), main = document.querySelector('main'), big = document.getElementById('big'), menu = document.getElementById('menu'), parts = all('section');
  let lang = 0; const store = {get() { try { return localStorage.getItem('report-lang'); } catch { return null; } }, set(v) { try { localStorage.setItem('report-lang', v); } catch { /* private window */ } }};
  const at = () => Math.max(0, parts.findIndex(p => p.id === location.hash.slice(1))), shut = () => { side.classList.remove('on'); menu.setAttribute('aria-expanded', 'false'); };
  function show() { const i = at(); parts.forEach((p, k) => p.classList.toggle('now', k === i)); all('#side a').forEach(a => { if (a.hash.slice(1) === parts[i].id) { a.setAttribute('aria-current', 'page'); a.scrollIntoView({block: 'nearest'}); } else a.removeAttribute('aria-current'); }); all('[data-near]').forEach(b => { b.hidden = !parts[i + +b.dataset.near]; }); main.scrollTo({top: 0, behavior: 'instant'}); shut(); }
  function speak(n) { lang = n; store.set(D.langs[n]); document.documentElement.lang = D.langs[n]; document.title = D.title[n]; const w = D.words[D.langs[n]]; all('[data-t]').forEach(x => { x.textContent = w[+x.dataset.t]; }); all('[data-lang]').forEach(b => b.setAttribute('aria-pressed', +b.dataset.lang === n)); }
  addEventListener('hashchange', show);
  document.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) { if (!side.contains(e.target)) shut(); return; } if (b.dataset.lang) speak(+b.dataset.lang); else if (b.dataset.near) location.hash = parts[at() + +b.dataset.near].id; else if (b === menu) menu.setAttribute('aria-expanded', side.classList.toggle('on')); else if (b.matches('.shot')) { big.querySelector('div').replaceChildren(b.querySelector('img').cloneNode()); big.showModal(); } else if (big.contains(b)) big.close(); });
  big.addEventListener('click', e => { if (e.target.tagName !== 'IMG') big.close(); });
  addEventListener('keydown', e => { if (e.target.closest('input,textarea') || big.open || e.ctrlKey || e.metaKey || e.altKey) return; const s = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (s && parts[at() + s]) location.hash = parts[at() + s].id; });
  const wish = D.langs.indexOf(store.get()); if (wish > 0) speak(wish); show();
}
