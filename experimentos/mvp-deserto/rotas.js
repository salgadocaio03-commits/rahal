// Rahal, mini jogo: as estradas do mapa inteiro ligadas umas nas outras (29/12/2026), para a sua caravana achar o caminho sozinha.
// Cada ponto de estrada é um nó; duas estradas que se encostam se juntam. Só vale passar por onde você já andou ou tem no mapa.
import { ROTAS, RUAS, TRILHAS } from './mundo.js?v=89';
import { ESTRADAS_NOVAS, pertoDaEstrada, PEDAGIOS } from './terras.js?v=89';
import { ROTAS_C } from './cartas.js?v=89';

const RISCO = { patrulha: 0.35, calma: 0.35, sol: 0.55, bichos: 0.7, bandos: 1, casa: 0.45 };   // o quanto cada estrada é perigosa
const NOS = [], CANTO = 400, GRADE = new Map(), cel = (x, y) => Math.floor(x / CANTO) + ',' + Math.floor(y / CANTO);
function linha(pts, tipo, mapa) {
  let antes = -1, ini = NOS.length;
  pts.forEach((p, i) => {
    const [x, y] = Array.isArray(p) ? p : [p.x, p.y]; if (antes >= 0 && i < pts.length - 1 && Math.hypot(NOS[antes].x - x, NOS[antes].y - y) < 260) return;
    const n = { i: NOS.length, x, y, tipo, mapa, l: [], linha: ini, ponta: i === 0 || i === pts.length - 1 }; NOS.push(n); if (antes >= 0) liga(NOS[antes], n); antes = n.i;
    const k = cel(x, y); GRADE.has(k) ? GRADE.get(k).push(n) : GRADE.set(k, [n]);
  });
}
const liga = (a, b) => { const d = Math.hypot(a.x - b.x, a.y - b.y); a.l.push([b.i, d]); b.l.push([a.i, d]); };
function vizinhos(x, y, r) { const l = [], c = Math.ceil(r / CANTO), i = Math.floor(x / CANTO), j = Math.floor(y / CANTO); for (let a = -c; a <= c; a++) for (let b = -c; b <= c; b++) for (const n of GRADE.get((i + a) + ',' + (j + b)) || []) if (Math.hypot(n.x - x, n.y - y) <= r) l.push(n); return l; }
let feito = false;
function monta() {
  if (feito) return; feito = true;
  for (const r of Object.values(ROTAS)) linha(r.pts, 'casa'); for (const t of [...RUAS, ...TRILHAS]) linha(t.pts || t, 'casa');
  ESTRADAS_NOVAS.forEach((e, i) => linha(e.pts, e.tipo, Object.keys(ROTAS_C).find(id => ROTAS_C[id][0].includes(i)) || null));
  for (const a of NOS) { const perto = {}; for (const b of vizinhos(a.x, a.y, a.ponta ? 4200 : 620)) if (b.linha !== a.linha) { const d = Math.hypot(a.x - b.x, a.y - b.y); if (!perto[b.linha] || d < perto[b.linha][1]) perto[b.linha] = [b, d]; } for (const [b] of Object.values(perto)) if (b.i > a.i || a.ponta) liga(a, b); }
}
// sabe(no): dá para passar? Devolve uma função que acha o caminho de um ponto a outro: { pts, L, risco } ou null
export function caminhos(sabe) {
  monta(); const ok = NOS.map(n => !!sabe(n));
  const entra = (p, longe) => vizinhos(p.x, p.y, longe).filter(n => ok[n.i]).map(n => [n, Math.hypot(n.x - p.x, n.y - p.y)]).sort((a, b) => a[1] - b[1]).slice(0, 6);
  return function de(a, longe = 11000) {
    const dist = new Float64Array(NOS.length).fill(Infinity), veio = new Int32Array(NOS.length).fill(-1), heap = [];
    const sobe = (d, i) => { let k = heap.length; heap.push([d, i]); while (k) { const p = k - 1 >> 1; if (heap[p][0] <= heap[k][0]) break; [heap[p], heap[k]] = [heap[k], heap[p]]; k = p; } };
    const tira = () => { const t = heap[0], u = heap.pop(); if (heap.length) { heap[0] = u; let k = 0; for (;;) { let m = k; const e = 2 * k + 1, f = e + 1; if (e < heap.length && heap[e][0] < heap[m][0]) m = e; if (f < heap.length && heap[f][0] < heap[m][0]) m = f; if (m === k) break; [heap[m], heap[k]] = [heap[k], heap[m]]; k = m; } } return t; };
    for (const [n, d] of entra(a, longe)) { dist[n.i] = d * 1.4; sobe(d * 1.4, n.i); }
    while (heap.length) { const [d, i] = tira(); if (d > dist[i]) continue; for (const [j, w] of NOS[i].l) if (ok[j] && d + w < dist[j]) { dist[j] = d + w; veio[j] = i; sobe(d + w, j); } }
    return b => {
      const reta = Math.hypot(a.x - b.x, a.y - b.y); let m = null, md = Infinity; for (const [n, d] of entra(b, longe)) if (dist[n.i] + d * 1.4 < md) { md = dist[n.i] + d * 1.4; m = n.i; }
      if (m === null) return reta < 5000 ? { pts: [[a.x, a.y], [b.x, b.y]].map(p => p.map(Math.round)), L: reta, risco: reta * 0.45 } : null;
      const l = []; for (let i = m; i >= 0; i = veio[i]) l.push(NOS[i]); l.reverse(); const pts = [[a.x, a.y], ...l.map(n => [n.x, n.y]), [b.x, b.y]].map(p => p.map(Math.round)); let L = 0, risco = 0;
      for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L += d; risco += d * RISCO[(l[Math.min(i, l.length) - 1] || {}).tipo || 'casa']; }
      return { pts, L, risco };
    };
  };
}
// um ponto a s de distância do começo, e o rumo ali
export function noCaminho(r, s) {
  let d = 0; const P = r.pts; for (let i = 1; i < P.length; i++) { const dx = P[i][0] - P[i - 1][0], dy = P[i][1] - P[i - 1][1], w = Math.hypot(dx, dy) || 1; if (d + w >= s || i === P.length - 1) { const u = Math.max(0, Math.min(1, (s - d) / w)); return { x: P[i - 1][0] + dx * u, y: P[i - 1][1] + dy * u, ux: dx / w, uy: dy / w }; } d += w; }
  return { x: P[0][0], y: P[0][1], ux: 1, uy: 0 };
}
export const nosDaEstrada = () => { monta(); return NOS; };
// a conta das junções demora um décimo de segundo: fica pronta na tela de título, e não na hora de abrir o menu da caravana
if (typeof requestIdleCallback === 'function') requestIdleCallback(monta, { timeout: 5000 });
