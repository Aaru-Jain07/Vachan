import { W } from '../web/js/words.js'; import { readFileSync } from 'fs';
const app = readFileSync(new URL('../web/js/app.js', import.meta.url), 'utf8') + readFileSync(new URL('../web/js/paper.js', import.meta.url), 'utf8') + readFileSync(new URL('../web/js/tour.js', import.meta.url), 'utf8'), bad = [...app.matchAll(/\bt\('([a-z0-9_]+)'/gi)].filter(m => app[m.index + m[0].length] !== ' ' || app[m.index + m[0].length + 1] !== '+').map(m => m[1]).filter(k => !W[k]);
for (const m of app.matchAll(/\{ id: '(\w+)'/g)) for (const k of ['tr_' + m[1], 'tr_' + m[1] + 'h']) if (!W[k]) bad.push(k);
for (const k of ['w', 'c', 'f', 'b']) for (const x of ['tr_' + k, 'tr_' + k + 'p', 'tr_end_' + k]) if (!W[x]) bad.push(x);
for (const [k, v] of Object.entries(W)) { const h = v.map(s => (s.match(/\{\w+\}/g) || []).sort().join()); if (h[0] !== h[1] || h[0] !== h[2]) bad.push(k + ' holes'); }
if (bad.length) { console.error(bad); process.exit(1); } console.log(Object.keys(W).length, 'phrases in 3 languages ok');
// every other language: only known keys, and the same {holes} as English
import { M } from '../web/js/more.js';
const land = readFileSync(new URL('../web/js/landing.js', import.meta.url), 'utf8'), known = new Set([...Object.keys(W), ...Object.keys(M).map(k => k === 'q' ? 'mq' : k), ...[...land.matchAll(/^\s+(\w+): \['/gm)].map(m => m[1]), ...[...land.matchAll(/, (\w+): \['/g)].map(m => m[1])]);
const en = k => (W[k] || M[k === 'mq' ? 'q' : k] || [''])[0];
for (const code of ['gu', 'bn', 'ta', 'te', 'kn']) { const X = (await import(`../web/js/lang/${code}.js`)).default, b = [];
  for (const [k, v] of Object.entries(X)) { if (!k.startsWith('st:') && !known.has(k)) b.push(k); const e = en(k); if (e && (e.match(/\{\w+\}/g) || []).sort().join() !== (v.match(/\{\w+\}/g) || []).sort().join()) b.push(k + ' holes'); }
  if (b.length) { console.error(code, b); process.exit(1); } console.log(code, Object.keys(X).length, 'phrases ok'); }
