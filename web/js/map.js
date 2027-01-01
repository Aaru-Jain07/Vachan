// The map. All of India. Building outlines come from Overture Maps (OpenStreetMap, Google Open Buildings and Microsoft's
// building outlines), streets from OpenStreetMap. Search suggestions come from Photon, which reads OpenStreetMap.
// Nothing about a person is looked up: only the place that was typed or tapped.
import { M } from './more.js';
import { lang, inr, esc, li } from './words.js';
import { search } from './find.js';
const x = (k, o = {}) => li(M[k], k).replace(/\{(\w+)\}/g, (_, b) => o[b]);
const add = (tag, o) => new Promise((ok, no) => document.head.append(Object.assign(document.createElement(tag), o, { onload: ok, onerror: no })));
const lib = () => window.maplibregl ? Promise.resolve() : Promise.all([add('link', { rel: 'stylesheet', href: '/vendor/map.css' }), add('script', { src: '/vendor/map.js' }), add('script', { src: '/vendor/pmtiles.js' })]);
export const OVERTURE = 'https://overturemaps-extras-us-west-2.s3.us-west-2.amazonaws.com/tiles/2026-12-16.0/buildings.pmtiles';   // kept 60 days after each release; change with the next release
const INDIA = [68.1, 6.5, 97.5, 35.7], SRC = { OpenStreetMap: 'OpenStreetMap', 'Google Open Buildings': 'Google Open Buildings', 'Microsoft ML Buildings': 'Microsoft' };
const kind = p => p.osm_key === 'building' || p.type === 'house' ? 'b' : p.type === 'street' ? 's' : ['city', 'state', 'county'].includes(p.type) ? 'c' : 'a';
const deb = (f, ms) => { let h; return (...a) => { clearTimeout(h); h = setTimeout(() => f(...a), ms); }; };

/** One search of the open map, for exactly the words given. */
const one = async q => {
    let r; try { r = await fetch(`https://photon.komoot.io/api/?limit=20&bbox=${INDIA.join(',')}&q=${encodeURIComponent(q)}`).then(r => { if (!r.ok) throw 0; return r.json(); }); }
    catch { r = await fetch('/api/place', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ q }) }).then(r => { if (!r.ok) throw 0; return r.json(); }); }   // the same search, asked by our server
    return (r.features || []).filter(f => f.properties.countrycode === 'IN' && (f.properties.name || f.properties.street)).map(f => { const p = f.properties, k = kind(p); return { k, name: p.name || [p.housenumber, p.street].filter(Boolean).join(' '), sub: [p.street !== p.name && p.street, p.district || p.locality, p.city !== p.name && p.city].filter(Boolean).join(', '), g: [p.city || p.county, p.state].filter((v, i, A) => v && A.indexOf(v) === i).join(', ') || 'India', at: f.geometry.coordinates, ext: p.extent, pin: p.postcode || '' }; }).filter((s, i, A) => A.findIndex(o => o.name === s.name && o.sub === s.sub && o.k === s.k) === i);
};

/** Places in India that match what was typed: buildings, streets, areas and towns, best match first. */
export const find = q => search(q, one);
export const places = q => find(q).then(r => r.list);

export async function mapBox(el, D) {
  el.innerHTML = `<form class="find" autocomplete="off"><div class="combo"><input name="q" required placeholder="${x('ms')}" aria-label="${x('ms')}" role="combobox" aria-expanded="false" aria-controls="sugs" aria-autocomplete="list"><ul id="sugs" role="listbox" hidden></ul></div><button class="yes">${x('mb')}</button><button type="button" data-near>${x('mn')}</button><span role="status">${x('mz0')}</span></form><div class="map"></div><p class="mute small">${x('msrc')}</p>`;
  const st = el.querySelector('[role=status]'), box = el.querySelector('input'), list = el.querySelector('#sugs'), P = [...D.cases.map(c => ({ ...c, open: c.flats ? 'case' : '' })), ...D.papers.map(p => ({ ...p, area: D.spots[p.id][2], spot: D.spots[p.id][0], exact: D.spots[p.id][1], open: 'paper' }))];
  const bug = e => { if (/debug/.test(location.search)) st.textContent = 'Map: ' + (e?.message || e); };
  const pick = (name, place, fl, lat, lng) => { sessionStorage.setItem('pick', JSON.stringify({ name, place: String(place).slice(0, 60), fl: fl ? Math.min(40, fl) : 4, spot: [+(+lat).toFixed(5), +(+lng).toFixed(5)] })); location.href = '/app#new'; };
  // where the browser cannot draw a map: the place found, its details, and the same button
  const plain = async s => { const [lng, lat] = s.at; st.textContent = ''; flat.innerHTML = `<div class="spot"><h4>${esc(s.name)}</h4><p>${esc([s.sub, s.g].filter(Boolean).join(', '))}</p><p class="mute">…</p></div>`;
    let fl = 0, year = '', place = [s.sub, s.g].filter(Boolean).join(', ');
    try { const r = await fetch(`https://nominatim.openstreetmap.org/reverse?format=jsonv2&zoom=18&extratags=1&lat=${lat.toFixed(5)}&lon=${lng.toFixed(5)}&accept-language=${lang},en`).then(r => r.json()), e = r.extratags || {}; fl = +e['building:levels'] || 0; year = e.start_date || ''; place = r.display_name ? r.display_name.split(', ').slice(0, 5).join(', ') : place; } catch {}
    const rows = [x('mk_' + s.k), fl ? x('mf', { n: fl }) : s.k === 'b' ? x('mnf') : '', year ? x('myr', { y: esc(year) }) : ''].filter(Boolean);
    flat.innerHTML = `<div class="spot"><h4>${esc(s.name)}</h4><p>${esc(place)}</p><ul class="facts">${rows.map(r => `<li>${r}</li>`).join('')}</ul><p><button class="yes" data-use>${x('mu')}</button></p></div>`;
    flat.querySelector('[data-use]').onclick = () => pick(s.name, place, fl, lat, lng); };
  let map = null, ob = false, about = null, hit = () => null;
  const flat = el.querySelector('.map');
  try {
  await lib();
  const g = window.maplibregl, pm = window.pmtiles;
  if (pm && !g.__pm) { g.addProtocol('pmtiles', new pm.Protocol().tile); g.__pm = 1; }
  map = new g.Map({ container: el.querySelector('.map'), style: 'https://tiles.openfreemap.org/styles/liberty', bounds: INDIA, fitBoundsOptions: { padding: 10 }, maxBounds: [[60, 2], [104, 40]], pitch: 0, maxPitch: 65, attributionControl: { compact: true, customAttribution: '<a href="https://docs.overturemaps.org/attribution" target="_blank" rel="noopener">Overture Maps</a>' }, cooperativeGestures: true });
  map.addControl(new g.NavigationControl(), 'top-right'); window.vmap = map;
  const card = h => new g.Popup({ maxWidth: '310px', offset: 14 }).setHTML(h);
  for (const c of P) { const b = document.createElement('button'); b.className = 'pin'; b.title = c.name; b.setAttribute('aria-label', c.name); new g.Marker({ element: b, anchor: 'bottom' }).setLngLat([c.spot[1], c.spot[0]]).setPopup(card(`<h4>${esc(c.name)}</h4><p>${esc(c.area)}</p>${c.due ? `<p class="big">${inr(c.due)}</p>` : ''}<small>${x(c.exact ? 'me' : 'ma')}</small>${c.open ? `<p><a class="btn yes" href="/app#${c.open}=${c.id}">${x(c.open === 'case' ? 'mr' : 'mt')}</a></p>` : ''}<a href="${c.url}" target="_blank" rel="noopener">${esc(c.court || c.what)}</a>`)).addTo(map); b.onclick = () => map.easeTo({ center: [c.spot[1], c.spot[0]], zoom: c.exact ? 17 : 15, pitch: 50 }); }
  const osm = () => map.getStyle().layers.filter(l => l['source-layer'] === 'building').map(l => l.id), show = (ids, on) => ids.forEach(id => map.setLayoutProperty(id, 'visibility', on ? 'visible' : 'none'));
  map.on('load', () => {
    for (const l of map.getStyle().layers) { if (l.id === 'water') map.setPaintProperty(l.id, 'fill-color', '#b9c7bd'); if (l['source-layer'] === 'waterway' && l.type === 'line') map.setPaintProperty(l.id, 'line-color', '#b9c7bd'); if (l.type === 'fill-extrusion') { map.setPaintProperty(l.id, 'fill-extrusion-color', '#d9cbb3'); map.setPaintProperty(l.id, 'fill-extrusion-opacity', .95); } }
    if (pm) try {
      map.addSource('ob', { type: 'vector', url: 'pmtiles://' + OVERTURE });
      const H = ['max', 3, ['to-number', ['get', 'height'], 0], ['*', ['to-number', ['get', 'num_floors'], 0], 3.2]];   // no height on the public maps: drawn low and pale, never guessed tall
      map.addLayer({ id: 'ob', type: 'fill-extrusion', source: 'ob', 'source-layer': 'building', minzoom: 13, filter: ['!=', ['get', 'is_underground'], true], paint: { 'fill-extrusion-color': ['case', ['any', ['has', 'height'], ['has', 'num_floors']], '#d6c6aa', '#e9e2d4'], 'fill-extrusion-height': H, 'fill-extrusion-base': ['coalesce', ['get', 'min_height'], 0], 'fill-extrusion-opacity': .94 } });
      ob = true; show(osm(), false);
    } catch { ob = false; }
    map.addSource('mine', { type: 'geojson', data: { type: 'FeatureCollection', features: [] } }); map.addLayer({ id: 'mine', type: 'fill-extrusion', source: 'mine', paint: { 'fill-extrusion-color': '#b3302f', 'fill-extrusion-height': ['+', ['get', 'h'], .4], 'fill-extrusion-opacity': 1 } });
  });
  map.on('error', e => { if (e.sourceId === 'ob' && ob) { ob = false; map.getLayer('ob') && map.removeLayer('ob'); show(osm(), true); } });
  map.on('zoomend', () => { const z = map.getZoom(); st.textContent = x(z < 8 ? 'mz0' : z < 14.5 ? 'mz' : 'mz2'); });

  const mid = r => [r.reduce((a, p) => a + p[0], 0) / r.length, r.reduce((a, p) => a + p[1], 0) / r.length];
  about = async function (f, at) {
    const pr = f.properties || {}, G = f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.type === 'MultiPolygon' ? f.geometry.coordinates : [],
      far = p => { const c = map.project(mid(p[0])); return Math.hypot(c.x - at.x, c.y - at.y); }, one = G.sort((a, b) => far(a) - far(b))[0];
    const h = +pr.height || +pr.render_height || 0, floors = +pr.num_floors || (h > 6 ? Math.round(h / 3.1) : 0);
    if (one) map.getSource('mine')?.setData({ type: 'Feature', properties: { h: h || (floors ? floors * 3.2 : 3) }, geometry: { type: 'Polygon', coordinates: one } });
    const c = one ? mid(one[0]) : map.unproject(at).toArray(), [lng, lat] = c, pop = card('<p>…</p>').setLngLat(c).addTo(map);
    let name = pr['@name'] || '', place = '', lev = 0, year = '', use = '';
    try { const r = await fetch(`https://nominatim.openstreetmap.org/reverse?format=jsonv2&zoom=18&extratags=1&lat=${lat.toFixed(5)}&lon=${lng.toFixed(5)}&accept-language=${lang},en`).then(r => r.json()), a = r.address || {}, e = r.extratags || {};
      name ||= a.building || (['building', 'place'].includes(r.category) && r.name) || ''; place = [a.house_number, a.road, a.neighbourhood || a.suburb, a.city || a.town || a.village || a.county, a.state].filter(Boolean).join(', ');
      lev = +e['building:levels'] || 0; year = e.start_date || ''; use = r.category === 'building' && r.type !== 'yes' ? r.type : ''; } catch {}
    const fl = floors || lev, src = SRC[pr['@geometry_source']] || pr['@geometry_source'] || (ob ? '' : 'OpenStreetMap'), what = String(pr.class || use || '').replace(/_/g, ' ');
    const rows = [fl ? x('mf', { n: fl }) : x('mnf'), h ? x('mht', { n: Math.round(h) }) : '', what ? x('mty', { t: esc(what) }) : '', year ? x('myr', { y: esc(year) }) : '', src ? x('mso', { s: esc(src) }) : ''].filter(Boolean);
    pop.setHTML(`<h4>${esc(name || place.split(',').slice(0, 2).join(',') || x('mu'))}</h4><p>${esc(place)}</p><ul class="facts">${rows.map(r => `<li>${r}</li>`).join('')}</ul><p><button class="yes" data-use>${x('mu')}</button></p>`);
    pop.getElement().querySelector('[data-use]').onclick = () => pick(name, place, fl, lat, lng);
  };
  hit = p => map.queryRenderedFeatures(p, { layers: (ob ? ['ob'] : osm()).filter(id => map.getLayer(id)) })[0];
  map.on('click', e => { if (e.originalEvent.target.closest('.pin')) return; if (map.getZoom() < 14.5) { st.textContent = x('mz'); return; } const f = hit(e.point); if (f) return about(f, e.point);
    if (map.getZoom() < 16) return; const [lng, lat] = e.lngLat.toArray(), pop = card(`<h4>${x('mhere')}</h4><p>${x('mherep')}</p><p><button class="yes" data-use>${x('mhereb')}</button></p>`).setLngLat([lng, lat]).addTo(map);   // no outline drawn here: the pin can still go on this spot
    pop.getElement().querySelector('[data-use]').onclick = () => pick('', '', 0, lat, lng); });

  } catch (e) { map = null; flat.classList.add('none'); flat.innerHTML = `<p>${x('mo2')}</p>`; st.textContent = x('mz0'); bug(e); }
  // suggestions while typing, grouped by town or district
  let S = [], at = -1, asked = '';
  const shut = () => { list.hidden = true; box.setAttribute('aria-expanded', 'false'); at = -1; };
  const draw = () => {
    if (!S.length) return shut(); const by = {};
    S.forEach((s, i) => (by[s.g] ||= []).push([s, i]));
    list.innerHTML = Object.entries(by).map(([g, L]) => `<li class="grp" role="presentation">${esc(g)}</li>` + L.map(([s, i]) => `<li role="option" id="sg${i}" data-i="${i}" aria-selected="${i === at}"><span><b>${esc(s.name)}</b><small>${esc(s.sub)}</small></span><em class="k">${x('mk_' + s.k)}</em></li>`).join('')).join('');
    list.hidden = false; box.setAttribute('aria-expanded', 'true'); box.setAttribute('aria-activedescendant', at >= 0 ? 'sg' + at : '');
  };
  const look = places;
  const go = s => { shut(); box.value = s.name; st.textContent = x(s.k === 'b' ? 'mz2' : 'mz');
    if (!map) return plain(s);
    if (s.ext && s.k === 'c') map.fitBounds([[s.ext[0], s.ext[3]], [s.ext[2], s.ext[1]]], { padding: 20, pitch: 0 });
    else map.flyTo({ center: s.at, zoom: { b: 17.8, s: 16.4, a: 15.6, c: 12 }[s.k], pitch: s.k === 'c' ? 0 : 52 });
    if (s.k === 'b') map.once('idle', () => { const p = map.project(s.at), f = hit(p); if (f) about(f, p); });
  };
  box.addEventListener('input', deb(async () => { const q = box.value.trim(); if (q.length < 3) return shut(); asked = q; try { const R = await look(q); if (asked !== q) return; S = R; at = -1; draw(); st.textContent = S.length ? x('mz0b') : x('mx'); } catch { st.textContent = x('mo'); } }, 280));
  box.addEventListener('keydown', e => { if (list.hidden || !S.length) return; if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); at = (at + (e.key === 'ArrowDown' ? 1 : -1) + S.length) % S.length; draw(); } else if (e.key === 'Escape') shut(); });
  box.addEventListener('blur', () => setTimeout(shut, 180));
  list.addEventListener('mousedown', e => { const li = e.target.closest('[data-i]'); if (li) { e.preventDefault(); go(S[+li.dataset.i]); } });
  el.querySelector('form').onsubmit = async e => { e.preventDefault(); if (at >= 0 && S[at]) return go(S[at]); const q = box.value.trim(); st.textContent = '…';
    try { if (!S.length || asked !== q) { S = await look(q); asked = q; } if (S[0]) return go(S[0]);
      const r = await fetch('https://nominatim.openstreetmap.org/search?format=jsonv2&countrycodes=in&limit=1&q=' + encodeURIComponent(q)).then(r => r.json());
      if (!r[0]) return st.textContent = x('mx'); if (!map) return plain({ k: 'a', name: r[0].name || q, sub: r[0].display_name, g: '', at: [+r[0].lon, +r[0].lat] }); map.flyTo({ center: [+r[0].lon, +r[0].lat], zoom: ['building', 'amenity'].includes(r[0].category) ? 17.6 : 15.6, pitch: 50 }); st.textContent = x('mz'); } catch { st.textContent = x('mo'); } };
  el.querySelector('[data-near]').onclick = () => navigator.geolocation?.getCurrentPosition(p => map ? map.flyTo({ center: [p.coords.longitude, p.coords.latitude], zoom: 17, pitch: 50 }) : st.textContent = x('mo2'), () => { st.textContent = x('mx'); });
}

// The middle of an outline, and the outline of a tapped building nearest the tap.
const centre = r => [r.reduce((a, p) => a + p[0], 0) / r.length, r.reduce((a, p) => a + p[1], 0) / r.length];
const nearest = (map, f, at) => { const G = f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.type === 'MultiPolygon' ? f.geometry.coordinates : [];
  return G.sort((a, b) => { const A = map.project(centre(a[0])), B = map.project(centre(b[0])); return Math.hypot(A.x - at.x, A.y - at.y) - Math.hypot(B.x - at.x, B.y - at.y); })[0]; };

/** A small map around one place, to tap the exact building. Every outline the open maps have is drawn flat, like a street map,
 *  small homes too, and a satellite view shows the roofs. Where no outline is drawn, the tap puts the pin on that spot.
 *  `done` gets { spot: [lat, lng], fl, outline }. */
const SAT = 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}';
export async function pinMap(el, at, done) {
  el.innerHTML = `<div class="pmtop"><button type="button" class="q" data-sat aria-pressed="false">${x('msat')}</button></div><div class="map"></div><p class="mute small" role="status">${x('mpin')}</p>`;
  const box = el.querySelector('.map'), st = el.querySelector('[role=status]'), sb = el.querySelector('[data-sat]');
  try {
    await lib(); const g = window.maplibregl, pm = window.pmtiles; if (pm && !g.__pm) { g.addProtocol('pmtiles', new pm.Protocol().tile); g.__pm = 1; }
    const map = new g.Map({ container: box, style: 'https://tiles.openfreemap.org/styles/liberty', center: at, zoom: 18, pitch: 0, maxPitch: 0, dragRotate: false, maxBounds: [[60, 2], [104, 40]],
      attributionControl: { compact: true, customAttribution: '<a href="https://docs.overturemaps.org/attribution" target="_blank" rel="noopener">Overture Maps</a> · Satellite: Esri, Maxar, Earthstar Geographics' } });
    map.addControl(new g.NavigationControl({ showCompass: false }), 'top-right'); let mk = null, sat = false;
    const osm = () => map.getStyle().layers.filter(l => l['source-layer'] === 'building').map(l => l.id);
    const L = () => ['ob-fill', ...osm()].filter(id => map.getLayer(id));
    map.on('load', () => {
      const first = map.getStyle().layers.find(l => l.type === 'symbol')?.id;   // buildings go under the street names
      map.addSource('sat', { type: 'raster', tiles: [SAT], tileSize: 256, maxzoom: 19 }); map.addLayer({ id: 'sat', type: 'raster', source: 'sat', layout: { visibility: 'none' } }, first);
      osm().forEach(id => { if (map.getLayer(id).type === 'fill-extrusion') map.setLayoutProperty(id, 'visibility', 'none'); });   // flat, like a street map: no 3D blocks to hide small homes
      if (pm) try {
        map.addSource('ob', { type: 'vector', url: 'pmtiles://' + OVERTURE });
        map.addLayer({ id: 'ob-fill', type: 'fill', source: 'ob', 'source-layer': 'building', minzoom: 14, filter: ['!=', ['get', 'is_underground'], true], paint: { 'fill-color': '#ddd1bf', 'fill-opacity': .95 } }, first);
        map.addLayer({ id: 'ob-line', type: 'line', source: 'ob', 'source-layer': 'building', minzoom: 14, filter: ['!=', ['get', 'is_underground'], true], paint: { 'line-color': '#8d7c68', 'line-width': ['interpolate', ['linear'], ['zoom'], 14, .3, 18, 1.1, 20, 1.6] } }, first);
      } catch { /* the street map's own buildings still show */ }
      map.addSource('mine', { type: 'geojson', data: { type: 'FeatureCollection', features: [] } });
      map.addLayer({ id: 'mine', type: 'fill', source: 'mine', paint: { 'fill-color': '#b3302f', 'fill-opacity': .85 } }); map.addLayer({ id: 'mine-line', type: 'line', source: 'mine', paint: { 'line-color': '#fff', 'line-width': 2 } });
    });
    sb.onclick = () => { sat = !sat; sb.setAttribute('aria-pressed', sat); sb.textContent = x(sat ? 'mmap' : 'msat'); if (!map.getLayer('sat')) return;
      map.setLayoutProperty('sat', 'visibility', sat ? 'visible' : 'none');
      if (map.getLayer('ob-fill')) { map.setPaintProperty('ob-fill', 'fill-opacity', sat ? .12 : .95); map.setPaintProperty('ob-line', 'line-color', sat ? '#ffe9a8' : '#8d7c68'); } };
    map.on('click', e => {
      const f = map.queryRenderedFeatures([[e.point.x - 3, e.point.y - 3], [e.point.x + 3, e.point.y + 3]], { layers: L() })[0], one = f && nearest(map, f, e.point), pr = f?.properties || {};
      const h = +pr.height || +pr.render_height || 0, fl = +pr.num_floors || (h > 6 ? Math.round(h / 3.1) : 0), c = one ? centre(one[0]) : e.lngLat.toArray();
      map.getSource('mine')?.setData(one ? { type: 'Feature', properties: {}, geometry: { type: 'Polygon', coordinates: one } } : { type: 'FeatureCollection', features: [] });
      mk?.remove(); mk = new g.Marker({ color: '#9a2a2c' }).setLngLat(c).addTo(map);
      st.textContent = x(one ? 'mpin_b' : sat ? 'mpin_r' : 'mpin_s'); done({ spot: [+c[1].toFixed(5), +c[0].toFixed(5)], fl, outline: !!one, name: pr['@name'] || '', kind: String(pr.class || '').replace(/_/g, ' ') });
    });
  } catch { box.classList.add('none'); box.innerHTML = `<p>${x('mo3')}</p>`; st.textContent = ''; sb.remove(); el.parentElement?.querySelector('h3')?.remove(); }
}
