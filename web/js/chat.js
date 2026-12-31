// Ask Vachan about redevelopment in general: the steps, the rules and the real cases. Used on the landing page and the start page.
import { t, lang, esc, SPEECH } from './words.js';
const api = (q) => fetch('/api/help', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ q, lang }) }).then(r => r.ok ? r.json() : Promise.reject(r));
let C = [], H = null;
const body = () => C.map(c => c.q ? `<p class="qn">${esc(c.q)}</p>` : `<div class="an${c.err ? ' err' : ''}"><p>${esc(c.a)}</p>${c.src?.length ? `<p class="sr">${c.src.map(s => t('ch_src', { p: esc(s.point) })).join(' · ')}${c.url ? ` <a href="${esc(c.url)}" target="_blank" rel="noopener">${t('ch_read')}</a>` : ''}</p>` : ''}${c.ai ? `<small>${t('ch_ai')}</small>` : ''}${'speechSynthesis' in window && !c.err ? `<button class="q" data-chear="${esc(c.a)}">${t('a_say')}</button>` : ''}</div>`).join('')
  || `<p class="mute">${t('ch_p')}</p>` + [1, 2, 3].map(i => `<button class="sug" data-cq="${esc(t('ch_' + i))}">${t('ch_' + i)}</button>`).join('');
export function helpChat() {
  if (H) return H;
  const b = Object.assign(document.createElement('button'), { className: 'askb hb', innerHTML: `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>${t('ch_btn')} <span class="ai">AI</span>` });
  const d = Object.assign(document.createElement('dialog'), { id: 'hchat' });
  const draw = () => { d.innerHTML = `<header><h2>${t('ch_h')}</h2><button class="q" data-cclose aria-label="${t('back')}">✕</button></header><div class="chat" aria-live="polite">${body()}</div><form class="line"><input name="q" placeholder="${t('ch_ph')}" aria-label="${t('ch_h')}" maxlength="300" autocomplete="off">${window.SpeechRecognition || window.webkitSpeechRecognition ? `<button type="button" class="q" data-cmic>${t('a_mic')}</button>` : ''}<button class="yes">${t('t_send')}</button></form><p class="mute small">${t('adv')}</p>`; const c = d.querySelector('.chat'); c.scrollTop = c.scrollHeight; };
  const ask = async q => { q = String(q || '').trim(); if (!q) return; C.push({ q }); C.push({ a: '…' }); draw(); try { C[C.length - 1] = await api(q); } catch { C[C.length - 1] = { a: t('ch_err'), err: 1 }; } draw(); d.querySelector('input')?.focus(); };
  b.onclick = () => { draw(); d.showModal(); d.querySelector('input').focus(); };
  d.addEventListener('click', e => { const x = e.target.closest('button'); if (e.target === d || x?.dataset.cclose != null) return d.close(); if (!x) return; if (x.dataset.cq) ask(x.dataset.cq);
    if (x.dataset.chear) { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(x.dataset.chear); u.lang = SPEECH[lang]; speechSynthesis.speak(u); }
    if (x.dataset.cmic != null) { const S = window.SpeechRecognition || window.webkitSpeechRecognition, r = new S(); r.lang = SPEECH[lang]; x.textContent = t('a_hear'); r.onresult = y => ask(y.results[0][0].transcript); r.onend = () => { x.textContent = t('a_mic'); }; r.start(); } });
  d.addEventListener('submit', e => { e.preventDefault(); const q = new FormData(e.target).get('q'); ask(q); });
  document.body.append(b, d);
  return H = { redraw() { b.innerHTML = b.innerHTML.replace(/<\/svg>.*<span/, `</svg>${t('ch_btn')} <span`); if (d.open) draw(); }, el: b };
}
