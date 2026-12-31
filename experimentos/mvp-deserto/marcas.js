// Rahal, mini jogo: as marcas que você risca no papel do mapa. Até vinte, com quatro desenhos (um X, água, perigo e um baú).
// São só tinta: não viram seta, aviso nem ponto no mapa redondo. Ficam em G.marcas, no save.
export const TIPOS = ['um X', 'água', 'perigo', 'um baú'];
export const MAX = 20;
const TINTA = ['#a8261a', '#24608a', '#2e2018', '#8a5a1e'];

// cada desenho em volta do zero, do tamanho de uns 18 pontos: primeiro a borda clara do papel, depois a tinta
const TRACO = [
  c => { c.moveTo(-7, -7); c.quadraticCurveTo(1, 0, 7, 8); c.moveTo(7, -8); c.quadraticCurveTo(0, 1, -8, 7); },
  c => { c.moveTo(0, -9); c.bezierCurveTo(7, -1, 7, 3, 6, 5); c.bezierCurveTo(4, 9.5, -4, 9.5, -6, 5); c.bezierCurveTo(-7, 3, -7, -1, 0, -9); c.moveTo(-2.6, 4.6); c.quadraticCurveTo(-1.4, 6.4, 1, 6.2); },
  c => { c.moveTo(-5, 3); c.bezierCurveTo(-10, -3, -6, -9, 0, -9); c.bezierCurveTo(6, -9, 10, -3, 5, 3); c.lineTo(4.4, 7.6); c.lineTo(-4.4, 7.6); c.closePath(); c.moveTo(-3.6, -2.6); c.lineTo(-2.4, -1.4); c.moveTo(3.6, -2.6); c.lineTo(2.4, -1.4); c.moveTo(-1.4, 5); c.lineTo(-1.4, 7.4); c.moveTo(1.4, 5); c.lineTo(1.4, 7.4); },
  c => { c.moveTo(-8, -1); c.lineTo(-8, 7); c.lineTo(8, 7); c.lineTo(8, -1); c.closePath(); c.moveTo(-8, -1); c.quadraticCurveTo(-7, -8, 0, -8); c.quadraticCurveTo(7, -8, 8, -1); c.moveTo(0, 0); c.lineTo(0, 3); },
];
export function risca(c, t, x, y, k = 1) {
  c.save(); c.translate(x, y); c.scale(k, k); c.lineCap = c.lineJoin = 'round';
  c.beginPath(); TRACO[t](c); c.strokeStyle = 'rgba(246,234,204,.92)'; c.lineWidth = 6.4; c.stroke();
  if (t) { c.beginPath(); TRACO[t](c); c.fillStyle = 'rgba(246,234,204,.92)'; c.fill(); }
  c.strokeStyle = TINTA[t]; c.lineWidth = t ? 2.1 : 3.2; c.stroke(); c.restore();
}
const URL = [];
export function urlDe(t) {
  if (!URL[t]) { const cv = document.createElement('canvas'); cv.width = cv.height = 56; risca(cv.getContext('2d'), t, 28, 28, 2.2); URL[t] = cv.toDataURL(); }
  return URL[t];
}
export function criaMarcas(C) {
  const { G } = C, l = () => G.marcas;
  const comeca = d => { G.marcas = (Array.isArray(d) ? d : []).filter(m => m && Number.isFinite(m.x) && Number.isFinite(m.y) && TIPOS[m.t]).slice(0, MAX).map(m => ({ x: Math.round(m.x), y: Math.round(m.y), t: m.t, ...(m.b ? { b: 1 } : {}) })); };
  const sob = (x, y, raio, baixo) => { let m = null, md = raio; for (const q of l()) if (!!q.b === !!baixo) { const d = Math.hypot(q.x - x, q.y - y); if (d < md) { md = d; m = q; } } return m; };
  function toca(x, y, t, raio, baixo) {   // põe, ou apaga a que está embaixo: 'pos', 'tirou' ou 'cheio'
    const m = sob(x, y, raio, baixo);
    if (m) { l().splice(l().indexOf(m), 1); return 'tirou'; }
    if (l().length >= MAX) return 'cheio';
    l().push({ x: Math.round(x), y: Math.round(y), t, ...(baixo ? { b: 1 } : {}) }); return 'pos';
  }
  function desenha(c, k, cx, cy, W, H, baixo, zoom) {
    for (const m of l()) { if (!!m.b !== !!baixo) continue; const x = m.x * k - cx, y = m.y * k - cy; if (x > 4 && y > 4 && x < W - 4 && y < H - 4) risca(c, m.t, x, y, zoom >= 4 ? 1.15 : 0.95); }
  }
  return { comeca, sob, toca, desenha, dados: () => l().map(m => ({ ...m })) };
}
