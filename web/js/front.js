// The front of the society's building. One window is one home: it lights up when the promises to that family are kept.
import { t, esc } from './words.js';
export const SIGN = { ok: 'M-5 0l3.5 4 7-8', ask: 'M-3-2.500a3 3 0 1 1 4.500 2.600c-1.300.8-1.500 1.200-1.500 2.400M0 5.500v.6', said: 'M-5-1h6M-5 3h4M3-1l2 2-2 2', red: 'M-4-4l8 8M4-4l-8 8', wait: 'M-4 0h8', pin: 'M0 7.500C-3.500 3-5 .5-5-2.500a5 5 0 0 1 10 0C5 .5 3.500 3 0 7.500zM0-4.500a2 2 0 1 0 .1 0' };
export function front(F, { sel, w = 78, h = 74 } = {}) {
  const fl = [...new Set(F.map(f => f.floor))].sort((a, b) => b - a), per = Math.max(...fl.map(n => F.filter(f => f.floor === n).length)), W = Math.max(per * w, 220) + 56, top = 62, H = top + fl.length * h + 40; let o = '';
  const brick = (x, y, a, b, c) => `<rect x="${x}" y="${y}" width="${a}" height="${b}" class="${c}"/>`;
  o += `<g class="roof">${brick(44, top - 34, 44, 34, 'fw2')}${brick(W - 104, top - 30, 26, 30, 'tank')}${brick(W - 72, top - 30, 26, 30, 'tank')}<path class="ln" d="M${W / 2} ${top - 8}V14M${W / 2 - 14} 20h28M${W / 2 - 10} 27h20M${W / 2 - 6} 34h12"/></g>` + brick(16, top - 10, W - 32, 12, 'band') + brick(24, top, W - 48, H - top - 28, 'fw');
  fl.forEach((n, r) => {
    const L = F.filter(f => f.floor === n), y = top + r * h, x0 = (W - L.length * w) / 2; o += brick(20, y + h - 5, W - 40, 5, 'band');
    L.forEach((f, i) => {
      const x = x0 + i * w, a = 15, ww = w - 30, wh = h - 32, on = f.id === sel; o += `<g class="win ${f.s}${on ? ' on' : ''}" role="button" tabindex="0" data-flat="${f.id}" aria-label="${esc(t('r_flat', { n: f.no }))}: ${esc(t('w_' + f.s))}"${on ? ' aria-current="true"' : ''}><rect x="${x + 2}" y="${y + 2}" width="${w - 4}" height="${h - 8}" class="hit"/>`
        + `<rect x="${x + a - 5}" y="${y + 6}" width="${ww + 10}" height="4" class="shade"/><rect x="${x + a}" y="${y + 12}" width="${ww}" height="${wh}" class="glass"/><path class="cur" d="M${x + a} ${y + 12}h${ww * .3}q-2 ${wh / 2}-${ww * .16} ${wh}H${x + a}zM${x + a + ww} ${y + 12}h-${ww * .3}q2 ${wh / 2} ${ww * .16} ${wh}h${ww * .14}z"/><path class="bar" d="M${x + a + ww / 2} ${y + 12}v${wh}M${x + a} ${y + 12 + wh * .36}h${ww}"/><rect x="${x + a}" y="${y + 12}" width="${ww}" height="${wh}" class="fr"/><rect x="${x + a - 4}" y="${y + 12 + wh}" width="${ww + 8}" height="4" class="band"/>`
        + `<g transform="translate(${x + a + ww} ${y + 14})"><circle r="8.500" class="dot"/><path d="${SIGN[f.s]}" transform="scale(.8)" class="sg"/></g><text x="${x + w / 2}" y="${y + h - 9}" class="no">${esc(f.no)}</text></g>`;
    });
  });
  const g = H - 28; return `<svg class="front" viewBox="0 0 ${W} ${H}" role="group" aria-label="${esc(t('r_pick'))}">${o}<path class="ln" d="M4 ${g}H${W - 4}"/>${brick(W / 2 - 15, g - 0, 30, 0, 'door')}<path class="tree" d="M10 ${g}v-46M10 ${g - 40}q-14-6-8-22 4-16 18-8 12 6 4 22-4 10-14 8"/></svg>`;
}
