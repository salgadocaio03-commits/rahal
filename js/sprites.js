// Rahal: arte feita em código. Cada desenho é feito uma vez num canvas ("crisp": paleta presa e contorno escuro)
// e depois vira textura do PixiJS em render.js. Os primeiros vêm do protótipo da Terra Firme.
import { TS, lerp, crisp, sh, Rng, canvas, hex, hash, fb, cell, RUST, METAL, CONC, BONE, WOOD, MUD, ROCK, CLOTH } from './core.js?v=0.3.0';
import { MINE, mineTile } from './lugares.js?v=0.3.0';

export const SPR = {};       // nome -> canvas
let R = new Rng(7);
const rnd = (a, b) => R.r(a, b);
const seed = s => { R = new Rng(s); };

function legF(g) {
  return (x0, y0, x1, y1, w, c) => { g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'square'; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); };
}

// ---------- do protótipo ----------
function mkAntenna() {
  seed(7);
  return crisp(230, 250, g => {
    g.fillStyle = CONC[2]; g.beginPath(); g.moveTo(50, 222); g.lineTo(180, 222); g.lineTo(196, 246); g.lineTo(36, 246); g.fill(); g.fillStyle = CONC[3]; g.fillRect(50, 222, 130, 5); g.fillStyle = CONC[1]; g.fillRect(36, 242, 160, 4);
    const leg = legF(g);
    leg(78, 228, 104, 128, 6, RUST[2]); leg(156, 228, 130, 128, 6, RUST[1]); leg(78, 228, 104, 128, 2, RUST[4]);
    for (let i = 0; i < 4; i++) { const t0 = i / 4, t1 = (i + 1) / 4, ax = lerp(78, 104, t0), ay = lerp(228, 128, t0), bx = lerp(156, 130, t0), by = ay, cx2 = lerp(78, 104, t1), cy2 = lerp(228, 128, t1), dx = lerp(156, 130, t1); leg(ax, ay, dx, cy2, 2, RUST[2]); leg(bx, by, cx2, cy2, 2, RUST[1]); leg(ax, ay, bx, by, 2, RUST[3]); }
    g.fillStyle = METAL[2]; g.fillRect(96, 108, 42, 26); g.fillStyle = METAL[3]; g.fillRect(96, 108, 42, 5); g.fillStyle = METAL[1]; g.fillRect(132, 108, 6, 26);
    g.save(); g.translate(112, 80); g.rotate(-.42);
    g.fillStyle = RUST[1]; g.beginPath(); g.ellipse(4, 6, 98, 58, 0, 0, 6.283); g.fill();
    const ramp = [RUST[2], RUST[3], RUST[4], RUST[5], RUST[6]]; for (let i = 0; i < 5; i++) { g.fillStyle = ramp[i]; g.beginPath(); g.ellipse(-i * 6, -i * 4, 94 - i * 14, 54 - i * 8.5, 0, 0, 6.283); g.fill(); }
    g.strokeStyle = RUST[2]; g.lineWidth = 1.5; for (let a = 0; a < 6.28; a += .52) { g.beginPath(); g.moveTo(-8, -6); g.lineTo(Math.cos(a) * 94, Math.sin(a) * 54); g.stroke(); }
    for (const r of [.35, .62, .86]) { g.beginPath(); g.ellipse(-8 * (1 - r), -6 * (1 - r), 94 * r, 54 * r, 0, 0, 6.283); g.stroke(); }
    g.fillStyle = RUST[0]; g.beginPath(); g.moveTo(30, 10); g.lineTo(84, 6); g.lineTo(74, 34); g.lineTo(34, 30); g.fill();
    g.strokeStyle = METAL[1]; g.lineWidth = 2; g.beginPath(); g.moveTo(32, 31); g.lineTo(76, 14); g.stroke();
    g.fillStyle = RUST[2]; for (let i = 0; i < 14; i++) { const x = rnd(-70, 70), y = rnd(-30, 30); g.fillRect(x, y, 2, rnd(4, 12)); }
    g.restore();
    leg(60, 70, 104, 22, 3, METAL[2]); leg(160, 52, 104, 22, 3, METAL[2]); leg(108, 120, 104, 22, 3, METAL[1]);
    g.fillStyle = METAL[3]; g.fillRect(96, 12, 16, 14); g.fillStyle = METAL[4]; g.fillRect(96, 12, 16, 3); g.fillStyle = METAL[1]; g.fillRect(108, 12, 4, 14);
  }, [RUST, METAL, CONC]);
}
function mkTower() {
  return crisp(74, 300, g => {
    const leg = legF(g);
    g.fillStyle = CONC[2]; g.fillRect(8, 286, 58, 12); g.fillStyle = CONC[3]; g.fillRect(8, 286, 58, 3);
    leg(14, 290, 32, 20, 4, METAL[2]); leg(60, 290, 42, 20, 4, METAL[1]); leg(14, 290, 32, 20, 1.5, METAL[4]);
    for (let i = 0; i < 12; i++) { const y0 = 290 - i * 22, y1 = y0 - 22, x0a = lerp(14, 32, (290 - y0) / 270), x0b = lerp(60, 42, (290 - y0) / 270), x1a = lerp(14, 32, (290 - y1) / 270), x1b = lerp(60, 42, (290 - y1) / 270); leg(x0a, y0, x1b, y1, 1.6, i % 3 ? METAL[2] : RUST[3]); leg(x0b, y0, x1a, y1, 1.6, METAL[1]); leg(x0a, y0, x0b, y0, 2, METAL[3]); }
    g.fillStyle = METAL[2]; g.fillRect(24, 26, 26, 6); g.fillStyle = METAL[3]; g.fillRect(24, 26, 26, 2); leg(37, 26, 37, 4, 2, METAL[3]);
    g.fillStyle = RUST[3]; g.fillRect(26, 120, 6, 10); g.fillRect(44, 200, 5, 12);
  }, [METAL, RUST, CONC]);
}
function mkTruck(flip) {
  return crisp(140, 86, g => {
    if (flip) { g.translate(140, 0); g.scale(-1, 1); }
    g.fillStyle = METAL[0]; for (const [x, y] of [[26, 66], [96, 68], [118, 68]]) { g.beginPath(); g.ellipse(x, y, 11, 9, 0, 0, 6.283); g.fill(); }
    g.fillStyle = RUST[2]; g.fillRect(50, 30, 86, 34); g.fillStyle = RUST[3]; g.fillRect(50, 30, 86, 6); g.fillStyle = RUST[1]; g.fillRect(50, 58, 86, 6);
    for (let x = 56; x < 134; x += 10) { g.fillStyle = RUST[1]; g.fillRect(x, 38, 2, 18); }
    g.fillStyle = RUST[3]; g.fillRect(6, 22, 48, 42); g.fillStyle = RUST[4]; g.fillRect(6, 22, 48, 7); g.fillStyle = RUST[5]; g.fillRect(8, 24, 30, 3);
    g.fillStyle = METAL[0]; g.fillRect(10, 30, 34, 16); g.fillStyle = '#4a5a60'; g.fillRect(12, 32, 12, 12); g.fillStyle = METAL[1]; g.beginPath(); g.moveTo(26, 32); g.lineTo(42, 32); g.lineTo(34, 44); g.fill();
    g.fillStyle = RUST[1]; g.fillRect(6, 52, 48, 12); g.fillStyle = METAL[3]; g.fillRect(4, 56, 10, 4); g.fillStyle = METAL[2]; g.fillRect(4, 48, 6, 6);
    g.fillStyle = RUST[0]; g.fillRect(20, 48, 10, 6); g.fillRect(70, 44, 8, 8); g.fillStyle = RUST[5]; g.fillRect(60, 32, 14, 2);
    g.fillStyle = '#c39b66'; g.beginPath(); g.moveTo(80, 86); g.quadraticCurveTo(110, 54, 140, 72); g.lineTo(140, 86); g.fill(); g.fillStyle = '#d2ad78'; g.beginPath(); g.moveTo(92, 86); g.quadraticCurveTo(116, 62, 140, 76); g.lineTo(140, 86); g.fill();
  }, [RUST, METAL, ['#4a5a60', '#c39b66', '#d2ad78']]);
}
function mkRibs() {
  return crisp(220, 130, g => {
    g.lineCap = 'round'; g.strokeStyle = BONE[2]; g.lineWidth = 9; g.beginPath(); g.moveTo(10, 120); g.quadraticCurveTo(110, 110, 210, 124); g.stroke();
    for (let i = 0; i < 6; i++) {
      const x = 30 + i * 32, h = 70 + Math.sin(i * 1.3) * 18 + (i === 2 || i === 3 ? 20 : 0);
      for (const s of [0, 1]) { g.strokeStyle = s ? BONE[4] : BONE[1]; g.lineWidth = s ? 3 : 8; g.beginPath(); g.moveTo(x, 120); g.quadraticCurveTo(x - 28, 120 - h * 1.1, x + 18, 120 - h); g.stroke(); }
      g.strokeStyle = BONE[3]; g.lineWidth = 5; g.beginPath(); g.moveTo(x - 1, 118); g.quadraticCurveTo(x - 26, 120 - h * 1.08, x + 16, 122 - h); g.stroke();
    }
    g.fillStyle = BONE[3]; for (let i = 0; i < 10; i++) g.fillRect(14 + i * 20, 116, 10, 6); g.fillStyle = '#c39b66'; g.beginPath(); g.ellipse(110, 128, 110, 7, 0, 0, 6.283); g.fill();
  }, [BONE, ['#c39b66', '#b38a58']]);
}
function mkSlab(v) {
  return crisp(96, 70, g => {
    g.fillStyle = CONC[1]; g.beginPath(); g.moveTo(4, 66); g.lineTo(4, 22); g.lineTo(18, 10); g.lineTo(30, 18); g.lineTo(46, 4); g.lineTo(62, 16); g.lineTo(70, 30); g.lineTo(92, 40); g.lineTo(92, 66); g.fill();
    g.fillStyle = CONC[2]; g.beginPath(); g.moveTo(4, 22); g.lineTo(18, 10); g.lineTo(30, 18); g.lineTo(46, 4); g.lineTo(62, 16); g.lineTo(70, 30); g.lineTo(92, 40); g.lineTo(92, 46); g.lineTo(4, 30); g.fill();
    g.fillStyle = CONC[0]; g.fillRect(4, 58, 88, 8); for (const x of [22, 50, 74]) { g.fillStyle = CONC[0]; g.fillRect(x, 30, 2, 26); }
    g.strokeStyle = RUST[2]; g.lineWidth = 2; for (const [x, y, a] of [[18, 10, -1.2], [46, 4, -1.5], [62, 16, -.9]]) { g.beginPath(); g.moveTo(x, y + 4); g.lineTo(x + Math.cos(a) * 12, y + Math.sin(a) * 14); g.stroke(); }
    g.fillStyle = RUST[1]; g.fillRect(36, 40, 10, 5); g.fillStyle = '#d2ad78'; g.beginPath(); g.ellipse(v ? 20 : 70, 66, 26, 6, 0, 0, 6.283); g.fill();
  }, [CONC, RUST, ['#d2ad78']]);
}
function mkDrum(c) {
  return crisp(20, 26, g => { g.fillStyle = sh(c, -.35); g.fillRect(1, 4, 18, 21); g.fillStyle = c; g.fillRect(1, 4, 12, 21); g.fillStyle = sh(c, .25); g.fillRect(3, 4, 3, 21); g.fillStyle = sh(c, -.5); g.fillRect(1, 10, 18, 2); g.fillRect(1, 18, 18, 2); g.fillStyle = sh(c, .1); g.beginPath(); g.ellipse(10, 4, 9, 3.5, 0, 0, 6.283); g.fill(); g.fillStyle = sh(c, -.4); g.beginPath(); g.ellipse(10, 4, 6, 2, 0, 0, 6.283); g.fill(); g.fillStyle = RUST[2]; g.fillRect(8, 13, 6, 4); g.fillRect(4, 21, 4, 3); });
}
function mkTires() {
  return crisp(30, 26, g => { for (const [x, y] of [[15, 20], [15, 13], [15, 6]]) { g.fillStyle = METAL[0]; g.beginPath(); g.ellipse(x, y, 14, 6, 0, 0, 6.283); g.fill(); g.fillStyle = METAL[1]; g.beginPath(); g.ellipse(x - 1, y - 1, 12, 4, 0, 0, 6.283); g.fill(); g.fillStyle = '#1a1a1c'; g.beginPath(); g.ellipse(x, y, 6, 2.5, 0, 0, 6.283); g.fill(); } }, [METAL, ['#1a1a1c']]);
}
function mkSign(txt, w) {
  w = w || 40;
  return crisp(w, 52, g => { g.fillStyle = WOOD[1]; g.fillRect(w / 2 - 3, 18, 5, 34); g.fillStyle = WOOD[3]; g.fillRect(w / 2 - 3, 18, 2, 34); g.fillStyle = METAL[3]; g.fillRect(1, 2, w - 2, 18); g.fillStyle = METAL[4]; g.fillRect(1, 2, w - 2, 3); g.fillStyle = RUST[3]; g.fillRect(w - 14, 10, 10, 8); g.fillRect(3, 14, 6, 5); g.fillStyle = METAL[0]; g.font = 'bold 9px monospace'; g.fillText(txt, 3, 15); }, [METAL, WOOD, RUST]);
}
function mkCot() { return crisp(26, 40, g => { g.fillStyle = WOOD[1]; g.fillRect(1, 2, 24, 37); g.fillStyle = '#6a6a4e'; g.fillRect(3, 4, 20, 33); g.fillStyle = '#82825e'; g.fillRect(3, 4, 12, 33); g.fillStyle = '#b0a88a'; g.fillRect(4, 5, 18, 7); g.fillStyle = '#5a5a40'; g.fillRect(3, 22, 20, 2); }); }
function mkCrate() { return crisp(24, 22, g => { g.fillStyle = WOOD[2]; g.fillRect(0, 2, 24, 20); g.fillStyle = WOOD[3]; g.fillRect(0, 2, 24, 3); g.fillStyle = WOOD[1]; for (let x = 0; x < 24; x += 6) g.fillRect(x, 6, 1, 16); g.fillRect(0, 12, 24, 2); }, [WOOD]); }
function mkShelf() {
  return crisp(30, 30, g => {
    g.fillStyle = METAL[1]; g.fillRect(0, 0, 30, 30); g.fillStyle = METAL[0]; g.fillRect(2, 2, 26, 26); g.fillStyle = METAL[3]; for (const y of [9, 18, 27]) g.fillRect(0, y, 30, 2);
    const it = [[3, 3, '#b8a050'], [9, 4, '#8a3a26'], [15, 3, '#c8c0a8'], [21, 5, '#4a6a4a'], [4, 12, '#c8662e'], [12, 13, '#9a9aa0'], [19, 12, '#6a8aa0'], [5, 21, '#b8a050'], [14, 22, '#8a6440']];
    for (const [x, y, c] of it) { g.fillStyle = c; g.fillRect(x, y, 5, 6); g.fillStyle = sh(c, .25); g.fillRect(x, y, 5, 1); }
  });
}
function mkScrub(v) { seed(31 + v); return crisp(22, 18, g => { const C = ['#6a5a30', '#8a7838', '#a8944a', '#c8b468']; g.lineCap = 'round'; for (let i = 0; i < 9; i++) { const x = 11 + rnd(-7, 7), h = rnd(8, 16), a = rnd(-.6, .6); g.strokeStyle = C[i % 4]; g.lineWidth = 1.3; g.beginPath(); g.moveTo(x, 17); g.quadraticCurveTo(x + a * 6, 17 - h * .6, x + a * 12, 17 - h); g.stroke(); } }); }

// ---------- paredes e telhados ----------
function mkZincWall(south, v) {
  const H = south ? 10 : 48;
  seed(11 + v * 7);
  return crisp(32, H, g => {
    for (let x = 0; x < 32; x++) { const p = x % 4; g.fillStyle = p === 0 ? METAL[4] : p === 1 ? METAL[3] : p === 2 ? METAL[2] : METAL[1]; g.fillRect(x, 0, 1, H); }
    for (let i = 0; i < 4; i++) { const x = rnd(0, 26), y = rnd(0, H - 6); g.fillStyle = RUST[i % 2 ? 2 : 3]; g.fillRect(x, y, rnd(3, 8), rnd(3, 10)); }
    g.fillStyle = RUST[1]; g.fillRect(0, H - 5, 32, 5); g.fillStyle = RUST[3]; g.fillRect(0, H - 6, 32, 1); g.fillStyle = METAL[1]; g.fillRect(0, 0, 32, 2);
    if (!south && (v === 1 || v === 3)) { g.fillStyle = '#232a2c'; g.fillRect(8, 12, 16, 12); g.fillStyle = '#5a6a6e'; g.fillRect(8, 12, 16, 2); g.fillStyle = WOOD[2]; g.fillRect(6, 24, 20, 3); g.fillStyle = WOOD[3]; g.fillRect(9, 14, 6, 1); }
  }, [METAL, RUST, WOOD, ['#232a2c', '#5a6a6e']], false);
}
function mkMudWall(south, v) {
  const H = south ? 10 : 48;
  seed(51 + v * 13);
  return crisp(32, H, g => {
    g.fillStyle = MUD[3]; g.fillRect(0, 0, 32, H); g.fillStyle = MUD[4]; g.fillRect(0, 0, 32, 3);
    for (let i = 0; i < 7; i++) { g.fillStyle = i % 2 ? MUD[2] : MUD[4]; g.fillRect(rnd(0, 28), rnd(3, H - 4), rnd(3, 9), rnd(1, 3)); }
    g.fillStyle = MUD[2]; g.fillRect(0, H - 6, 32, 6); g.fillStyle = MUD[1]; g.fillRect(0, H - 2, 32, 2);
    if (!south && v === 2) { g.fillStyle = '#2a1a12'; g.fillRect(10, 12, 12, 14); g.fillStyle = WOOD[2]; g.fillRect(9, 11, 14, 2); g.fillRect(9, 26, 14, 2); g.fillStyle = WOOD[3]; g.fillRect(15, 12, 2, 14); }
    if (!south && v === 0) { g.fillStyle = CLOTH[(v * 3 + 1) % CLOTH.length]; g.fillRect(4, 14, 8, 12); g.fillStyle = sh(CLOTH[1], -.3); g.fillRect(4, 24, 8, 2); }
  }, [MUD, WOOD, CLOTH, ['#2a1a12']], false);
}
// telhado com fachada (a parede sul com a porta), como no protótipo; generalizado para qualquer prédio
export function mkRoof(b) {
  const cols = b.x1 - b.x0 + 1, rows = b.y1 - b.y0 + 1;
  const w = cols * TS + 16, h = rows * TS + 16;
  seed(b.x0 * 31 + b.y0);
  if (b.mat === 'zinco') return crisp(w, h + 48, g => {
    for (let x = 0; x < w; x++) { const sheet = Math.floor(x / 26), p = x % 4, base = sheet % 4 === 2 ? RUST : METAL, off = sheet % 4 === 2 ? 2 : 1; g.fillStyle = p === 0 ? base[off + 3] : p === 1 ? base[off + 2] : p === 2 ? base[off + 1] : base[off]; g.fillRect(x, 0, 1, h); }
    g.fillStyle = METAL[0]; g.fillRect(0, h - 4, w, 4); g.fillStyle = METAL[4]; g.fillRect(0, 0, w, 2);
    g.fillStyle = '#2a1e14'; g.fillRect(w * .62, 18, 18, 30); g.fillStyle = WOOD[1]; g.fillRect(w * .62, 24, 18, 2); g.fillRect(w * .62, 36, 18, 2);
    for (let i = 0; i < 10; i++) { g.fillStyle = RUST[i % 3 + 2]; g.fillRect(rnd(0, w - 8), rnd(0, h - 8), rnd(4, 12), rnd(3, 9)); }
    for (let i = 0; i < 3; i++) { const x = rnd(16, w - 16), y = rnd(10, h - 16); g.fillStyle = CONC[2]; g.beginPath(); g.ellipse(x, y, 6, 4, 0, 0, 6.283); g.fill(); g.fillStyle = CONC[3]; g.fillRect(x - 4, y - 3, 4, 2); }
    for (let tx = 0; tx < cols; tx++) {
      const x = 8 + tx * 32;
      if (b.x0 + tx === b.door) { g.fillStyle = '#1e1610'; g.fillRect(x + 4, h + 6, 24, 42); g.fillStyle = METAL[2]; g.fillRect(x + 4, h + 6, 10, 42); g.fillStyle = METAL[3]; g.fillRect(x + 4, h + 6, 3, 42); continue; }
      for (let k = 0; k < 32; k++) { const p = k % 4; g.fillStyle = p === 0 ? METAL[4] : p === 1 ? METAL[3] : p === 2 ? METAL[2] : METAL[1]; g.fillRect(x + k, h, 1, 48); }
      g.fillStyle = RUST[1]; g.fillRect(x, h + 43, 32, 5); g.fillStyle = RUST[3]; g.fillRect(x + ((tx * 13) % 20), h + 10 + ((tx * 7) % 14), 7, 9);
    }
  }, [METAL, RUST, WOOD, CONC, ['#2a1e14', '#1e1610']]);
  // barro: telhado plano com mureta, vigas saindo, panos secando e potes
  return crisp(w, h + 48, g => {
    g.fillStyle = MUD[4]; g.fillRect(0, 0, w, h); g.fillStyle = MUD[3];
    for (let i = 0; i < 40; i++) g.fillRect(rnd(4, w - 8), rnd(4, h - 8), rnd(4, 14), rnd(1, 3));
    g.fillStyle = MUD[5]; g.fillRect(0, 0, w, 5); g.fillRect(0, 0, 5, h); g.fillStyle = MUD[2]; g.fillRect(w - 5, 0, 5, h); g.fillRect(0, h - 6, w, 6);
    g.fillStyle = MUD[3]; g.fillRect(5, 5, w - 10, 3);
    for (let i = 0; i < 2; i++) { const x = rnd(14, w - 40), y = rnd(14, h - 30); g.fillStyle = WOOD[1]; g.fillRect(x, y + 10, 30, 2); g.fillStyle = CLOTH[(b.x0 + i * 3) % CLOTH.length]; g.fillRect(x + 3, y + 12, 10, 12); g.fillStyle = CLOTH[(b.x0 + i * 3 + 2) % CLOTH.length]; g.fillRect(x + 16, y + 12, 9, 10); }
    for (let i = 0; i < 3; i++) { const x = rnd(12, w - 16), y = rnd(12, h - 14); g.fillStyle = MUD[1]; g.beginPath(); g.ellipse(x, y, 5, 5, 0, 0, 6.283); g.fill(); g.fillStyle = MUD[0]; g.beginPath(); g.ellipse(x, y - 1, 2.5, 2.5, 0, 0, 6.283); g.fill(); }
    g.fillStyle = WOOD[2]; for (let x = 18; x < w - 10; x += 34) { g.fillRect(x, h - 2, 5, 6); g.fillStyle = WOOD[3]; g.fillRect(x, h - 2, 5, 1); g.fillStyle = WOOD[2]; }
    for (let tx = 0; tx < cols; tx++) {
      const x = 8 + tx * 32;
      g.fillStyle = MUD[3]; g.fillRect(x, h, 32, 48); g.fillStyle = MUD[4]; g.fillRect(x, h, 32, 3);
      for (let i = 0; i < 4; i++) { g.fillStyle = i % 2 ? MUD[2] : MUD[4]; g.fillRect(x + rnd(0, 26), h + rnd(5, 40), rnd(3, 8), 2); }
      g.fillStyle = MUD[2]; g.fillRect(x, h + 42, 32, 6);
      if (b.x0 + tx === b.door) { g.fillStyle = '#2a1a12'; g.beginPath(); g.moveTo(x + 5, h + 48); g.lineTo(x + 5, h + 16); g.quadraticCurveTo(x + 16, h + 4, x + 27, h + 16); g.lineTo(x + 27, h + 48); g.fill(); g.fillStyle = CLOTH[(b.x0 + b.y0) % 5]; g.fillRect(x + 7, h + 16, 18, 22); g.fillStyle = sh(CLOTH[(b.x0 + b.y0) % 5], -.3); g.fillRect(x + 7, h + 34, 18, 4); g.fillRect(x + 15, h + 16, 2, 22); }
      else if ((tx + b.x0) % 3 === 1) { g.fillStyle = '#2a1a12'; g.fillRect(x + 11, h + 14, 10, 10); g.fillStyle = WOOD[2]; g.fillRect(x + 10, h + 24, 12, 2); }
    }
  }, [MUD, WOOD, CLOTH, ['#2a1a12']]);
}

// ---------- novos (Fase 1) ----------
function mkRock(size, v) {
  seed(91 + v * 17 + size * 5);
  const W = [30, 64, 120][size], H = [22, 44, 84][size];
  return crisp(W, H, g => {
    const n = 3 + size * 2;
    for (let i = 0; i < n; i++) {
      const cx = W * (.2 + .6 * (i / (n - 1 || 1))) + rnd(-4, 4), cy = H * .62 + rnd(-H * .15, H * .1), r = rnd(.22, .34) * W;
      g.fillStyle = ROCK[1]; g.beginPath(); g.ellipse(cx, cy, r, r * .78, 0, 0, 6.283); g.fill();
      g.fillStyle = ROCK[2]; g.beginPath(); g.ellipse(cx - r * .1, cy - r * .12, r * .9, r * .66, 0, 0, 6.283); g.fill();
      g.fillStyle = ROCK[3]; g.beginPath(); g.ellipse(cx - r * .25, cy - r * .3, r * .6, r * .4, 0, 0, 6.283); g.fill();
      g.fillStyle = ROCK[4]; g.beginPath(); g.ellipse(cx - r * .35, cy - r * .42, r * .28, r * .16, 0, 0, 6.283); g.fill();
    }
    g.strokeStyle = ROCK[0]; g.lineWidth = 1.2; for (let i = 0; i < 2 + size; i++) { const x = rnd(W * .2, W * .8), y = rnd(H * .35, H * .8); g.beginPath(); g.moveTo(x, y); g.lineTo(x + rnd(-8, 8), y + rnd(4, 10)); g.stroke(); }
    g.fillStyle = '#e9e3d3'; for (let i = 0; i < size * 3; i++) g.fillRect(rnd(4, W - 6), rnd(H * .3, H * .5), 2, 1);
  }, [ROCK, ['#e9e3d3']]);
}
function mkMine() {
  seed(5);
  return crisp(300, 190, g => {
    // paredão de rocha
    g.fillStyle = ROCK[1]; g.beginPath(); g.moveTo(0, 190); g.lineTo(0, 40); g.lineTo(30, 20); g.lineTo(70, 30); g.lineTo(110, 4); g.lineTo(170, 14); g.lineTo(210, 2); g.lineTo(260, 26); g.lineTo(300, 22); g.lineTo(300, 190); g.fill();
    for (let i = 0; i < 26; i++) { const x = rnd(0, 300), y = rnd(10, 130), r = rnd(14, 34); g.fillStyle = [ROCK[2], ROCK[3], ROCK[1]][i % 3]; g.beginPath(); g.ellipse(x, y, r, r * .6, 0, 0, 6.283); g.fill(); g.fillStyle = ROCK[4]; g.beginPath(); g.ellipse(x - r * .3, y - r * .25, r * .35, r * .15, 0, 0, 6.283); g.fill(); }
    // veios de sal
    g.strokeStyle = '#e9e3d3'; g.lineWidth = 3; for (const [a, b, c, d] of [[20, 60, 80, 90], [190, 40, 260, 80], [230, 110, 290, 100]]) { g.beginPath(); g.moveTo(a, b); g.quadraticCurveTo((a + c) / 2, b - 12, c, d); g.stroke(); }
    // boca da mina
    g.fillStyle = '#0e0906'; g.beginPath(); g.moveTo(112, 190); g.lineTo(112, 112); g.quadraticCurveTo(150, 84, 188, 112); g.lineTo(188, 190); g.fill();
    g.fillStyle = '#1e140c'; g.fillRect(116, 120, 68, 6);
    // escoramento de madeira
    g.fillStyle = WOOD[2]; g.fillRect(104, 104, 12, 86); g.fillRect(184, 104, 12, 86); g.fillRect(98, 98, 104, 12);
    g.fillStyle = WOOD[3]; g.fillRect(104, 104, 3, 86); g.fillRect(184, 104, 3, 86); g.fillRect(98, 98, 104, 3);
    g.fillStyle = WOOD[1]; g.fillRect(98, 108, 104, 2);
    // pedras soltas dos lados da entrada (o caminho do meio fica livre: é por onde os guardas passam)
    for (let i = 0; i < 6; i++) { const x = i < 3 ? rnd(116, 128) : rnd(172, 184), y = rnd(160, 186), r = rnd(4, 8); g.fillStyle = ROCK[2]; g.beginPath(); g.ellipse(x, y, r, r * .7, 0, 0, 6.283); g.fill(); g.fillStyle = ROCK[4]; g.fillRect(x - r * .4, y - r * .4, r * .5, 2); }
    // correntes penduradas
    g.strokeStyle = METAL[2]; g.lineWidth = 2; for (const x of [120, 178]) for (let y = 112; y < 150; y += 5) { g.beginPath(); g.ellipse(x, y, 2, 3, 0, 0, 6.283); g.stroke(); }
    // placa
    g.fillStyle = WOOD[1]; g.fillRect(212, 120, 4, 50); g.fillStyle = METAL[3]; g.fillRect(200, 114, 46, 16); g.fillStyle = RUST[3]; g.fillRect(200, 114, 46, 3); g.fillStyle = METAL[0]; g.font = 'bold 9px monospace'; g.fillText('MINA 3', 204, 126);
    // carrinho de sal virado
    g.fillStyle = RUST[2]; g.fillRect(36, 150, 44, 24); g.fillStyle = RUST[4]; g.fillRect(36, 150, 44, 4); g.fillStyle = '#efe9da'; g.beginPath(); g.ellipse(60, 150, 22, 7, 0, 0, 6.283); g.fill();
    g.fillStyle = METAL[0]; g.beginPath(); g.ellipse(44, 176, 6, 6, 0, 0, 6.283); g.fill(); g.beginPath(); g.ellipse(72, 176, 6, 6, 0, 0, 6.283); g.fill();
    // trilho saindo
    g.fillStyle = METAL[2]; g.fillRect(126, 182, 3, 8); g.fillRect(170, 182, 3, 8);
  }, [ROCK, WOOD, METAL, RUST, ['#0e0906', '#1e140c', '#efe9da', '#e9e3d3']]);
}
function mkWaterTower() {
  seed(9);
  return crisp(130, 250, g => {
    const leg = legF(g);
    g.fillStyle = CONC[2]; g.fillRect(14, 238, 104, 10); g.fillStyle = CONC[3]; g.fillRect(14, 238, 104, 3);
    leg(26, 240, 38, 110, 5, METAL[2]); leg(106, 240, 94, 110, 5, METAL[1]); leg(52, 240, 56, 110, 4, METAL[2]); leg(80, 240, 76, 110, 4, METAL[1]);
    for (let i = 0; i < 4; i++) { const y = 240 - i * 32; leg(lerp(26, 38, i / 4), y, lerp(106, 94, (i + 1) / 4), y - 32, 1.6, METAL[2]); leg(lerp(106, 94, i / 4), y, lerp(26, 38, (i + 1) / 4), y - 32, 1.6, RUST[2]); leg(lerp(26, 38, i / 4), y, lerp(106, 94, i / 4), y, 2, METAL[3]); }
    // escada
    leg(62, 238, 62, 96, 2, WOOD[3]); leg(70, 238, 70, 96, 2, WOOD[2]); for (let y = 100; y < 236; y += 8) leg(62, y, 70, y, 1.5, WOOD[3]);
    // plataforma com grade
    g.fillStyle = WOOD[2]; g.fillRect(16, 100, 98, 10); g.fillStyle = WOOD[3]; g.fillRect(16, 100, 98, 3);
    g.fillStyle = METAL[1]; for (let x = 18; x < 112; x += 10) g.fillRect(x, 84, 2, 18); g.fillRect(16, 84, 98, 2);
    // caixa
    g.fillStyle = RUST[2]; g.fillRect(26, 26, 78, 66); g.fillStyle = RUST[3]; g.fillRect(26, 26, 54, 66); g.fillStyle = RUST[4]; g.fillRect(30, 26, 8, 66);
    for (let y = 36; y < 90; y += 14) { g.fillStyle = RUST[1]; g.fillRect(26, y, 78, 2); }
    g.fillStyle = RUST[1]; g.beginPath(); g.moveTo(20, 28); g.lineTo(65, 4); g.lineTo(110, 28); g.fill(); g.fillStyle = RUST[3]; g.beginPath(); g.moveTo(20, 28); g.lineTo(65, 4); g.lineTo(65, 28); g.fill();
    g.fillStyle = METAL[0]; g.fillRect(64, 0, 2, 6);
    g.fillStyle = '#e9e3d3'; g.fillRect(40, 50, 3, 22); g.fillRect(52, 60, 2, 14);
  }, [RUST, METAL, CONC, WOOD, ['#e9e3d3']]);
}
// cobertura do posto: pilares e teto listrado (o teto some quando você passa embaixo)
function mkCanopyRoof() {
  seed(13);
  return crisp(250, 110, g => {
    g.fillStyle = '#c8c0b0'; g.fillRect(0, 0, 250, 96); g.fillStyle = '#e0d8c8'; g.fillRect(0, 0, 250, 6);
    for (let i = 0; i < 30; i++) { g.fillStyle = RUST[i % 3 + 2]; g.fillRect(rnd(0, 240), rnd(6, 90), rnd(4, 16), rnd(2, 6)); }
    g.fillStyle = '#9a3a2a'; g.fillRect(0, 96, 250, 7); g.fillStyle = '#e0d8c8'; for (let x = 0; x < 250; x += 28) g.fillRect(x, 96, 14, 7);
    g.fillStyle = METAL[1]; g.fillRect(0, 103, 250, 4);
    g.fillStyle = RUST[1]; g.fillRect(180, 20, 40, 40); g.fillStyle = '#0e0a07'; g.fillRect(184, 24, 30, 30);
    g.fillStyle = WOOD[2]; g.fillRect(30, 30, 50, 4); g.fillStyle = '#8a3a26'; g.fillRect(34, 8, 4, 24); g.fillStyle = '#c8553d'; g.fillRect(38, 8, 20, 12);
  }, [RUST, METAL, WOOD, ['#c8c0b0', '#e0d8c8', '#9a3a2a', '#0e0a07', '#8a3a26', '#c8553d']]);
}
function mkPillar() { return crisp(12, 80, g => { g.fillStyle = CONC[2]; g.fillRect(0, 0, 12, 80); g.fillStyle = CONC[4]; g.fillRect(0, 0, 4, 80); g.fillStyle = CONC[1]; g.fillRect(10, 0, 2, 80); g.fillStyle = '#9a3a2a'; g.fillRect(0, 60, 12, 6); g.fillStyle = '#e0d8c8'; g.fillRect(0, 66, 12, 4); }, [CONC, ['#9a3a2a', '#e0d8c8']]); }
function mkPump() {
  return crisp(22, 44, g => {
    g.fillStyle = '#9a3a2a'; g.fillRect(2, 6, 18, 36); g.fillStyle = '#c8553d'; g.fillRect(2, 6, 12, 36); g.fillStyle = '#e0d8c8'; g.fillRect(4, 10, 12, 8); g.fillStyle = METAL[0]; g.fillRect(6, 12, 8, 4);
    g.fillStyle = METAL[1]; g.fillRect(16, 20, 4, 14); g.fillStyle = '#e0d8c8'; g.fillRect(2, 2, 18, 5); g.fillStyle = RUST[2]; g.fillRect(4, 28, 8, 6);
  }, [METAL, RUST, ['#9a3a2a', '#c8553d', '#e0d8c8']]);
}
function mkBus() {
  seed(15);
  return crisp(210, 96, g => {
    g.fillStyle = METAL[0]; for (const x of [40, 160]) { g.beginPath(); g.ellipse(x, 82, 12, 10, 0, 0, 6.283); g.fill(); }
    g.fillStyle = '#b89a50'; g.fillRect(4, 18, 200, 62); g.fillStyle = '#d0b468'; g.fillRect(4, 18, 200, 8); g.fillStyle = '#8a7238'; g.fillRect(4, 66, 200, 14);
    for (let x = 14; x < 196; x += 26) { g.fillStyle = '#2a3236'; g.fillRect(x, 30, 20, 18); g.fillStyle = '#5a6a6e'; g.fillRect(x, 30, 20, 3); }
    for (let i = 0; i < 14; i++) { g.fillStyle = RUST[i % 3 + 2]; g.fillRect(rnd(4, 196), rnd(20, 76), rnd(4, 14), rnd(3, 10)); }
    g.fillStyle = '#3e6a6e'; g.beginPath(); g.moveTo(60, 50); g.lineTo(150, 50); g.lineTo(162, 70); g.lineTo(48, 70); g.fill(); g.fillStyle = '#5a8a8e'; for (let x = 60; x < 150; x += 18) g.fillRect(x, 50, 9, 20);
    g.fillStyle = WOOD[2]; g.fillRect(52, 70, 3, 22); g.fillRect(156, 70, 3, 22);
    g.fillStyle = METAL[3]; g.fillRect(170, 0, 3, 20); g.fillStyle = '#8a2e22'; g.fillRect(173, 0, 18, 10);
  }, [METAL, RUST, WOOD, ['#b89a50', '#d0b468', '#8a7238', '#2a3236', '#5a6a6e', '#3e6a6e', '#5a8a8e', '#8a2e22']]);
}
function mkTarp(c) {
  return crisp(90, 64, g => {
    g.fillStyle = WOOD[2]; g.fillRect(6, 20, 3, 44); g.fillRect(80, 20, 3, 44); g.fillStyle = WOOD[3]; g.fillRect(6, 20, 1, 44);
    g.fillStyle = sh(c, -.25); g.beginPath(); g.moveTo(0, 24); g.lineTo(46, 4); g.lineTo(90, 24); g.lineTo(84, 32); g.lineTo(6, 32); g.fill();
    g.fillStyle = c; g.beginPath(); g.moveTo(2, 22); g.lineTo(46, 4); g.lineTo(46, 28); g.lineTo(6, 28); g.fill();
    g.fillStyle = sh(c, .2); g.fillRect(10, 18, 30, 2);
    g.fillStyle = WOOD[2]; g.fillRect(20, 44, 50, 6); g.fillStyle = WOOD[1]; g.fillRect(24, 50, 3, 12); g.fillRect(62, 50, 3, 12);
    g.fillStyle = '#c8c0a8'; g.fillRect(26, 40, 8, 4); g.fillStyle = '#8a6440'; g.fillRect(40, 39, 10, 5); g.fillStyle = '#4a6a7a'; g.fillRect(54, 40, 6, 4);
  }, [WOOD, [c, sh(c, -.25), sh(c, .2), '#c8c0a8', '#8a6440', '#4a6a7a']]);
}
function mkBarricade() {
  seed(17);
  return crisp(200, 100, g => {
    for (let i = 0; i < 6; i++) { const x = 6 + i * 32 + rnd(-3, 3), h = rnd(46, 66); g.fillStyle = i % 2 ? RUST[2] : RUST[3]; g.save(); g.translate(x, 96); g.rotate(rnd(-.12, .12)); g.fillRect(0, -h, 34, h); g.fillStyle = RUST[4]; g.fillRect(0, -h, 34, 4); g.fillStyle = RUST[1]; g.fillRect(28, -h, 6, h); for (let k = 0; k < 3; k++) { g.fillStyle = RUST[k % 2 ? 0 : 5]; g.fillRect(rnd(2, 26), -rnd(6, h - 6), rnd(3, 9), rnd(2, 8)); } g.restore(); }
    // estacas
    g.strokeStyle = WOOD[2]; g.lineWidth = 4; for (let x = 0; x < 200; x += 22) { g.beginPath(); g.moveTo(x, 98); g.lineTo(x + 14, 60); g.stroke(); }
    // arame
    g.strokeStyle = METAL[3]; g.lineWidth = 1; for (const y of [40, 52]) { g.beginPath(); for (let x = 0; x <= 200; x += 6) g.lineTo(x, y + Math.sin(x * .7) * 2); g.stroke(); }
    // bandeira preta e vermelha
    g.fillStyle = WOOD[1]; g.fillRect(150, 0, 3, 60); g.fillStyle = '#1a1214'; g.fillRect(153, 2, 34, 20); g.fillStyle = '#8a2e22'; g.beginPath(); g.moveTo(153, 22); g.lineTo(187, 2); g.lineTo(187, 10); g.lineTo(161, 22); g.fill();
    // caveira na estaca
    g.fillStyle = WOOD[1]; g.fillRect(40, 10, 3, 50); g.fillStyle = BONE[3]; g.beginPath(); g.ellipse(41, 10, 7, 7, 0, 0, 6.283); g.fill(); g.fillStyle = '#1a1214'; g.fillRect(37, 8, 3, 3); g.fillRect(42, 8, 3, 3);
  }, [RUST, WOOD, METAL, BONE, ['#1a1214', '#8a2e22']]);
}
function mkWell() {
  return crisp(80, 84, g => {
    g.fillStyle = WOOD[2]; g.fillRect(10, 6, 5, 60); g.fillRect(64, 6, 5, 60); g.fillRect(8, 6, 64, 5); g.fillStyle = WOOD[3]; g.fillRect(8, 6, 64, 2);
    g.fillStyle = METAL[2]; g.beginPath(); g.ellipse(40, 14, 6, 6, 0, 0, 6.283); g.fill(); g.strokeStyle = '#8a7c64'; g.lineWidth = 1; g.beginPath(); g.moveTo(40, 18); g.lineTo(40, 40); g.stroke();
    g.fillStyle = WOOD[1]; g.fillRect(35, 38, 10, 9);
    g.fillStyle = CONC[1]; g.beginPath(); g.ellipse(40, 64, 36, 18, 0, 0, 6.283); g.fill(); g.fillStyle = CONC[3]; g.beginPath(); g.ellipse(40, 58, 36, 16, 0, 0, 6.283); g.fill();
    g.fillStyle = '#1c2a30'; g.beginPath(); g.ellipse(40, 58, 26, 10, 0, 0, 6.283); g.fill(); g.fillStyle = '#3a5a66'; g.beginPath(); g.ellipse(36, 58, 14, 4, 0, 0, 6.283); g.fill();
    g.strokeStyle = CONC[0]; for (let a = 0; a < 6.28; a += .5) { g.beginPath(); g.moveTo(40 + Math.cos(a) * 30, 62 + Math.sin(a) * 14); g.lineTo(40 + Math.cos(a) * 36, 64 + Math.sin(a) * 18); g.stroke(); }
  }, [WOOD, CONC, METAL, ['#1c2a30', '#3a5a66', '#8a7c64']]);
}
function mkStall(v) {
  const c1 = CLOTH[v % CLOTH.length], c2 = CLOTH[(v + 2) % CLOTH.length];
  return crisp(76, 66, g => {
    g.fillStyle = WOOD[2]; g.fillRect(6, 16, 3, 50); g.fillRect(66, 16, 3, 50);
    g.fillStyle = c1; g.fillRect(0, 8, 76, 18); for (let x = 0; x < 76; x += 12) { g.fillStyle = c2; g.fillRect(x, 8, 6, 18); }
    g.fillStyle = sh(c1, -.3); g.beginPath(); for (let x = 0; x < 76; x += 8) { g.moveTo(x, 26); g.lineTo(x + 4, 31); g.lineTo(x + 8, 26); } g.fill();
    g.fillStyle = WOOD[2]; g.fillRect(4, 42, 68, 8); g.fillStyle = WOOD[3]; g.fillRect(4, 42, 68, 2); g.fillStyle = WOOD[1]; g.fillRect(8, 50, 4, 14); g.fillRect(64, 50, 4, 14);
    const goods = [['#d8a040', '#b07a20'], ['#8a2e22', '#c8553d'], ['#e0d0b0', '#a89878'], ['#5a7a3a', '#7a9a4a']][v % 4];
    for (let x = 10; x < 66; x += 9) { g.fillStyle = goods[(x / 9 | 0) % 2]; g.beginPath(); g.ellipse(x + 3, 40, 4, 3, 0, 0, 6.283); g.fill(); }
  }, [WOOD, [c1, c2, sh(c1, -.3), '#d8a040', '#b07a20', '#8a2e22', '#c8553d', '#e0d0b0', '#a89878', '#5a7a3a', '#7a9a4a']]);
}
function mkLamp() {
  return crisp(22, 74, g => {
    g.fillStyle = WOOD[1]; g.fillRect(9, 10, 4, 64); g.fillStyle = WOOD[3]; g.fillRect(9, 10, 1, 64); g.fillRect(9, 10, 12, 3);
    g.fillStyle = METAL[1]; g.fillRect(14, 13, 7, 3); g.fillStyle = METAL[2]; g.fillRect(13, 16, 9, 12); g.fillStyle = '#f2c870'; g.fillRect(15, 18, 5, 8); g.fillStyle = METAL[3]; g.fillRect(13, 16, 9, 2);
  }, [WOOD, METAL, ['#f2c870']]);
}
function mkPots() {
  return crisp(34, 26, g => {
    for (const [x, y, r] of [[8, 18, 7], [20, 20, 8], [28, 16, 5]]) { g.fillStyle = MUD[2]; g.beginPath(); g.ellipse(x, y, r, r, 0, 0, 6.283); g.fill(); g.fillStyle = MUD[4]; g.beginPath(); g.ellipse(x - r * .3, y - r * .3, r * .4, r * .3, 0, 0, 6.283); g.fill(); g.fillStyle = MUD[0]; g.fillRect(x - 2, y - r - 1, 4, 3); }
  }, [MUD]);
}
function mkDeadTree() {
  seed(21);
  return crisp(70, 96, g => {
    const br = (x, y, a, l, w) => { if (l < 6 || w < 1) return; const ex = x + Math.cos(a) * l, ey = y + Math.sin(a) * l; g.strokeStyle = w > 3 ? WOOD[2] : WOOD[3]; g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); g.moveTo(x, y); g.lineTo(ex, ey); g.stroke(); br(ex, ey, a - rnd(.3, .6), l * .7, w * .65); if (rnd(0, 1) < .8) br(ex, ey, a + rnd(.3, .6), l * .66, w * .6); };
    br(35, 94, -1.57, 34, 7);
  }, [WOOD]);
}
function mkFirepit() {
  return crisp(30, 18, g => {
    g.fillStyle = ROCK[2]; for (let a = 0; a < 6.28; a += .8) { g.beginPath(); g.ellipse(15 + Math.cos(a) * 11, 11 + Math.sin(a) * 5, 3.5, 2.5, 0, 0, 6.283); g.fill(); }
    g.fillStyle = '#2a1e14'; g.beginPath(); g.ellipse(15, 11, 8, 3.5, 0, 0, 6.283); g.fill(); g.fillStyle = WOOD[1]; g.fillRect(9, 9, 12, 2); g.fillRect(12, 7, 2, 6);
  }, [ROCK, WOOD, ['#2a1e14']]);
}
function mkTable() { return crisp(40, 26, g => { g.fillStyle = WOOD[2]; g.fillRect(0, 4, 40, 12); g.fillStyle = WOOD[3]; g.fillRect(0, 4, 40, 3); g.fillStyle = WOOD[1]; g.fillRect(3, 16, 4, 10); g.fillRect(33, 16, 4, 10); g.fillStyle = MUD[2]; g.beginPath(); g.ellipse(12, 4, 4, 3, 0, 0, 6.283); g.fill(); g.fillStyle = '#c8c0a8'; g.fillRect(24, 2, 8, 3); }, [WOOD, MUD, ['#c8c0a8']]); }
function mkRug(c) { return crisp(48, 30, g => { g.fillStyle = c; g.fillRect(0, 0, 48, 30); g.fillStyle = sh(c, -.3); g.fillRect(3, 3, 42, 24); g.fillStyle = sh(c, .25); g.fillRect(6, 6, 36, 18); g.fillStyle = c; for (let x = 10; x < 40; x += 8) g.fillRect(x, 12, 4, 6); }, [[c, sh(c, -.3), sh(c, .25)]], false); }
function mkTumble() { seed(61); return crisp(20, 20, g => { g.lineWidth = 1; for (let i = 0; i < 16; i++) { const a = i * .9, b = a + 2.2, r1 = 8 * (.4 + (i % 3) * .25); g.strokeStyle = i % 2 ? '#8a7838' : '#a8944a'; g.beginPath(); g.moveTo(10 + Math.cos(a) * r1, 10 + Math.sin(a) * r1); g.lineTo(10 + Math.cos(b) * 8.5, 10 + Math.sin(b) * 8.5); g.stroke(); } }, [['#6a5a30', '#8a7838', '#a8944a']], false); }
// porrete cravejado caído no chão
function mkClubItem() {
  return crisp(26, 10, g => {
    g.fillStyle = WOOD[1]; g.fillRect(1, 5, 14, 3); g.fillStyle = WOOD[3]; g.fillRect(1, 5, 14, 1);
    g.fillStyle = WOOD[1]; g.fillRect(13, 2, 12, 7); g.fillStyle = WOOD[2]; g.fillRect(13, 3, 12, 4); g.fillStyle = WOOD[3]; g.fillRect(14, 3, 10, 1);
    g.fillStyle = METAL[4]; for (const [x, y] of [[15, 1], [19, 1], [23, 1], [17, 8], [21, 8]]) g.fillRect(x, y, 1, 1);
  }, [WOOD, METAL]);
}
function mkBones() { return crisp(30, 14, g => { g.strokeStyle = BONE[3]; g.lineWidth = 3; g.lineCap = 'round'; g.beginPath(); g.moveTo(2, 10); g.lineTo(18, 6); g.stroke(); g.beginPath(); g.moveTo(12, 12); g.lineTo(27, 10); g.stroke(); g.fillStyle = BONE[4]; g.beginPath(); g.ellipse(24, 5, 5, 4, 0, 0, 6.283); g.fill(); g.fillStyle = BONE[0]; g.fillRect(22, 4, 2, 2); }, [BONE]); }

// ---------- a mina por dentro (Etapa 3) ----------
// a montanha vista de cima: cobre os túneis quando você está do lado de fora
export function mkMountain() {
  const W = (MINE.x1 - MINE.x0 + 1) * TS, H = (MINE.y1 - MINE.y0 + 1) * TS, FACE = 40;
  const c = canvas(W, H), g = c.getContext('2d'), id = g.createImageData(W, H), d = id.data;
  const RK = ROCK.map(hex), SALT = hex('#e2dccb'), DARK = hex('#140e0a'), SL = hex('#2a1e16');
  const ox = MINE.x0 * TS, oy = MINE.y0 * TS;
  // meio da fresta de saída (os tiles baixos na última fileira do bloco)
  let cx0 = 1e9, cx1 = -1e9; for (let tx = MINE.x0; tx <= MINE.x1; tx++) if (mineTile(tx, MINE.y1) === 2) { cx0 = Math.min(cx0, tx); cx1 = Math.max(cx1, tx); }
  const crackX = (cx0 + cx1 + 1) / 2 * TS;
  const alt = (x, y) => fb(x * .006, y * .006) * .75 + fb(x * .025 + 9, y * .025) * .25;
  const mask = new Uint8Array(W * H);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    // bordas irregulares no norte, oeste e leste
    const wx = ox + x, wy = oy + y, nE = fb(wx * .03, wy * .03) * 14;
    if (y < 4 + nE || x < 4 + fb(wx * .03 + 5, wy * .03) * 14 || x > W - 5 - fb(wx * .03 + 11, wy * .03) * 14) continue;
    mask[y * W + x] = 1;
  }
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const o = (y * W + x) * 4; if (!mask[y * W + x]) continue;
    const wx = ox + x, wy = oy + y, fy = y - (H - FACE);
    let col;
    if (fy >= 0) {
      // paredão do sul: camadas de rocha e sal, mais escuro embaixo
      const st = Math.floor((fy + fb(wx * .05, wy * .01) * 9) / 6);
      col = RK[[3, 2, 4, 2, 1][st % 5]];
      if (fb(wx * .04 + 7, fy * .25) > .7) col = SALT;
      if (fy > FACE - 8) col = RK[fy > FACE - 3 ? 0 : 1];
      // fresta na encosta (a saída do túnel velho) e a passagem da boca
      const crack = Math.abs(wx - crackX) < 13 + fb(wy * .12, 2) * 9;
      if (crack && fy > 4 + fb(wx * .2, 3) * 8) col = fy > FACE - 10 ? SL : DARK;
    } else {
      // topo da montanha: relevo com luz vindo do alto à esquerda
      const a = alt(wx, wy), sl = alt(wx - 3, wy - 3) - a;
      let k = 2 + Math.round(sl * 60 + (a - .5) * 3);
      k = Math.max(0, Math.min(5, k));
      col = RK[k];
      const e = cell(wx, wy, 34, 41); if (e < 1.3) col = RK[Math.max(0, k - 2)];
      if (Math.abs(fb(wx * .004 + 2, wy * .004) - .5) < .0035) col = RK[Math.min(5, k + 2)];  // veios finos, sem parecer trilha
      if (hash(wx >> 1, wy >> 1) > .995) col = SALT;
      // sombra que o paredão joga logo atrás da beira
      if (fy > -6) col = RK[1];
    }
    d[o] = col[0]; d[o + 1] = col[1]; d[o + 2] = col[2]; d[o + 3] = 255;
  }
  // contorno escuro onde a montanha termina
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    if (!mask[y * W + x]) continue;
    const edge = x === 0 || y === 0 || x === W - 1 || !mask[y * W + x - 1] || !mask[y * W + x + 1] || !mask[(y - 1) * W + x];
    if (edge) { const o = (y * W + x) * 4; d[o] = 34; d[o + 1] = 24; d[o + 2] = 16; }
  }
  g.putImageData(id, 0, 0);
  // pedregulhos no alto
  seed(77);
  for (let i = 0; i < 26; i++) {
    const x = rnd(40, W - 40), y = rnd(40, H - FACE - 30), r = rnd(6, 16);
    if (!mask[Math.floor(y) * W + Math.floor(x)]) continue;
    g.fillStyle = ROCK[0]; g.beginPath(); g.ellipse(x + 3, y + 3, r, r * .7, 0, 0, 6.283); g.fill();
    g.fillStyle = ROCK[2]; g.beginPath(); g.ellipse(x, y, r, r * .7, 0, 0, 6.283); g.fill();
    g.fillStyle = ROCK[4]; g.beginPath(); g.ellipse(x - r * .3, y - r * .3, r * .4, r * .25, 0, 0, 6.283); g.fill();
  }
  return c;
}
// lampião pendurado num poste de escora
function mkMineLamp() {
  return crisp(24, 52, g => {
    g.fillStyle = WOOD[1]; g.fillRect(4, 2, 5, 50); g.fillStyle = WOOD[3]; g.fillRect(4, 2, 1, 50); g.fillRect(2, 2, 20, 3);
    g.fillStyle = METAL[1]; g.fillRect(16, 5, 1, 6); g.fillStyle = METAL[2]; g.fillRect(13, 11, 8, 11); g.fillStyle = '#f2c870'; g.fillRect(15, 13, 4, 7); g.fillStyle = '#fff0b0'; g.fillRect(16, 14, 2, 3); g.fillStyle = METAL[3]; g.fillRect(13, 11, 8, 2);
  }, [WOOD, METAL, ['#f2c870', '#fff0b0']]);
}
// entulho do desabamento
function mkRubble(v) {
  seed(140 + v);
  const W = v ? 70 : 44, H = v ? 34 : 24;
  return crisp(W, H, g => {
    for (let i = 0; i < (v ? 16 : 9); i++) {
      const x = rnd(6, W - 6), y = rnd(H * .45, H - 4), r = rnd(3, v ? 11 : 8);
      g.fillStyle = ROCK[1]; g.beginPath(); g.ellipse(x, y, r, r * .7, rnd(-.5, .5), 0, 6.283); g.fill();
      g.fillStyle = ROCK[3]; g.beginPath(); g.ellipse(x - r * .25, y - r * .25, r * .55, r * .35, 0, 0, 6.283); g.fill();
      if (i % 4 === 0) { g.fillStyle = '#e2dccb'; g.fillRect(x - 1, y - r * .5, 3, 2); }
    }
    g.fillStyle = WOOD[2]; g.save(); g.translate(W * .5, H * .55); g.rotate(v ? -.35 : .5); g.fillRect(-W * .3, -2, W * .6, 4); g.fillStyle = WOOD[3]; g.fillRect(-W * .3, -2, W * .6, 1); g.restore();
  }, [ROCK, WOOD, ['#e2dccb']]);
}
// escora de madeira na face da pedra
function mkBeam() {
  return crisp(40, 46, g => {
    g.fillStyle = WOOD[1]; g.fillRect(3, 4, 6, 42); g.fillRect(31, 4, 6, 42); g.fillRect(0, 0, 40, 7);
    g.fillStyle = WOOD[3]; g.fillRect(3, 4, 2, 42); g.fillRect(31, 4, 2, 42); g.fillRect(0, 0, 40, 2);
    g.fillStyle = WOOD[0]; g.fillRect(0, 6, 40, 1); g.fillStyle = METAL[2]; g.fillRect(5, 3, 2, 2); g.fillRect(33, 3, 2, 2);
  }, [WOOD, METAL]);
}
// carrinho de sal no trilho
function mkCart() {
  return crisp(40, 30, g => {
    g.fillStyle = RUST[1]; g.fillRect(2, 8, 36, 16); g.fillStyle = RUST[3]; g.fillRect(2, 8, 36, 3); g.fillStyle = RUST[2]; g.fillRect(4, 13, 32, 2);
    g.fillStyle = '#efe9da'; g.beginPath(); g.ellipse(20, 8, 16, 6, 0, 0, 6.283); g.fill(); g.fillStyle = '#cfc5ae'; g.fillRect(10, 8, 22, 2);
    g.fillStyle = METAL[0]; for (const x of [9, 31]) { g.beginPath(); g.ellipse(x, 25, 4, 4, 0, 0, 6.283); g.fill(); }
  }, [RUST, METAL, ['#efe9da', '#cfc5ae']]);
}
// picareta caída no chão
function mkPickItem() {
  return crisp(30, 16, g => {
    g.fillStyle = WOOD[1]; g.fillRect(2, 8, 22, 3); g.fillStyle = WOOD[3]; g.fillRect(2, 8, 22, 1);
    g.fillStyle = METAL[1]; g.beginPath(); g.moveTo(22, 1); g.quadraticCurveTo(26, 8, 22, 15); g.lineTo(25, 15); g.quadraticCurveTo(29, 8, 25, 1); g.fill();
    g.fillStyle = METAL[4]; g.fillRect(24, 3, 1, 9);
  }, [WOOD, METAL]);
}
// duas picaretas largadas no chão (enfeite)
function mkPicks() {
  return crisp(34, 20, g => {
    for (const [x, y, a] of [[8, 12, -.3], [14, 16, .25]]) {
      g.save(); g.translate(x, y); g.rotate(a);
      g.fillStyle = WOOD[1]; g.fillRect(0, -1, 20, 3); g.fillStyle = WOOD[3]; g.fillRect(0, -1, 20, 1);
      g.fillStyle = METAL[1]; g.beginPath(); g.moveTo(18, -7); g.quadraticCurveTo(22, 0, 18, 7); g.lineTo(21, 7); g.quadraticCurveTo(25, 0, 21, -7); g.fill();
      g.restore();
    }
  }, [WOOD, METAL]);
}
// sino da troca de turno
function mkBell() {
  return crisp(26, 58, g => {
    g.fillStyle = WOOD[1]; g.fillRect(4, 6, 4, 52); g.fillRect(4, 6, 20, 4); g.fillStyle = WOOD[3]; g.fillRect(4, 6, 1, 52);
    g.fillStyle = RUST[3]; g.beginPath(); g.moveTo(14, 11); g.lineTo(22, 11); g.lineTo(24, 22); g.lineTo(12, 22); g.fill(); g.fillStyle = RUST[5]; g.fillRect(15, 12, 2, 9); g.fillStyle = METAL[0]; g.fillRect(17, 22, 2, 3);
  }, [WOOD, RUST, METAL]);
}

// ---------- gera tudo ----------
export function buildSprites() {
  SPR.ant = mkAntenna(); SPR.tower = mkTower(); SPR.truck = mkTruck(false); SPR.truck2 = mkTruck(true); SPR.ribs = mkRibs();
  SPR.slab0 = mkSlab(0); SPR.slab1 = mkSlab(1); SPR.drumB = mkDrum('#4a6a7a'); SPR.drumR = mkDrum('#8a3a26'); SPR.drumY = mkDrum('#a8883a');
  SPR.tires = mkTires(); SPR.sign = mkSign('POSTO 7'); SPR.signC = mkSign('CISTERNA', 56);
  SPR.cot = mkCot(); SPR.crate = mkCrate(); SPR.shelf = mkShelf();
  for (let v = 0; v < 4; v++) { SPR['zw' + v] = mkZincWall(false, v); SPR['zws' + v] = mkZincWall(true, v); SPR['mw' + v] = mkMudWall(false, v); SPR['mws' + v] = mkMudWall(true, v); }
  for (let v = 0; v < 3; v++) SPR['sc' + v] = mkScrub(v);
  for (let v = 0; v < 3; v++) { SPR['rockS' + v] = mkRock(0, v); SPR['rockM' + v] = mkRock(1, v); }
  SPR.rockL0 = mkRock(2, 0); SPR.rockL1 = mkRock(2, 1);
  SPR.mine = mkMine(); SPR.wtower = mkWaterTower(); SPR.canopy = mkCanopyRoof(); SPR.pillar = mkPillar(); SPR.pump = mkPump(); SPR.bus = mkBus();
  SPR.tarpG = mkTarp('#6a6a4e'); SPR.tarpB = mkTarp('#3e6a6e'); SPR.barricade = mkBarricade(); SPR.well = mkWell();
  for (let v = 0; v < 4; v++) SPR['stall' + v] = mkStall(v);
  SPR.lamp = mkLamp(); SPR.pots = mkPots(); SPR.deadtree = mkDeadTree(); SPR.firepit = mkFirepit(); SPR.table = mkTable();
  SPR.porrete = mkClubItem();
  SPR.monte = mkMountain(); SPR.mlamp = mkMineLamp(); SPR.entulho0 = mkRubble(0); SPR.entulho1 = mkRubble(1); SPR.escora = mkBeam();
  SPR.carrinho = mkCart(); SPR.picareta = mkPickItem(); SPR.sino = mkBell(); SPR.picks = mkPicks();
  SPR.rugR = mkRug('#8a2e22'); SPR.rugB = mkRug('#3e6a6e'); SPR.bones = mkBones(); SPR.tumble = mkTumble();
  return SPR;
}
export { canvas };
