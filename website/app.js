{
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const views = $$('.view');
/* views: the hash names a page, a claim, a letter section or an evidence note; show the page that holds it */
function route() {
  const id = decodeURIComponent(location.hash.slice(1)), el = id && document.getElementById(id);
  const v = el ? el.closest('.view') : $('#home');
  views.forEach(x => x.classList.toggle('on', x === v));
  $$('.bar nav a').forEach(a => a.getAttribute('href') === '#' + v.id ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  $('#pop').hidden = true; closeHits();
  if (el && el !== v) {
    for (let d = el.closest('details'); d; d = d.parentElement.closest('details')) d.open = true;
    if (el.matches('[id^="n-"]')) $('details', el)?.setAttribute('open', '');
    if (el.matches('.lsec')) $('#jump').value = id;
    el.scrollIntoView();
  } else scrollTo(0, 0);
  const h = v.querySelector('h1'); document.title = v.id === 'home' || !h ? TITLE : h.textContent + ' · ' + TITLE;
}
const TITLE = document.title;
addEventListener('hashchange', route);
document.addEventListener('click', e => {          /* a second click on the same link still goes there */
  const a = e.target.closest('a[href^="#"]'); if (a && a.getAttribute('href') === location.hash) { e.preventDefault(); route(); }
});

/* verdict filter on the front page */
$$('.key button').forEach(b => b.onclick = () => {
  const on = b.getAttribute('aria-pressed') !== 'true', k = b.dataset.v;
  $$('.key button').forEach(x => x.setAttribute('aria-pressed', x === b && on));
  $$('.index li').forEach(li => li.hidden = on && li.dataset.v !== k);
  $$('.grid24 a').forEach(a => a.style.opacity = on && !a.classList.contains('v-' + k) ? .25 : 1);
});

/* search: accents, ʿayn, hamza and Arabic vowel signs are ignored */
const fold = s => s.normalize('NFD').replace(/[\u0300-\u036f\u0610-\u061a\u064b-\u065f\u0670\u0640ʿʾʼ'’‘]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').toLowerCase();
let pool; const q = $('#q'), hits = $('#hits');
const load = () => pool ??= $$('.entry').map(e => { const text = e.textContent.replace(/\s+/g, ' '); return { id: e.id, title: $('h2', e).textContent, v: $('.v', e)?.textContent || '', topic: $('h1', e.closest('.view')).textContent, text, f: fold(text) }; });
function closeHits() { hits.hidden = true; }
q.oninput = () => {
  const w = fold(q.value.trim()); if (w.length < 2) return closeHits();
  const ws = w.split(/\s+/), r = load().filter(p => ws.every(x => p.f.includes(x)));
  r.sort((a, b) => fold(b.title).includes(w) - fold(a.title).includes(w));
  const box = document.createElement('div'); box.className = 'wrap';
  const p = document.createElement('p'); p.textContent = r.length ? `${r.length} claim${r.length > 1 ? 's' : ''} mention “${q.value.trim()}”` : `Nothing found for “${q.value.trim()}”`; box.append(p);
  for (const h of r.slice(0, 40)) {
    const a = document.createElement('a'); a.href = '#' + h.id;
    const s = document.createElement('strong'); s.textContent = h.title;
    const m = document.createElement('small'); const i = Math.max(0, Math.round(h.f.indexOf(ws[0]) * h.text.length / h.f.length) - 60);
    m.textContent = `${h.topic} · ${h.v} · …${h.text.slice(i, i + 170)}…`; a.append(s, m); box.append(a);
  }
  hits.replaceChildren(box); hits.hidden = false;
};
q.onkeydown = e => { if (e.key === 'Escape') { q.value = ''; closeHits(); } if (e.key === 'Enter') $('#hits a')?.click(); };
document.addEventListener('click', e => { if (!e.target.closest('.bar')) closeHits(); });

/* the letter: language, section menu, highlights that open their claim */
const L = $('#letter'), setLv = v => { L.classList.remove('lv-both', 'lv-en', 'lv-ar'); L.classList.add('lv-' + v); $$('.seg button').forEach(b => b.setAttribute('aria-pressed', b.dataset.lv === v)); };
$$('.seg button').forEach(b => b.onclick = () => setLv(b.dataset.lv)); setLv(innerWidth < 760 ? 'en' : 'both');
$('#jump').onchange = e => { location.hash = e.target.value; };
const pop = $('#pop');
L.addEventListener('click', e => {
  const m = e.target.closest('mark.hl,del.rl,ins.rlfix'); if (!m) { if (!e.target.closest('#pop')) pop.hidden = true; return; }
  const ids = m.dataset.e.split(' ');
  pop.replaceChildren(...ids.map(id => { const a = document.createElement('a'), s = document.createElement('span'); a.href = '#' + id; a.className = CLAIMS[id][1]; s.className = 'v'; s.textContent = CLAIMS[id][2]; a.append(CLAIMS[id][0], document.createElement('br'), s); return a; }));
  pop.hidden = false; const r = m.getBoundingClientRect(), x = Math.min(Math.max(16, e.clientX - 40), innerWidth - pop.offsetWidth - 16);
  pop.style.left = x + 'px'; pop.style.top = scrollY + e.clientY + 16 + 'px';
});
L.addEventListener('mouseover', e => { const m = e.target.closest('mark.hl'); $$('mark.lit', L).forEach(x => x.classList.remove('lit')); if (m) $$(`mark.hl[data-n~="${m.dataset.n.split(' ')[0]}"]`, L).forEach(x => x.classList.add('lit')); });

/* citation table filter */
$$('.rt-f').forEach(c => c.onchange = () => { const on = $$('.rt-f').filter(x => x.checked).map(x => 'st-' + x.value); $$('#app-citations tbody tr').forEach(t => t.hidden = !on.some(k => t.classList.contains(k))); });
/* the list of claims is open on wide screens */
const wide = matchMedia('(min-width:62rem)'), sides = () => $$('.side details').forEach(d => d.open = wide.matches); wide.onchange = sides; sides();
const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { const a = $(`.side a[href="#${x.target.id}"]`); if (a) { $$('.side a').forEach(y => y.removeAttribute('aria-current')); a.setAttribute('aria-current', 'true'); } } }), { rootMargin: '-15% 0px -75% 0px' });
$$('.entry').forEach(e => io.observe(e));
const lo = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) $('#jump').value = x.target.id; }), { rootMargin: '-25% 0px -70% 0px' });
$$('.lsec').forEach(s => lo.observe(s));
route();
}
