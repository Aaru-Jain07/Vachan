// Reading what someone types to find their building: "mangalam CHS,Upper Govind Nagar", "Sai Krupa society Sanpada", "shanti aptmts, kothrud".
// Society names are rarely on the open map, so we search the name, the area and both together, then rank what comes back by how
// closely it matches the words typed, allowing a letter or two of spelling difference.
const SOC = /\b(?:c\.?\s?h\.?\s?s\.?(?:\s?ltd\.?)?|co-?op(?:erative)?\.?|housing|society|soc\.?|apartments?|apts?|aptmts?|bldg\.?|building|towers?|wing|residency|ltd\.?|limited|plot|no\.?)(?=\s|$|,)/gi;
const cap = s => s.replace(/\s+/g, ' ').trim().replace(/(^|\s)([a-z])(?=[a-z]*)/g, (m, a, b) => a + b.toUpperCase()).replace(/\bchs\b/gi, 'CHS');
const words = s => s.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9\u0900-\u0dff ]+/g, ' ').split(/\s+/).filter(w => w.length > 1);

/** Splits what was typed into the society's own name and the area it is in. */
export function split(q) {
  const t = String(q || '').replace(/\s+/g, ' ').trim(), parts = t.split(/\s*[,;|]\s*|\s+-\s+/).map(s => s.trim()).filter(Boolean);
  let name = parts[0] || '', area = parts.slice(1).join(', ');
  if (parts.length < 2) { const m = t.match(/^(.*?\b(?:chs|society|apartments?|apts|aptmts?|building|bldg|towers?|residency)\b\.?)\s+(.+)$/i); if (m) { name = m[1]; area = m[2]; } }
  const core = name.replace(SOC, ' ').replace(/\s+/g, ' ').trim();
  return { name: cap(name), area: cap(area), core, soc: core !== name.trim() || !!area };
}

/** True when two words are the same but for one letter (two for long words): "mangalm" and "mangalam". */
export function near(a, b) {
  if (a === b) return true; if (Math.min(a.length, b.length) < 4) return false; const k = a.length > 7 ? 2 : 1; if (Math.abs(a.length - b.length) > k) return false;
  let p = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) { const c = [i]; for (let j = 1; j <= b.length; j++) c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = c; }
  return p[b.length] <= k;
}
const hit = (T, R) => T.filter(t => R.some(r => r === t || near(t, r) || (t.length > 4 && r.startsWith(t)))).length;

/** How well a found place fits what was typed. The place's own name counts most. */
export function score(s, P) {
  const N = words(s.name), R = words([s.name, s.sub, s.g].join(' ')), C = words(P.core), A = words(P.area);
  const inArea = !A.length || hit(A, R) > 0;   // a place with the society's name, but in another town, is probably another society
  return (C.length ? 3 * hit(C, N) / C.length * (inArea ? 1 : .3) : 0) + (A.length ? 2 * hit(A, N) / A.length + hit(A, R) / A.length : 0) + hit([...C, ...A], R) * .1;
}

/** Runs the searches and returns the places, best first. `one` asks the map for one query. */
export async function search(q, one) {
  const P = split(q), Q = [...new Set([[P.core, P.area].filter(Boolean).join(' '), P.area, P.core].filter(x => x.length > 2))];
  const got = (await Promise.allSettled(Q.map(one))).flatMap(r => r.status === 'fulfilled' ? r.value : []);
  const L = got.filter((s, i, A) => A.findIndex(o => o.name === s.name && o.sub === s.sub && o.k === s.k) === i).map(s => ({ ...s, fit: score(s, P) }));
  return { P, list: L.filter(s => s.fit > .4).sort((a, b) => b.fit - a.fit) };
}
