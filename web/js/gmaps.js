// Google Maps for finding a building, used when the site has a Google Maps key (GOOGLE_MAPS_API_KEY on the server).
// Without a key, or if Google refuses it, Vachan keeps using the open map (OpenStreetMap, Overture, Photon).
// Only what was typed or tapped is sent to Google, never anything about the person.
let ready = null, bad = false, tok = null;
const F = ['displayName', 'formattedAddress', 'addressComponents', 'location', 'types', 'primaryTypeDisplayName', 'googleMapsURI'];
const ADDRESSY = ['street_address', 'premise', 'subpremise', 'route', 'plus_code', 'postal_code', 'sublocality', 'sublocality_level_1', 'sublocality_level_2', 'neighborhood', 'locality', 'political', 'geocode'];

function load(key) {
  return new Promise((ok, no) => {
    window.__vgm = () => ok(window.google.maps); window.gm_authFailure = () => { bad = true; document.dispatchEvent(new CustomEvent('vachan:gmaps-off')); };
    const s = document.createElement('script'); s.async = true; s.onerror = no;
    s.src = `https://maps.googleapis.com/maps/api/js?key=${encodeURIComponent(key)}&v=weekly&loading=async&region=IN&callback=__vgm`;
    document.head.append(s);
  });
}
/** Google Maps, or null when this site has no key or Google refused it. */
export function gmaps() { if (bad) return Promise.resolve(null); return ready ||= fetch('/api/config').then(r => r.json()).then(c => c.google ? load(c.google) : null).catch(() => null); }
export const gmapsOff = () => bad;

// One shape for a place, whether it came from Places or from the Geocoder.
function shape(comps, o) {
  const c = t => comps.find(x => x.types.includes(t)), v = t => c(t)?.longText || c(t)?.long_name || '';
  const area = v('sublocality_level_1') || v('sublocality') || v('neighborhood') || v('sublocality_level_2'), city = v('locality') || v('administrative_area_level_3') || v('administrative_area_level_2');
  return { ...o, area, city, state: v('administrative_area_level_1'), pin: v('postal_code'), street: [v('premise'), v('street_number'), v('route')].filter(Boolean).join(', ') };
}
async function details(place) {
  await place.fetchFields({ fields: F }); tok = null;   // the search session ends with one details call
  const types = place.types || [], named = place.displayName && !types.every(t => ADDRESSY.includes(t));
  return shape(place.addressComponents || [], { name: named ? place.displayName : '', address: place.formattedAddress || '', kind: place.primaryTypeDisplayName || '', types,
    at: [+place.location.lat().toFixed(6), +place.location.lng().toFixed(6)], url: place.googleMapsURI || '', id: place.id });
}

/** Google Maps' own suggestions for what was typed, in India. null means use the open map instead. */
export async function gsuggest(q) {
  const m = await gmaps(); if (!m) return null;
  const { AutocompleteSuggestion, AutocompleteSessionToken } = await m.importLibrary('places'); tok ||= new AutocompleteSessionToken();
  const { suggestions } = await AutocompleteSuggestion.fetchAutocompleteSuggestions({ input: q, includedRegionCodes: ['in'], region: 'in', sessionToken: tok });
  return suggestions.filter(s => s.placePrediction).slice(0, 8).map(s => { const p = s.placePrediction; return { k: 'g', id: p.placeId, name: p.mainText?.text || p.text.text, sub: p.secondaryText?.text || '', pred: p }; });
}
/** Everything Google has on a suggestion that was picked. */
export async function gpick(x) { const m = await gmaps(); const { Place } = await m.importLibrary('places'); return details(x.pred ? x.pred.toPlace() : new Place({ id: x.id })); }

/** A Google map around a spot, in satellite with labels. Tapping a named place gives its details; tapping anywhere else gives
 *  the address there, from the Geocoder. `done` gets the same shape as gpick, plus `tapped`. */
export async function gmap(el, at, done) {
  const m = await gmaps(); if (!m) return false;
  const [{ Map }, { Place }, { Geocoder }, { Marker }] = await Promise.all(['maps', 'places', 'geocoding', 'marker'].map(n => m.importLibrary(n)));
  el.innerHTML = '<div class="map gm"></div>';
  const map = new Map(el.firstChild, { center: { lat: at[0], lng: at[1] }, zoom: 19, mapTypeId: 'hybrid', tilt: 0, mapTypeControl: true, streetViewControl: false, fullscreenControl: true, clickableIcons: true, gestureHandling: 'greedy' });
  const geo = new Geocoder(); let mk = null;
  map.addListener('click', async e => {
    e.stop?.(); const p = e.latLng; mk?.setMap(null); mk = new Marker({ map, position: p });
    try {
      if (e.placeId) return done({ ...await details(new Place({ id: e.placeId })), tapped: true });
      const { results } = await geo.geocode({ location: p }), r = results[0];
      done(shape(r?.address_components || [], { name: '', address: r?.formatted_address || '', kind: '', types: r?.types || [], at: [+p.lat().toFixed(6), +p.lng().toFixed(6)], url: '', tapped: true }));
    } catch { done({ name: '', address: '', at: [+p.lat().toFixed(6), +p.lng().toFixed(6)], tapped: true }); }
  });
  return true;
}
