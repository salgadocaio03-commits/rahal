// Rahal: base compartilhada (constantes, matemática, ruído, paletas, desenho "crisp").
// Este módulo não toca no DOM ao ser importado: o trabalhador do chão (chao.js) também o usa.

export const VERSION = '0.2.0';
export const TS = 32;            // tamanho do tile em pixels do mundo
export const MW = 384, MH = 288; // mapa da Fase 1, em tiles
export const PW = MW * TS, PH = MH * TS;
export const CH = 16;            // pedaço (chunk) = 16x16 tiles = 512 px
export const CPX = CH * TS;
export const NCX = Math.ceil(MW / CH), NCY = Math.ceil(MH / CH);

export const clamp = (v, a, b) => v < a ? a : v > b ? b : v;
export const lerp = (a, b, t) => a + (b - a) * t;
export const hyp = Math.hypot;
export const smooth = t => t * t * (3 - 2 * t);

export function hash(x, y) {
  let h = (x * 374761393 + y * 668265263) | 0;
  h = (h ^ (h >>> 13)) * 1274126177 | 0;
  return ((h ^ (h >>> 16)) >>> 0) / 4294967295;
}
export function vn(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  return lerp(lerp(hash(xi, yi), hash(xi + 1, yi), u), lerp(hash(xi, yi + 1), hash(xi + 1, yi + 1), u), v);
}
export function fb(x, y) { return vn(x, y) * .6 + vn(x * 2.1 + 5, y * 2.1) * .3 + vn(x * 4.3, y * 4.3 + 9) * .1; }
// distância até a borda da célula de Voronoi (rachaduras do sal)
export function cell(x, y, s, seed) {
  const gx = Math.floor(x / s), gy = Math.floor(y / s);
  let d1 = 1e9, d2 = 1e9;
  for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) {
    const cx = gx + i, cy = gy + j;
    const px = (cx + hash(cx + seed, cy)) * s, py = (cy + hash(cx, cy + seed)) * s;
    const d = hyp(x - px, y - py);
    if (d < d1) { d2 = d1; d1 = d; } else if (d < d2) d2 = d;
  }
  return d2 - d1;
}

// gerador pseudoaleatório com semente (Park-Miller)
export class Rng {
  constructor(s) { this.s = (s % 2147483647) || 7; }
  next() { this.s = (this.s * 16807) % 2147483647; return this.s / 2147483647; }
  r(a, b) { return a + this.next() * (b - a); }
  i(a, b) { return Math.floor(this.r(a, b + 1)); }
  pick(arr) { return arr[Math.floor(this.next() * arr.length)]; }
}

// ---------- cores ----------
const SHC = {};
export function sh(c, k) {
  const key = c + k; if (SHC[key]) return SHC[key];
  const n = parseInt(c.slice(1), 16); let r = n >> 16, g = n >> 8 & 255, b = n & 255;
  if (k > 0) { r += (255 - r) * k; g += (255 - g) * k; b += (255 - b) * k; } else { r *= 1 + k; g *= 1 + k; b *= 1 + k; }
  return SHC[key] = '#' + [r, g, b].map(v => Math.round(clamp(v, 0, 255)).toString(16).padStart(2, '0')).join('');
}
export const hex = c => { const n = parseInt(c.slice(1), 16); return [n >> 16, n >> 8 & 255, n & 255]; };
export const hexNum = c => parseInt(c.slice(1), 16);
export function mixNum(a, b, t) {
  const ar = a >> 16, ag = a >> 8 & 255, ab = a & 255, br = b >> 16, bg = b >> 8 & 255, bb = b & 255;
  return (Math.round(lerp(ar, br, t)) << 16) | (Math.round(lerp(ag, bg, t)) << 8) | Math.round(lerp(ab, bb, t));
}

// paletas (luz do sol vindo do alto à esquerda), as mesmas do protótipo
export const RUST = ['#3a1a0e', '#5a2a16', '#7e3a1c', '#a54e24', '#c8662e', '#e08a48', '#f2b070'];
export const METAL = ['#2a2a2e', '#3e3e44', '#55555c', '#74747a', '#9a9aa0', '#c4c4c8'];
export const CONC = ['#4e4a44', '#6e6a62', '#8a857a', '#a8a294', '#c4beae'];
export const BONE = ['#5a5040', '#8a7c64', '#b8a888', '#d8ccb0', '#efe6d0'];
export const WOOD = ['#2e1e12', '#4a3020', '#6a4a2e', '#8a6440', '#b08a5a'];
export const MUD = ['#4a2a1a', '#6e4028', '#8e5634', '#ad7044', '#c88c58', '#e0ac78'];
export const ROCK = ['#3a2e26', '#54443a', '#6e5a4c', '#8a7462', '#a68e78', '#c2aa90'];
export const CLOTH = ['#8a2e22', '#c8553d', '#d8a040', '#3e6a6e', '#5a7a3a', '#7a4a6e', '#e0d0b0'];
export const OL = '#1c130b';

// ---------- desenho "crisp" ----------
// desenho liso num canvas, depois "pixelado": alfa cortado, cores presas na paleta e contorno escuro colorido.
// precisa de DOM (OffscreenCanvas não é usado para manter o mesmo resultado em todo navegador)
export function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
export function crisp(w, h, draw, pals, outline) {
  const c = canvas(w + 2, h + 2), g = c.getContext('2d', { willReadFrequently: true });
  g.translate(1, 1); draw(g);
  const id = g.getImageData(0, 0, w + 2, h + 2), d = id.data, P = pals ? pals.flat().map(hex) : null;
  for (let i = 0; i < d.length; i += 4) {
    if (d[i + 3] < 128) { d[i + 3] = 0; continue; }
    d[i + 3] = 255;
    if (P) {
      let b = 0, bd = 1e9;
      for (let k = 0; k < P.length; k++) {
        const p = P[k], dd = (p[0] - d[i]) ** 2 * .3 + (p[1] - d[i + 1]) ** 2 * .59 + (p[2] - d[i + 2]) ** 2 * .11;
        if (dd < bd) { bd = dd; b = k; }
      }
      d[i] = P[b][0]; d[i + 1] = P[b][1]; d[i + 2] = P[b][2];
    }
  }
  if (outline !== false) outlineData(d, w + 2, h + 2);
  g.setTransform(1, 0, 0, 1, 0, 0); g.putImageData(id, 0, 0);
  return c;
}
// contorno escuro tingido pela cor vizinha
export function outlineData(d, W2, H2) {
  const src = new Uint8ClampedArray(d);
  for (let y = 0; y < H2; y++) for (let x = 0; x < W2; x++) {
    const o = (y * W2 + x) * 4; if (src[o + 3]) continue;
    let n = -1;
    for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const xx = x + a, yy = y + b; if (xx < 0 || yy < 0 || xx >= W2 || yy >= H2) continue;
      const q = (yy * W2 + xx) * 4; if (src[q + 3]) { n = q; break; }
    }
    if (n >= 0) { d[o] = src[n] * .22 + 10; d[o + 1] = src[n + 1] * .2 + 7; d[o + 2] = src[n + 2] * .2 + 4; d[o + 3] = 255; }
  }
}
// silhueta branca (para as sombras: a camada de sombra é tingida depois)
export function silhouette(c) {
  const s = canvas(c.width, c.height), g = s.getContext('2d');
  g.drawImage(c, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = '#fff'; g.fillRect(0, 0, s.width, s.height);
  return s;
}
