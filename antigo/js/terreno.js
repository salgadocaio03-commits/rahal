// Rahal: o chão. kindAt diz o tipo de chão em cada pixel; paintChunk pinta um pedaço de 512x512 pixel por pixel.
// Sem DOM: roda no trabalhador (chao.js) e também no jogo (para passos, poeira e colocação de objetos).
import { TS, MW, MH, PW, PH, CPX, hash, fb, cell, hex, clamp } from './core.js?v=0.4.0';
import { roadY, ROAD_X0, TRAILS, BUILDINGS, PLAZA, YARD, rockAt, mineTile, RAIL } from './lugares.js?v=0.4.0';

export const K = { SAL: 0, AREIA: 1, CASC: 2, ASF: 3, CONC: 4, ROCHA: 5, TERRA: 6, PISO: 7, PEDRA: 8, MINA: 9 };
export const KNAME = ['sal', 'areia', 'cascalho', 'asfalto', 'concreto', 'rocha', 'terra batida', 'piso', 'parede da mina', 'chão da mina'];

// trilhas pré-calculadas em pixels, com caixa de contorno para descartar rápido
const TR = TRAILS.map(t => {
  const pts = t.pts.map(([x, y]) => [x * TS + 16, y * TS + 16]);
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  for (const [x, y] of pts) { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); }
  return { w: t.w, pts, x0: x0 - 40, y0: y0 - 40, x1: x1 + 40, y1: y1 + 40 };
});
function segDist(px, py, ax, ay, bx, by) {
  const dx = bx - ax, dy = by - ay, l = dx * dx + dy * dy;
  const t = l ? clamp(((px - ax) * dx + (py - ay) * dy) / l, 0, 1) : 0;
  return Math.hypot(px - ax - dx * t, py - ay - dy * t);
}
export function trailDist(px, py) {
  let best = 1e9, w = 0;
  for (const t of TR) {
    if (px < t.x0 || px > t.x1 || py < t.y0 || py > t.y1) continue;
    for (let i = 0; i < t.pts.length - 1; i++) {
      const d = segDist(px, py, t.pts[i][0], t.pts[i][1], t.pts[i + 1][0], t.pts[i + 1][1]) - t.w;
      if (d < best) { best = d; w = t.w; }
    }
  }
  return best;
}
const BPX = BUILDINGS.map(b => ({ x0: b.x0 * TS, y0: b.y0 * TS, x1: (b.x1 + 1) * TS, y1: (b.y1 + 1) * TS, mat: b.mat }));

export function kindAt(px, py) {
  const mt = mineTile(Math.floor(px / TS), Math.floor(py / TS));
  if (mt >= 0) return mt === 0 ? K.PEDRA : K.MINA;
  for (const b of BPX) if (px >= b.x0 && px < b.x1 && py >= b.y0 && py < b.y1) return b.mat === 'zinco' ? K.CONC : K.PISO;
  const n = fb(px * .02, py * .02);
  // estrada velha
  if (px > ROAD_X0 - 60) {
    const rd = Math.abs(py - roadY(px)) - (px < ROAD_X0 ? (ROAD_X0 - px) * .6 : 0);
    if (rd < 30 + (n - .5) * 14) return fb(px * .012 + 40, py * .012) > .7 ? K.AREIA : K.ASF;
  }
  // pátio do Posto 7
  if (px >= YARD.x0 * TS && px < YARD.x1 * TS && py >= YARD.y0 * TS && py < YARD.y1 * TS) {
    const e = Math.min(px - YARD.x0 * TS, YARD.x1 * TS - px, py - YARD.y0 * TS, YARD.y1 * TS - py);
    if (e > n * 40) return fb(px * .03, py * .03) > .68 ? K.AREIA : K.CONC;
  }
  // praça da Cisterna
  const pd = Math.hypot(px / TS - PLAZA.x, py / TS - PLAZA.y);
  if (pd < PLAZA.r + (n - .5) * 4) return K.TERRA;
  // trilhas
  const td = trailDist(px, py);
  if (td < (n - .5) * 10) return K.CASC;
  // rocha
  const tx = px / TS, ty = py / TS, rn = fb(px * .0016 + 7, py * .0016);
  if (rockAt(tx, ty, rn)) return K.ROCHA;
  // sal, cascalho e areia (dunas ao sul e ao leste)
  const s = fb(px * .0011, py * .0011) * .7 + (py / PH) * .55 + (px / PW) * .12 + fb(px * .004, py * .004) * .12;
  if (s < .66) return K.SAL;
  if (s < .69) return K.CASC;
  return K.AREIA;
}

// tipo por tile (amostra no centro), para colisão leve, passos e o mapa de papel
export function tileKinds() {
  const a = new Uint8Array(MW * MH);
  for (let ty = 0; ty < MH; ty++) for (let tx = 0; tx < MW; tx++) a[ty * MW + tx] = kindAt(tx * TS + 16, ty * TS + 16);
  return a;
}

const P = {
  SALT: ['#e9e3d3', '#ddd5c2', '#cfc5ae', '#f4efe2'].map(hex), CR: hex('#a89c84'), CR2: hex('#c0b49c'),
  SAND: ['#d2ad78', '#c39b66', '#b38a58', '#e0bf8c'].map(hex), RIP: hex('#a67c4c'),
  GRV: ['#8e7458', '#7c644a', '#a08566', '#6a5440'].map(hex),
  ASP: ['#45413c', '#3a3632', '#524d46', '#2e2b28'].map(hex), PAINT: hex('#c8b060'),
  CON: ['#8a857a', '#7e7a70', '#96907f', '#6e6a62'].map(hex),
  ROCK: ['#6e5a4c', '#5e4c40', '#806a58', '#4a3c32', '#947c66'].map(hex),
  DIRT: ['#a8805a', '#9a744e', '#b68e66', '#86643e'].map(hex),
  FLOOR: ['#b07a4e', '#a06c42', '#c08a5a', '#7e5434'].map(hex),
  // dentro da mina: o alto das paredes quase preto, a face da pedra com veios de sal, o chão cinza-sal
  TOP: ['#241c16', '#2c231c', '#1c1612', '#342a22'].map(hex),
  FACE: ['#5a4a3e', '#4a3c32', '#6a584a', '#3a2e26', '#7a6656'].map(hex),
  MF: ['#5c5246', '#544a40', '#665a4c', '#4a4138', '#8a8070'].map(hex),
  RAILM: hex('#7a7a80'), RAILH: hex('#a8a8ae'), SLEEP: hex('#4a3020'),
};
// o chão da mina sob a ponta de uma parede (para pintar a face da pedra e a sombra no pé dela)
const wallAt = (tx, ty) => mineTile(tx, ty) === 0;

// pinta o pedaço (cx, cy): devolve RGBA de CPX x CPX
export function paintChunk(cx, cy) {
  const out = new Uint8ClampedArray(CPX * CPX * 4);
  const ox = cx * CPX, oy = cy * CPX;
  for (let y = 0; y < CPX; y++) {
    const wy = oy + y;
    for (let x = 0; x < CPX; x++) {
      const wx = ox + x;
      let c;
      if (wx >= PW || wy >= PH) c = P.SALT[1];
      else {
        const k = kindAt(wx, wy), h = hash(wx >> 1, wy >> 1), n = fb(wx * .03, wy * .03);
        if (k === K.SAL) {
          c = P.SALT[n < .4 ? 2 : n > .62 ? 3 : h < .5 ? 0 : 1];
          const e = cell(wx, wy, 26, 3); if (e < 1.1) c = P.CR; else if (e < 2) c = P.CR2;
          if (h > .995) c = P.SALT[3];
        } else if (k === K.AREIA) {
          const r = Math.sin(wx * .05 + wy * .32 + fb(wx * .01, wy * .01) * 9);
          c = P.SAND[n < .4 ? 1 : n > .64 ? 3 : h < .5 ? 0 : 1];
          if (r > .86) c = P.RIP; else if (r > .7) c = P.SAND[2];
          if (h > .993) c = P.GRV[3];
        } else if (k === K.CASC) {
          c = P.GRV[h < .25 ? 1 : h < .5 ? 0 : h < .62 ? 2 : n < .45 ? 3 : 0]; if (h > .97) c = P.SALT[1];
        } else if (k === K.ASF) {
          c = P.ASP[n < .4 ? 1 : n > .63 ? 2 : 0]; if (h < .06) c = P.ASP[3];
          const e = cell(wx, wy, 46, 8); if (e < 1.2) c = P.ASP[3];
          const ry = roadY(wx);
          if (Math.abs(wy - ry) < 1.6 && (wx % 52) < 26 && fb(wx * .05, wy * .05) > .42) c = P.PAINT;
          const edge = Math.abs(wy - ry) - 26; if (edge > -4 && hash(wx >> 2, wy >> 2) < .5) c = P.GRV[0];
        } else if (k === K.CONC) {
          c = P.CON[h < .5 ? 0 : n < .45 ? 1 : n > .6 ? 2 : 0]; if (wx % 32 === 0 || wy % 32 === 0) c = P.CON[3];
          if (cell(wx, wy, 60, 4) < .9) c = P.CON[3];
        } else if (k === K.ROCHA) {
          const m = fb(wx * .012, wy * .012), e = cell(wx, wy, 38, 11);
          c = P.ROCK[m < .38 ? 1 : m > .6 ? 2 : h < .5 ? 0 : 1];
          if (e < 1.6) c = P.ROCK[3]; else if (e < 2.6 && ((wy + wx) & 1)) c = P.ROCK[4];
          if (h > .992) c = P.SALT[2];
        } else if (k === K.TERRA) {
          c = P.DIRT[n < .4 ? 1 : n > .63 ? 2 : h < .5 ? 0 : 1]; if (h > .985) c = P.GRV[2]; if (h < .01) c = P.DIRT[3];
        } else if (k === K.PEDRA) {
          const tx = Math.floor(wx / TS), ty = Math.floor(wy / TS), ly = wy - ty * TS;
          const below = mineTile(tx, ty + 1) > 0;
          if (below && ly >= 12) {
            // face da pedra virada para o túnel: camadas, veios de sal e o pé escuro
            const st = Math.floor((ly + fb(wx * .08, wy * .02) * 6) / 5);
            c = P.FACE[(st + (h < .3 ? 1 : 0)) % 4];
            if (ly < 14) c = P.FACE[4];
            if (fb(wx * .05 + 3, ly * .3) > .72) c = P.SALT[2];
            if (ly >= 30) c = P.TOP[2];
          } else {
            const e = cell(wx, wy, 22, 17);
            c = P.TOP[n < .4 ? 1 : n > .62 ? 3 : 0];
            if (e < 1.2) c = P.TOP[2];
            // beira da parede: um pouco mais clara, como pedra lascada
            const lx = wx - tx * TS;
            if ((!wallAt(tx - 1, ty) && mineTile(tx - 1, ty) > 0 && lx < 2) || (mineTile(tx + 1, ty) > 0 && lx > 29) || (mineTile(tx, ty - 1) > 0 && ly < 2)) c = P.FACE[1];
          }
        } else if (k === K.MINA) {
          const tx = Math.floor(wx / TS), ty = Math.floor(wy / TS), lx = wx - tx * TS, ly = wy - ty * TS;
          c = P.MF[n < .38 ? 1 : n > .63 ? 2 : h < .5 ? 0 : 1];
          if (cell(wx, wy, 18, 23) < 1) c = P.MF[3];
          if (h > .985) c = P.MF[4];
          // sombra no pé das paredes e cascalho junto delas
          if (wallAt(tx, ty - 1) && ly < 5) c = ly < 3 ? P.TOP[2] : P.MF[3];
          else if ((wallAt(tx - 1, ty) && lx < 3) || (wallAt(tx + 1, ty) && lx > 28)) c = h < .5 ? P.MF[3] : P.FACE[3];
          // fresta: chão cheio de pedrinhas soltas
          if (mineTile(tx, ty) === 2 && hash(wx >> 2, wy >> 2) < .3) c = P.FACE[hash(wx >> 2, (wy >> 2) + 9) < .5 ? 0 : 2];
          // trilho do carrinho
          if (wx >= RAIL.x0 && wx < RAIL.x1) {
            const dy = wy - RAIL.y;
            if (dy >= -14 && dy <= 13 && (wx % 14) < 4) c = P.SLEEP;
            if (dy === -10 || dy === 10) c = P.RAILM; else if (dy === -11 || dy === 9) c = P.RAILH;
          }
        } else {
          // piso de barro em lajotas
          const lx = wx % 16, ly = wy % 16, row = Math.floor(wy / 16);
          const sx = (wx + (row & 1) * 8) % 16;
          c = P.FLOOR[hash(Math.floor((wx + (row & 1) * 8) / 16), row) < .5 ? 0 : 2];
          if (ly === 0 || sx === 0) c = P.FLOOR[3]; else if (h > .97) c = P.FLOOR[1];
          void lx;
        }
      }
      const o = (y * CPX + x) * 4; out[o] = c[0]; out[o + 1] = c[1]; out[o + 2] = c[2]; out[o + 3] = 255;
    }
  }
  return out;
}
