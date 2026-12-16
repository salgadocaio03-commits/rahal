// Rahal: os três gigantes no horizonte (a Arca, a Ferrugem e a Torre).
// 1) silhuetas na borda da tela, na direção real do lugar (render.js posiciona);
// 2) a cena pintada de lado que aparece ao subir no mirante.
import { canvas, Rng, lerp, clamp, hash } from './core.js?v=0.1.0';
import { GIANTS, MESA } from './lugares.js?v=0.1.0';

let R = new Rng(3);
const rnd = (a, b) => R.r(a, b);

// ---------- desenhos dos gigantes (usados na borda e na cena) ----------
// cada um desenha numa área de w x h, com o chão em y=h; cor única (silhueta) ou com luz (cena)
function drawArca(g, x, y, s, col, lights) {
  R = new Rng(41);
  const hulls = [[0, 0, 150, 26], [12, -22, 122, 24], [-6, -44, 104, 22], [26, -64, 112, 22], [18, -86, 74, 20], [44, -104, 60, 18], [30, -122, 40, 16]];
  for (const [hx, hy, w, h] of hulls) {
    g.fillStyle = col.a; g.beginPath(); g.ellipse(x + (hx + w / 2) * s, y + (hy - h / 2) * s, w / 2 * s, h / 2 * s, 0, 0, 6.283); g.fill();
    g.fillStyle = col.b; g.fillRect(x + (hx + 6) * s, y + (hy - h * .7) * s, (w - 12) * s, Math.max(1, 2 * s));
  }
  // antenas e guindastes
  g.fillStyle = col.a;
  for (const [ax, ah] of [[40, 150], [62, 168], [96, 140], [116, 120]]) g.fillRect(x + ax * s, y - ah * s, Math.max(1, 2 * s), (ah - 100) * s);
  g.fillRect(x + 20 * s, y - 132 * s, 50 * s, Math.max(1, 2 * s));
  // favela de zinco embaixo (Os de Baixo)
  for (let i = 0; i < 26; i++) { const bx = rnd(-20, 170), bh = rnd(6, 18); g.fillStyle = i % 3 ? col.a : col.b; g.fillRect(x + bx * s, y - bh * s, rnd(6, 14) * s, bh * s); }
  if (lights) for (let i = 0; i < 40; i++) { g.fillStyle = i % 4 ? '#ffd890' : '#fff4d0'; g.fillRect(Math.round(x + rnd(0, 150) * s), Math.round(y + rnd(-120, -4) * s), Math.max(1, s | 0), Math.max(1, s | 0)); }
}
function drawFerrugem(g, x, y, s, col, glow, T) {
  R = new Rng(57);
  // muralha dentada e torres
  g.fillStyle = col.a;
  g.beginPath(); g.moveTo(x - 10 * s, y);
  for (let i = 0; i <= 20; i++) { const px = x + i * 9 * s, h = (i % 4 === 0 ? 34 : 18) + rnd(0, 8); g.lineTo(px, y - h * s); g.lineTo(px + 4 * s, y - (h + 8) * s); }
  g.lineTo(x + 190 * s, y); g.fill();
  g.fillRect(x + 70 * s, y - 70 * s, 14 * s, 70 * s); g.fillRect(x + 120 * s, y - 56 * s, 10 * s, 56 * s);
  // fumaça subindo e se inclinando com o vento
  const t = T || 0;
  for (const [cx, base] of [[60, 30], [78, 70], [126, 56], [150, 30]]) {
    for (let k = 0; k < 12; k++) {
      const yy = y - (base + k * 14) * s, xx = x + (cx + k * k * .9 + Math.sin(k * .7 + t * .4) * 3) * s, r = (6 + k * 2.2) * s;
      g.fillStyle = k < 4 ? col.smoke1 : col.smoke2; g.globalAlpha = clamp(1 - k / 13, .15, 1) * (col.smokeA || 1);
      g.beginPath(); g.ellipse(xx, yy, r, r * .8, 0, 0, 6.283); g.fill();
    }
  }
  g.globalAlpha = 1;
  if (glow) { g.fillStyle = 'rgba(255,90,40,.35)'; g.fillRect(x - 6 * s, y - 14 * s, 196 * s, 14 * s); g.fillStyle = '#ff6a2a'; for (let i = 0; i < 10; i++) g.fillRect(Math.round(x + rnd(0, 180) * s), Math.round(y - rnd(10, 40) * s), Math.max(1, s | 0), Math.max(1, s | 0)); }
}
function drawTorre(g, x, y, s, col, fire, T) {
  // névoa da tempestade em volta
  if (col.storm) { for (let i = 0; i < 14; i++) { const r = (30 + i * 6) * s; g.fillStyle = col.storm; g.globalAlpha = .1; g.beginPath(); g.ellipse(x + Math.sin(i + (T || 0) * .2) * 10 * s, y - (40 + i * 8) * s, r, r * .7, 0, 0, 6.283); g.fill(); } g.globalAlpha = 1; }
  // torre fina e torta, com plataformas
  g.fillStyle = col.a;
  const lean = .12;
  for (let k = 0; k < 220; k += 2) { const w = (12 - k * .03) * s, xx = x + k * lean * s; g.fillRect(xx - w / 2, y - k * s, w, 2 * s + 1); }
  for (const k of [60, 120, 170, 205]) { const xx = x + k * lean * s; g.fillRect(xx - 10 * s, y - k * s, 20 * s, 3 * s); }
  const tx = x + 220 * lean * s, ty = y - 222 * s;
  g.fillRect(tx - 3 * s, ty - 10 * s, 6 * s, 10 * s);
  if (fire) {
    const f = .7 + .3 * Math.sin((T || 0) * 6);
    g.fillStyle = 'rgba(255,150,60,.25)'; g.beginPath(); g.ellipse(tx, ty - 12 * s, 22 * s * f, 22 * s * f, 0, 0, 6.283); g.fill();
    g.fillStyle = '#ff8a2a'; g.beginPath(); g.ellipse(tx, ty - 13 * s, 5 * s, 8 * s * f, 0, 0, 6.283); g.fill();
    g.fillStyle = '#ffe08a'; g.beginPath(); g.ellipse(tx, ty - 12 * s, 2.5 * s, 4 * s * f, 0, 0, 6.283); g.fill();
  }
}

// ---------- silhuetas para a borda da tela ----------
// devolve canvas: {arca, ferrugem, torre} com faixa de névoa; a cor é clara (distância) e a luz vem por cima à noite
export function horizonSprites() {
  // bordas desfeitas: a faixa de chão de cada desenho some para os lados e para baixo (sem caixa dura na tela)
  const soft = (g, w, h) => {
    g.globalCompositeOperation = 'destination-in';
    const lx = g.createLinearGradient(0, 0, w, 0); lx.addColorStop(0, 'rgba(0,0,0,0)'); lx.addColorStop(.22, '#000'); lx.addColorStop(.78, '#000'); lx.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = lx; g.fillRect(0, 0, w, h);
    const ly = g.createLinearGradient(0, 0, 0, h); ly.addColorStop(0, '#000'); ly.addColorStop(.8, '#000'); ly.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = ly; g.fillRect(0, 0, w, h);
    g.globalCompositeOperation = 'source-over';
  };
  const make = (w, h, fn) => { const c = canvas(w, h), g = c.getContext('2d'); fn(g, w, h); if (fn.length >= 3) soft(g, w, h); return c; };
  const pale = { a: '#c8b8a0', b: '#b0a088', smoke1: '#8a7a6e', smoke2: '#a89a8a', storm: '#d8c0a0' };
  const out = {};
  out.arca = make(200, 170, (g, w, h) => drawArca(g, 22, h - 14, 1, pale, false));
  out.arcaN = make(200, 170, (g, w, h) => drawArca(g, 22, h - 14, 1, { a: 'rgba(0,0,0,0)', b: 'rgba(0,0,0,0)' }, true));
  out.ferrugem = make(230, 170, (g, w, h) => drawFerrugem(g, 20, h - 14, 1, pale, false, 0));
  out.ferrugemN = make(230, 170, (g, w, h) => { const t = { a: 'rgba(0,0,0,0)', smoke1: 'rgba(0,0,0,0)', smoke2: 'rgba(0,0,0,0)' }; drawFerrugem(g, 20, h - 14, 1, t, true, 0); });
  out.torre = make(120, 260, (g, w, h) => drawTorre(g, 46, h - 12, 1, pale, false, 0));
  out.torreN = make(120, 260, (g, w, h) => drawTorre(g, 46, h - 12, 1, { a: 'rgba(0,0,0,0)' }, true, 0));
  // névoa redonda atrás de cada um (faixa de horizonte)
  out.haze = make(128, 128, g => { const r = g.createRadialGradient(64, 64, 4, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,.9)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
  return out;
}

// ---------- cena pintada do mirante ----------
const SKY = [
  [0, '#0c1230', '#1c2448', '#2a2c44'], [5, '#2a2446', '#8a5a78', '#e8a090'], [6.5, '#6a8ac8', '#e8b0a0', '#f6d0a8'],
  [9, '#2a6ad8', '#6aa8e8', '#f0dcc0'], [12, '#1e5ad0', '#4a92e8', '#f4e4c8'], [16, '#2a62c8', '#78a8d8', '#f6d8a8'],
  [18, '#4a4a90', '#e07a4a', '#f8b860'], [19.4, '#1e2050', '#7a4a6a', '#c86a4a'], [21, '#0c1230', '#1c2448', '#2a2c44'], [24, '#0c1230', '#1c2448', '#2a2c44'],
];
function skyAt(h) { for (let i = 0; i < SKY.length - 1; i++) if (h >= SKY[i][0] && h <= SKY[i + 1][0]) return [SKY[i], SKY[i + 1], (h - SKY[i][0]) / (SKY[i + 1][0] - SKY[i][0])]; return [SKY[0], SKY[1], 0]; }
function mixHex(a, b, t) { const pa = parseInt(a.slice(1), 16), pb = parseInt(b.slice(1), 16); const r = Math.round(lerp(pa >> 16, pb >> 16, t)), g = Math.round(lerp(pa >> 8 & 255, pb >> 8 & 255, t)), bl = Math.round(lerp(pa & 255, pb & 255, t)); return `rgb(${r},${g},${bl})`; }

// pinta a cena em c (480x270); h = hora; T = tempo para animar fogo e fumaça
export function paintMirante(c, h, T) {
  const W = c.width, H = c.height, g = c.getContext('2d');
  g.imageSmoothingEnabled = false;
  const [A, B, t] = skyAt(h), night = h < 5.5 || h > 19.6;
  const sk = g.createLinearGradient(0, 0, 0, H * .62);
  sk.addColorStop(0, mixHex(A[1], B[1], t)); sk.addColorStop(.6, mixHex(A[2], B[2], t)); sk.addColorStop(1, mixHex(A[3], B[3], t));
  g.fillStyle = sk; g.fillRect(0, 0, W, H);
  if (night) { R = new Rng(5); g.fillStyle = '#e8e4f0'; for (let i = 0; i < 90; i++) g.fillRect(rnd(0, W) | 0, rnd(0, H * .5) | 0, 1, 1); }
  // sol ou lua
  const sx = W * (.15 + clamp((h - 6) / 13, 0, 1) * .7), sy = H * (.5 - Math.sin(clamp((h - 6) / 13, 0, 1) * Math.PI) * .38);
  if (!night) { g.fillStyle = 'rgba(255,240,200,.35)'; g.beginPath(); g.arc(sx, sy, 18, 0, 6.283); g.fill(); g.fillStyle = '#fff6dc'; g.beginPath(); g.arc(sx, sy, 9, 0, 6.283); g.fill(); }
  else { g.fillStyle = '#e8e4d0'; g.beginPath(); g.arc(W * .8, H * .16, 7, 0, 6.283); g.fill(); g.fillStyle = mixHex(A[1], B[1], t); g.beginPath(); g.arc(W * .8 + 3, H * .16 - 2, 6, 0, 6.283); g.fill(); }
  const hz = H * .6; // linha do horizonte
  const distant = night ? { a: '#2a2a40', b: '#34344c', smoke1: '#1a1a26', smoke2: '#2a2a3a', storm: '#4a4250', smokeA: .9 } : { a: mixHex('#8a7a8a', '#b89a88', t), b: '#a08c84', smoke1: '#3a3034', smoke2: '#5a4a48', storm: '#e0c49a', smokeA: .9 };
  // direção real de cada gigante a partir do mirante: espalha os três na largura da cena
  const pos = {};
  const ang = GIANTS.map(G => Math.atan2(G.y - MESA.y, G.x - MESA.x));
  const a0 = Math.min(...ang) - .35, a1 = Math.max(...ang) + .35;
  GIANTS.forEach((G, i) => { pos[G.id] = W * (.08 + .84 * (ang[i] - a0) / (a1 - a0)); });
  // mesas e serras distantes
  g.fillStyle = night ? '#1a1c2c' : mixHex('#b49a88', '#c8a890', t);
  g.beginPath(); g.moveTo(0, hz); for (let x = 0; x <= W; x += 6) g.lineTo(x, hz - 6 - fbm(x * .02) * 20); g.lineTo(W, hz); g.fill();
  drawArca(g, pos.arca - 50, hz - 2, .62, distant, night);
  drawFerrugem(g, pos.ferrugem - 60, hz - 2, .55, distant, night, T);
  drawTorre(g, pos.torre - 4, hz - 2, .52, distant, true, T);
  // planície de sal e dunas
  const pl = g.createLinearGradient(0, hz, 0, H); pl.addColorStop(0, night ? '#3a3a4a' : '#e8dcc4'); pl.addColorStop(1, night ? '#24242e' : '#d8b888');
  g.fillStyle = pl; g.fillRect(0, hz, W, H - hz);
  g.fillStyle = night ? '#2e2e3a' : '#d2ad78';
  for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(0, H); const y0 = hz + 14 + k * 18; for (let x = 0; x <= W; x += 8) g.lineTo(x, y0 + Math.sin(x * .02 + k * 2) * 5 + k * 2); g.lineTo(W, H); g.fill(); g.fillStyle = night ? '#282832' : ['#c89e6c', '#bc9260', '#b08656'][k % 3]; }
  // estrada velha
  // faixa que afina em direção ao horizonte (perspectiva), com o tracejado do meio
  const bz = t => { const a = 1 - t; return [a * a * W * .1 + 2 * a * t * W * .45 + t * t * W * .62, a * a * H + 2 * a * t * (hz + 30) + t * t * (hz + 6)]; };
  const L = [], Rr = [];
  for (let i = 0; i <= 40; i++) { const t = i / 40, [x, y] = bz(t), w = lerp(34, 1.5, Math.pow(t, .7)); L.push([x - w, y]); Rr.push([x + w, y]); }
  g.fillStyle = night ? '#1e1e26' : '#6a6058'; g.beginPath(); g.moveTo(...L[0]); for (const q of L) g.lineTo(...q); for (const q of Rr.reverse()) g.lineTo(...q); g.fill();
  g.fillStyle = night ? '#4a4430' : '#d8b860';
  for (let i = 2; i < 36; i += 3) { const [x, y] = bz(i / 40), w = lerp(3, .5, i / 40); g.fillRect(Math.round(x - w / 2), Math.round(y), Math.max(1, Math.round(w)), Math.max(1, Math.round(w * 1.5))); }
  // primeiro plano: grade da caixa-d'água e o andarilho sentado de costas
  g.fillStyle = night ? '#120e0c' : '#3a2416'; g.fillRect(0, H - 34, W, 34);
  g.fillStyle = night ? '#1c1612' : '#5a3a22'; g.fillRect(0, H - 34, W, 4);
  for (let x = 6; x < W; x += 22) { g.fillStyle = night ? '#16120e' : '#2e1e12'; g.fillRect(x, H - 64, 3, 32); }
  g.fillRect(0, H - 66, W, 3);
  const px = W * .5, py = H - 34;
  g.fillStyle = night ? '#0a0806' : '#2a1a10';
  g.fillRect(px - 10, py - 26, 20, 22); g.beginPath(); g.arc(px, py - 32, 7, 0, 6.283); g.fill(); g.fillRect(px - 14, py - 6, 28, 6);
  g.fillStyle = night ? '#2a0e0a' : '#9a4a36'; g.fillRect(px - 7, py - 28, 14, 3); g.fillRect(px + 6, py - 27, 8, 2);
}
function fbm(x) { return (Math.sin(x) * .5 + .5) * .6 + (Math.sin(x * 2.3 + 1) * .5 + .5) * .3 + hash(x | 0, 3) * .1; }
