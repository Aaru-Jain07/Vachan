// Guided tours. Three short ones, one for each side. A step ticks only when the building's own record shows it was done,
// however the visitor did it. Tapping a step opens the right screen as the right person.
import { t, esc } from './words.js';

const read = (L, s) => s.find((e, i) => i >= s.from && e.do === 'terms' && Object.values(e.d || {}).some(x => x && x.ok === false)),
  checked = (L, s) => s.find((e, i) => i >= s.from && e.do === 'terms' && Object.values(e.d || {}).some(x => x && x.ok === true));
const TOURS = {
  // the whole loop, in the order real life goes. 'at' is what to press, lit up on the screen
  w: [
    { id: 'w1', role: 'c', tab: 'sign', fill: true, at: '[data-paste]', done: read },
    { id: 'w2', role: 'c', tab: 'sign', at: '[data-okay]', done: checked },
    { id: 'w3', role: 'c', tab: 'move', at: '.checks', done: (L, s) => s.find((e, i) => i >= s.from && e.do === 'ready' && e.d.on) },
    { id: 'w4', role: 'f', tab: 'rent', at: '[data-do=got],[data-do=no]', done: (L, s) => s.find((e, i) => i >= s.from && e.by === 'f' && (e.do === 'got' || e.do === 'no' || e.do === 'many')) },
    { id: 'w5', role: 'f', tab: 'rent', ask: true, at: '#ask input', done: (L, s, x) => x.chat.some(c => c.a && !c.err) },
    { id: 'w6', role: 'b', tab: 'rent', mine: true, at: '[data-do=said]', done: (L, s) => s.find((e, i) => i >= s.from && e.do === 'said') },
    { id: 'w7', role: 'c', tab: 'file', at: '[data-paperopen]', done: (L, s, x) => x.opened },
  ],
  c: [
    { id: 'c1', role: 'c', tab: 'sign', fill: true, done: (L, s) => s.find((e, i) => i >= s.from && e.do === 'terms' && Object.values(e.d || {}).some(x => x && x.ok === false)) },
    { id: 'c2', role: 'c', tab: 'sign', done: (L, s) => s.find((e, i) => i >= s.from && e.do === 'terms' && Object.values(e.d || {}).some(x => x && x.ok === true)) },
    { id: 'c3', role: 'c', tab: 'move', done: (L, s) => s.find((e, i) => i >= s.from && e.do === 'ready' && e.d.on) },
  ],
  f: [
    { id: 'f1', role: 'f', tab: 'rent', done: (L, s) => s.find((e, i) => i >= s.from && e.by === 'f' && (e.do === 'got' || e.do === 'no' || e.do === 'many')) },
    { id: 'f2', role: 'f', tab: 'rent', ask: true, done: (L, s, x) => x.chat.some(c => c.a && !c.err) },
    { id: 'f3', role: 'f', tab: 'rent', done: (L, s, x) => (x.book.flats.find(f => f.id === x.me) || {}).real > 0 },
  ],
  b: [
    { id: 'b1', role: 'b', tab: 'rent', mine: true, done: (L, s) => s.find((e, i) => i >= s.from && e.do === 'said') },
    { id: 'b2', role: 'f', tab: 'rent', done: (L, s) => s.find((e, i) => i >= s.from && e.by === 'f' && e.do === 'got' && s.some((x, j) => j >= s.from && j < i && x.do === 'said' && x.flat === e.flat && x.d.k === e.d.k && x.d.m === e.d.m)) },
    { id: 'b3', role: 'b', tab: 'build', done: (L, s) => s.find((e, i) => i >= s.from && e.do === 'stage' && e.by === 'b') },
  ],
};
const mem = { get: (k, d) => { try { return JSON.parse(localStorage.getItem('vachan-tour-' + k)) ?? d; } catch { return d; } }, set: (k, v) => { try { localStorage.setItem('vachan-tour-' + k, JSON.stringify(v)); } catch { /* private window */ } } };
let X = null, el = null, small = false;

/** Which steps are done. Ticks stay once the record has shown them, so a later screen change does not undo them. */
function state(k) {
  const run = mem.get('run', {}), r = run[k]; if (!r || !X?.book || r.id !== X.book.id) return null;
  const L = X.book.log, s = L.slice(), got = new Set(r.got || []);
  s.from = r.from; for (const st of TOURS[k]) if (!got.has(st.id) && st.done(L, s, X)) got.add(st.id);
  r.got = [...got]; run[k] = r; mem.set('run', run); return r;
}
function begin(k) { const run = mem.get('run', {}); run[k] = { id: X.book.id, from: X.book.log.length, got: [] }; mem.set('run', run); mem.set('on', k); small = false; go(TOURS[k][0]); paint(); setTimeout(() => light(TOURS[k][0], true), 500); }
function go(st) { document.dispatchEvent(new CustomEvent('vachan:go', { detail: { role: st.role, tab: st.tab, mine: st.mine, ask: st.ask, fill: st.fill } })); }

function paint() {
  if (!X?.practice) { el?.remove(); el = null; return; }
  if (!el) { el = document.createElement('div'); el.className = 'tour'; el.setAttribute('role', 'region'); el.setAttribute('aria-label', t('tr_h')); document.body.append(el); new ResizeObserver(() => document.documentElement.style.setProperty('--tourh', el.offsetHeight + 'px')).observe(el); }
  const k = mem.get('on', ''), r = k && state(k);
  if (!k || !r) { el.className = 'tour pick' + (mem.get('shut', innerWidth < 720) ? ' shut' : '');
    el.innerHTML = mem.get('shut', innerWidth < 720) ? `<button class="tb" data-topen>${t('tr_h')}</button>` : `<header><b>${t('tr_h')}</b><button class="q" data-tshut aria-label="${t('tr_close')}">✕</button></header><button class="yes tmain" data-tour="w"><b>${t('tr_w')}</b><small>${t('tr_wp')}</small></button><p class="mute">${t('tr_short')}</p><div class="tp">${['c', 'f', 'b'].map(x => `<button data-tour="${x}"><b>${t('tr_' + x)}</b><small>${t('tr_' + x + 'p')}</small></button>`).join('')}</div>`; return; }
  const S = TOURS[k], got = new Set(r.got), cur = S.find(s => !got.has(s.id)), n = got.size, all = n === S.length;
  el.className = 'tour' + (small ? ' small' : '');
  el.innerHTML = `<header><button class="tb" data-tsmall aria-expanded="${!small}"><b>${t('tr_' + k)}</b><span>${all ? t('tr_done') : t('tr_of', { a: n, b: S.length })}</span></button><button class="q" data-tend aria-label="${t('tr_close')}">✕</button></header>`
    + `<ol>${S.map((s, i) => `<li class="${got.has(s.id) ? 'ok' : s === cur ? 'now' : ''}"><button data-tstep="${i}"><i aria-hidden="true"></i><span><b>${t('tr_' + s.id)}</b>${s === cur ? `<small>${t('tr_' + s.id + 'h')}</small>` : ''}</span></button>${s === cur && s.fill && X.paper?.words && X.tab === 'sign' && X.role === 'c' ? `<button class="yes fill" data-tfill>${t('tr_fill')}</button>` : ''}${s === cur && (s.role !== X.role || s.tab !== X.tab) ? `<button class="yes fill" data-tstep="${i}">${t('tr_here')} ›</button>` : ''}</li>`).join('')}</ol>`
    + (all ? `<p class="good">${t('tr_end_' + k)}</p><div class="tp2">${['w', 'c', 'f', 'b'].filter(x => x !== k).map(x => `<button data-tour="${x}">${t('tr_' + x)}</button>`).join('')}</div>` : '');
  light(cur);
}
/** Puts a glow on the thing to press for the current step, when that screen is open. */
function light(st, scroll) {
  document.querySelectorAll('.here').forEach(e => e.classList.remove('here'));
  if (!st?.at || st.role !== X?.role || st.tab !== X?.tab) return; requestAnimationFrame(() => { const e = document.querySelector(st.at); if (!e) return; e.classList.add('here'); if (scroll) e.scrollIntoView({ block: 'center', behavior: 'smooth' }); });
}

document.addEventListener('vachan:drawn', e => { X = e.detail; paint(); });
document.addEventListener('click', e => {
  const b = e.target.closest('[data-tour],[data-tstep],[data-tend],[data-tshut],[data-topen],[data-tsmall],[data-tfill]'); if (!b || !el?.contains(b)) return; const d = b.dataset;
  if ('tour' in d) { if (d.tour === 'w' && !X.paper?.words) { location.hash = 'tour=w'; return; } return begin(d.tour); }
  if ('tstep' in d) { const k = mem.get('on', ''), st = TOURS[k][+d.tstep]; if (innerWidth < 720) small = true; go(st); return setTimeout(() => light(st, true), 400); }
  if ('tend' in d) { mem.set('on', ''); return paint(); }
  if ('tshut' in d) { mem.set('shut', true); return paint(); }
  if ('topen' in d) { mem.set('shut', false); return paint(); }
  if ('tsmall' in d) { small = !small; return paint(); }
  if ('tfill' in d) { const box = document.querySelector('[data-paste]'); if (!box || !X.paper?.words) return; box.value = X.paper.words; box.scrollIntoView({ block: 'center' }); document.querySelectorAll('.here').forEach(e => e.classList.remove('here')); document.querySelector('[data-read]')?.classList.add('here'); document.querySelector('[data-read]')?.focus({ preventScroll: true }); }
});
/** Opened from a link like /app#try?tour=c */
export function want(k) { if (TOURS[k]) mem.set('want', k); }
document.addEventListener('vachan:drawn', () => { const k = mem.get('want', ''); if (k && X?.practice && X.book) { mem.set('want', ''); begin(k); } });
export const STEPS = TOURS;
