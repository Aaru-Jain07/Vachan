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

// Words that only say which side or part of an area ("Upper Govind Nagar", "Malad East"). The map often leaves them out.
const FILL = new Set(['upper', 'lower', 'east', 'west', 'north', 'south', 'new', 'old', 'near', 'opp', 'opposite', 'behind', 'off', 'road', 'rd', 'marg', 'lane', 'the']);
const key = s => words(s).filter(w => !FILL.has(w));

/** How well a found place fits what was typed. The place's own name counts most. `am` is how much of the typed area it matches. */
export function score(s, P) {
  const N = words(s.name), R = words([s.name, s.sub, s.g].join(' ')), C = words(P.core), A = key(P.area);
  const parts = P.area.split(/\s*,\s*/).map(key).filter(x => x.length), L = parts.length > 1 ? parts[parts.length - 1] : null;
  let am = A.length ? hit(A, R) / A.length : 1;
  if (L) am = hit(L, R) === L.length ? Math.max(am, .9) : P.wide ? Math.min(am, .4) : am;   // "…, Malad": a Govind Nagar outside Malad is another Govind Nagar
  const inArea = am >= .5;   // a place with the society's name, but in another town, is probably another society
  return { fit: (C.length ? 3 * hit(C, N) / C.length * (inArea ? 1 : .3) : 0) + (A.length ? 2 * hit(A, N) / A.length + am : 0) + hit([...C, ...A], R) * .1 + (A.length ? .3 * hit(words(P.area), N) / words(P.area).length : 0), am, cm: C.length ? hit(C, N) / C.length : 0 };   // the last part: 'Upper' in the name too breaks a tie
}

/** The searches to run: the name with its area, the area alone, each part of the area, and the area without words like Upper or East. */
export function asks(P) {
  const parts = P.area.split(/\s*,\s*/).filter(Boolean), bare = parts.map(x => key(x).join(' ')).filter(Boolean), last = parts.length > 1 ? parts[parts.length - 1] : '';
  return [...new Set([[P.core, P.area].filter(Boolean).join(' '), P.area, bare.join(' '), ...(parts.length > 1 ? parts : []), bare[0] && last && bare[0] + ' ' + key(last).join(' '), last && P.core + ' ' + last, P.core]
    .filter(x => x && x.trim().length > 2).map(x => x.trim()))].slice(0, 7);
}

/** Runs the searches and returns the places, best first. `one` asks the map for one query. */
export async function search(q, one) {
  const P = split(q), got = (await Promise.allSettled(asks(P).map(one))).flatMap(r => r.status === 'fulfilled' ? r.value : []);
  const U = got.filter((s, i, A) => A.findIndex(o => o.name === s.name && o.sub === s.sub && o.k === s.k) === i), parts = P.area.split(/\s*,\s*/).map(key).filter(x => x.length), last = parts.length > 1 ? parts[parts.length - 1] : null;
  P.wide = !!last && U.some(s => hit(last, words([s.name, s.sub, s.g].join(' '))) === last.length);   // the map knows the wider place typed last
  const L = U.map(s => ({ ...s, ...score(s, P) }));
  return { P, list: L.filter(s => s.fit > .4).sort((a, b) => b.fit - a.fit || b.am - a.am) };
}
