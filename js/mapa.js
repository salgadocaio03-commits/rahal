// Rahal: mapa de papel. Só mostra o que já foi descoberto (grade de 4x4 tiles), com nomes de lugares e,
// depois do mirante, a direção dos três gigantes escrita na borda.
import { TS, MW, MH, hash, clamp } from './core.js?v=0.4.0';
import { BUILDINGS, PLACES, GIANTS, roadY, ROAD_X0, MINE } from './lugares.js?v=0.4.0';
import { K } from './terreno.js?v=0.4.0';

export const DC = 4;                       // tamanho da célula de descoberta, em tiles
export const DW = MW / DC, DH = MH / DC;
export const disc = new Uint8Array(DW * DH);
// skipMine: quem está do lado de fora não descobre os túneis de dentro da montanha
const inMineCell = (x, y) => (x + .5) * DC > MINE.x0 && (x + .5) * DC < MINE.x1 + 1 && (y + .5) * DC > MINE.y0 && (y + .5) * DC < MINE.y1 + 1;
export function reveal(px, py, rTiles, skipMine) {
  const cx = px / TS / DC, cy = py / TS / DC, r = rTiles / DC;
  for (let y = Math.max(0, Math.floor(cy - r)); y <= Math.min(DH - 1, Math.ceil(cy + r)); y++)
    for (let x = Math.max(0, Math.floor(cx - r)); x <= Math.min(DW - 1, Math.ceil(cx + r)); x++)
      if (Math.hypot(x + .5 - cx, y + .5 - cy) < r && !(skipMine && inMineCell(x, y))) disc[y * DW + x] = 1;
}
export const isDisc = (tx, ty) => disc[Math.floor(ty / DC) * DW + Math.floor(tx / DC)] === 1;
export function discFraction() { let n = 0; for (const v of disc) n += v; return n / disc.length; }

const INK = ['#ece0c2', '#dcbe8e', '#c6ac84', '#6a5e50', '#a89c88', '#9a8068', '#c49c6c', '#b08060', '#5a4a3c', '#c8b898'];
let base = null;
// pinta o mapa em c (canvas). kinds = tipo por tile; st = { px, py, dir, giants, seen, hour, day }
export function drawMap(c, kinds, st) {
  const S = 2, W = MW * S, H = MH * S, pad = 60;
  c.width = W + pad * 2; c.height = H + pad * 2;
  const g = c.getContext('2d', { willReadFrequently: true });
  // papel
  g.fillStyle = '#d8c49a'; g.fillRect(0, 0, c.width, c.height);
  if (!base) {
    base = document.createElement('canvas'); base.width = c.width; base.height = c.height;
    const bg = base.getContext('2d'), id = bg.createImageData(c.width, c.height);
    for (let y = 0; y < c.height; y++) for (let x = 0; x < c.width; x++) {
      const h = hash(x, y), v = 214 + ((h * 18) | 0) - 9 - (Math.abs(x - c.width / 2) < 1 || Math.abs(y - c.height / 2) < 1 ? 14 : 0);
      const o = (y * c.width + x) * 4; id.data[o] = v; id.data[o + 1] = v - 18; id.data[o + 2] = v - 52; id.data[o + 3] = 255;
    }
    bg.putImageData(id, 0, 0);
  }
  g.drawImage(base, 0, 0);
  const ox = pad, oy = pad;
  // terreno descoberto
  const img = g.getImageData(ox, oy, W, H), d = img.data;
  for (let ty = 0; ty < MH; ty++) for (let tx = 0; tx < MW; tx++) {
    if (!isDisc(tx, ty)) continue;
    const k = kinds ? kinds[ty * MW + tx] : 0; let col = INK[k];
    const n = parseInt(col.slice(1), 16); let r = n >> 16, gg = n >> 8 & 255, b = n & 255;
    if (k === K.ROCHA && (tx + ty) % 3 === 0) { r -= 30; gg -= 30; b -= 30; }
    if (k === K.AREIA && (ty % 4 === 0) && hash(tx, ty) < .5) { r -= 18; gg -= 18; b -= 18; }
    for (let yy = 0; yy < S; yy++) for (let xx = 0; xx < S; xx++) { const o = ((ty * S + yy) * W + tx * S + xx) * 4; d[o] = r; d[o + 1] = gg; d[o + 2] = b; }
  }
  g.putImageData(img, ox, oy);
  // borda da área descoberta: tinta borrada
  g.fillStyle = 'rgba(90,60,30,.25)';
  for (let y = 0; y < DH; y++) for (let x = 0; x < DW; x++) if (disc[y * DW + x]) {
    for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const xx = x + a, yy = y + b; if (xx < 0 || yy < 0 || xx >= DW || yy >= DH || !disc[yy * DW + xx]) g.fillRect(ox + (x * DC + (a > 0 ? DC - .5 : 0)) * S, oy + (y * DC + (b > 0 ? DC - .5 : 0)) * S, a ? S : DC * S, b ? S : DC * S); }
  }
  // estrada (tracejado) e prédios
  g.strokeStyle = '#4a3a2a'; g.lineWidth = 2; g.setLineDash([6, 4]); g.beginPath(); let on = false;
  for (let tx = ROAD_X0 / TS; tx < MW; tx++) { const ty = roadY(tx * TS) / TS; if (isDisc(tx, ty)) { if (!on) { g.moveTo(ox + tx * S, oy + ty * S); on = true; } else g.lineTo(ox + tx * S, oy + ty * S); } else on = false; }
  g.stroke(); g.setLineDash([]);
  g.fillStyle = '#5a3a22';
  for (const b of BUILDINGS) if (isDisc(b.x0, b.y0)) g.fillRect(ox + b.x0 * S, oy + b.y0 * S, (b.x1 - b.x0 + 1) * S, (b.y1 - b.y0 + 1) * S);
  // nomes dos lugares vistos
  g.textAlign = 'center';
  for (const p of PLACES) if (st.seen.includes(p.id)) {
    g.font = '700 15px "Pixelify Sans", monospace'; g.fillStyle = '#3a2414'; const tw = g.measureText(p.name).width; g.fillText(p.name, clamp(ox + p.x * S, ox + tw / 2 + 4, ox + W - tw / 2 - 4), oy + p.y * S - 14);
    g.beginPath(); g.arc(ox + p.x * S, oy + p.y * S, 3, 0, 6.283); g.fill();
  }
  // gigantes na borda (depois do mirante): nome na margem do papel, com seta apontando para fora
  if (st.giants) {
    const cx = MW / 2, cy = MH / 2;
    for (const G of GIANTS) {
      const dx = G.x - cx, dy = G.y - cy, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
      const tX = Math.abs((W / 2) / (ux * S || 1e-6)), tY = Math.abs((H / 2) / (uy * S || 1e-6)), side = tX < tY;
      const t = Math.min(tX, tY);
      let x = c.width / 2 + ux * S * t, y = c.height / 2 + uy * S * t;
      g.save(); g.fillStyle = '#7a2a1a'; g.font = '700 16px "Pixelify Sans", monospace'; g.textAlign = 'center';
      if (side) { x = ux > 0 ? c.width - pad / 2 : pad / 2; y = clamp(y, pad + 60, c.height - pad - 60); g.translate(x, y); g.rotate(ux > 0 ? Math.PI / 2 : -Math.PI / 2); g.fillText(G.name, 0, 5); g.beginPath(); g.moveTo(0, -18); g.lineTo(-6, -8); g.lineTo(6, -8); g.fill(); }
      else { y = uy > 0 ? c.height - pad / 2 : pad / 2; x = clamp(x, pad + 70, c.width - pad - 70); g.translate(x, y); g.fillText(G.name, 0, 5); g.beginPath(); const s2 = uy > 0 ? 1 : -1; g.moveTo(0, s2 * 20); g.lineTo(-6, s2 * 11); g.lineTo(6, s2 * 11); g.fill(); }
      g.restore();
    }
  }
  // você
  const px = ox + st.px / TS * S, py = oy + st.py / TS * S;
  g.fillStyle = '#b02a1a'; g.strokeStyle = '#2a1a10'; g.lineWidth = 2;
  g.beginPath(); g.arc(px, py, 5, 0, 6.283); g.fill(); g.stroke();
  // rosa dos ventos e título
  g.fillStyle = '#3a2414'; g.font = '700 20px "Pixelify Sans", monospace'; g.textAlign = 'left'; g.fillText('Planície de Sal e arredores', pad, 28);
  g.font = '600 14px Nunito, sans-serif'; g.fillText('Dia ' + st.day + ', ' + st.period, pad, 48);
  g.save(); g.translate(c.width - pad - 30, c.height - pad - 30); g.fillStyle = '#5a3a22';
  g.beginPath(); g.moveTo(0, -24); g.lineTo(6, 0); g.lineTo(0, 24); g.lineTo(-6, 0); g.fill(); g.font = '700 13px Nunito'; g.textAlign = 'center'; g.fillText('N', 0, -28); g.restore();
}
