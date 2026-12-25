async () => {
const m = window.m = __mvp, I = await import('./itens.js?v=70'), dorme = t => new Promise(r => setTimeout(r, t));
const veste = (c, o) => { for (const k in o) c.eq[k] = o[k] ? m.novoItem(o[k]) : null; };
veste(m.eu.corpo, { cabeca: null, tronco: 'jaqueta', pernas: 'calca', pes: 'botas', mochila: null });
const J = m.NOSSOS[0]; Object.assign(J, { preso: false, oculto: false, x: m.eu.x + 60, y: m.eu.y }); 
const pres = { hero: m.eu, sarko: J }; const band = m.bandidos.slice(0, 3);
for (let i = 0; i < 60; i++) { let ok = m.desenhoDe(m.eu, 'parado', 0) && m.desenhoDe(J, 'parado', 0); band.forEach(b => { m.ARTE.pede(b.arte, performance.now() / 1000); for (const g of ['corre', 'golpe']) m.ARTE.parte(b.arte, g, performance.now() / 1000); }); if (ok && i > 25) break; await dorme(100); }
window.requestAnimationFrame = () => 0; await dorme(200);
const VW = 960, VH = 540, HM = 330;   // HM: folga para o que é alto e vem de baixo da tela
const saida = window.saida = document.createElement('canvas'); saida.width = VW * 2; saida.height = VH * 2; const g = saida.getContext('2d', { alpha: false }); 
const chao = document.createElement('canvas'); chao.width = VW; chao.height = VH; const cg = chao.getContext('2d'), CI = cg.createImageData(VW, VH), C32 = new Uint32Array(CI.data.buffer), DEP = new Float32Array(VW * VH);
const tmp = document.createElement('canvas'), tg = tmp.getContext('2d');
const hash = (x, y) => { let h = (x * 374761393 + y * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
const sm = t => t * t * (3 - 2 * t), cl = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, ss = (a, b, v) => sm(cl((v - a) / (b - a)));
const ru = (x, y, e, s = 0) => { x = x / e + s * 17.3; y = y / e + s * 9.1; const i = Math.floor(x), j = Math.floor(y), u = sm(x - i), v = sm(y - j); return (hash(i, j) * (1 - u) + hash(i + 1, j) * u) * (1 - v) + (hash(i, j + 1) * (1 - u) + hash(i + 1, j + 1) * u) * v; };
let pecas = {}; const pecasDe = (X, Y) => { const d = {}; pecas = {}; for (const c of m.M.coisas) if (c.nome && c.img) { const k = Math.hypot(c.x - X, c.y - Y); if (!(d[c.nome] < k)) { d[c.nome] = k; pecas[c.nome] = c; } } }; pecasDe(m.eu.x, m.eu.y);
window.nomes = Object.keys(pecas);
const Pin = (await import('./chao.js?v=70')).criaPintor(DADOS), fase = (x, y) => y * .0042 + Pin.ruido(DADOS.g1, x, y, 520) * 2.2 + x * .0006, fr = v => v - Math.floor(v);   // a mesma conta das cristas pintadas
const crista = o => o < .26 ? 1 - ss(0, .26, o) : Math.pow((o - .26) / .74, 1.45);
// ---- mundo de cada cena: textura do chão do jogo, altura, e a luz ----
function mundo(X0, Y0, W, D, alt) {
  pecasDe(X0 + W / 2, Y0 + D / 2);
  const c = document.createElement('canvas'); c.width = W; c.height = D; const k = c.getContext('2d', { willReadFrequently: true }); m.M.chao.desenha(k, X0, Y0, W, D, 0, 0);
  const T = new Uint32Array(k.getImageData(0, 0, W, D).data.buffer), H = new Float32Array(W * D);
  for (let y = 0; y < D; y++) for (let x = 0; x < W; x++) H[y * W + x] = alt(x, y);
  return { W, D, T, H, L: new Float32Array(W * D).fill(1), at: (x, y) => { x = cl(x, 0, W - 2); y = cl(y, 0, D - 2); const i = x | 0, j = y | 0, u = x - i, v = y - j, n = j * W + i; return (H[n] * (1 - u) + H[n + 1] * u) * (1 - v) + (H[n + W] * (1 - u) + H[n + W + 1] * u) * v; } };
}
// luz: lado que olha para o sol claro, lado de trás escuro, sombra jogada no chão. lx>0: sol à esquerda
function luz(R, sol, forca, x0 = 0, x1 = R.W, y0 = 0, y1 = R.D) {
  const { W, D, H, L } = R, dir = sol.x > 0 ? -1 : 1, tan = sol.tan, sk = 0.35; x0 = Math.max(1, x0); x1 = Math.min(W - 2, x1); y0 = Math.max(1, y0); y1 = Math.min(D - 2, y1);
  if (!R.S) R.S = new Float32Array(W * D); const Sb = R.S, xi = dir > 0 ? x1 : x0, xf = dir > 0 ? x0 : x1;
  for (let x = xi; dir > 0 ? x >= xf : x <= xf; x -= dir) for (let y = y0; y <= y1; y++) {
    const n = y * W + x, h = H[n], yp = y - ((x & 1) && hash(x, 7) < sk * 2 ? 1 : 0), p = x === xi ? h : Sb[Math.max(y0, yp) * W + x + dir] - tan, s = p > h ? p : h; Sb[n] = s;
    const dx = (H[n + 2 > W * D ? n : n + 1] - H[n - 1]) * 0.5, dy = (H[n + W] - H[n - W]) * 0.5;
    let l = 1 + cl((dx * dir * -1 * sol.f - dy * (sol.ky || 0.35)) * forca * -1, -0.5, 0.3); 
    { const e = cl((s - h - 1) / (sol.macio || 16)); if (e > 0) l += (Math.min(l, .6) - l) * e; }
    L[n] = l;
  }
}
const quant = (l, x, y) => Math.round(l * 14 + (hash(x, y) - 0.5) * 0.7) / 14;
const LUT = new Map(); const pinta = (c, l) => { const q = Math.round(l * 28), k = c * 64 + q; let v = LUT.get(k); if (v !== undefined) return v; const r = c & 255, gg = c >> 8 & 255, b = c >> 16 & 255; l = q / 28; let a; if (l <= 1) { const t = 1 - l; a = [r * (1 - t) + 62 * t * .7, gg * (1 - t) + 34 * t * .7, b * (1 - t) + 38 * t * .7]; } else { const t = (l - 1) * 1.5; a = [r + (255 - r) * t, gg + (232 - gg) * t, b + (176 - b) * t]; } v = (255 << 24 | a[2] << 16 | a[1] << 8 | a[0]) >>> 0; if (LUT.size > 400000) LUT.clear(); LUT.set(k, v); return v; };
const rgb = a => (255 << 24 | a[2] << 16 | a[1] << 8 | a[0]) >>> 0;
const ROCHA = [[110, 46, 28], [138, 62, 38], [156, 76, 46], [172, 88, 54], [190, 106, 66]].map(rgb);
function face(R, x, y, h) {   // a parede do barranco: camadas deitadas e rachaduras em pé
  const w = ru(x, y, 70, 3) * 26, c = (h + w) % 34, r = hash(x, h | 0), f = ru(x, 0, 13, 5), l = 1 - 0.0; let n = c < 2.5 ? 0 : c < 6 ? 4 : c < 20 ? 3 : 2; if (f > 0.77) n = Math.max(0, n - 1); if (f > 0.86 || r < 0.03) n = 1; return ROCHA[n];
}
function terreno(R, cx, cy, plano) {
  const { W, D, T, H, L } = R; cx |= 0; cy |= 0;
  for (let sx = 0; sx < VW; sx++) {
    const x = cx + sx; let min = VH; if (x < 0 || x >= W) continue;
    for (let y = Math.min(D - 1, cy + VH + HM); y >= Math.max(0, cy - 4) && min > 0; y--) {
      const n = y * W + x, h = plano ? 0 : H[n], sy = Math.max(0, Math.round(y - h - cy)); if (sy >= min) continue;
      const q = quant(L[n], x, y), alto = min - sy, topo = pinta(T[n], q), pe = y + 1 < D ? H[n + W] : 0, par = !plano && !R.suave && h - pe > 9;
      for (let k = 0; k < alto; k++) { const i = (sy + k) * VW + sx; if (par && k > 1) { const hh = h - k; C32[i] = pinta(face(R, x, y, hh), quant((L[n] < .75 ? .72 : .95) * (hh - pe < 7 ? .7 : 1), x, hh | 0)); } else C32[i] = par ? pinta(T[n], 1.22) : topo; DEP[i] = y; }
      min = sy;
    }
    for (let sy = 0; sy < min; sy++) { C32[sy * VW + sx] = 0xff000000; DEP[sy * VW + sx] = -1; }
  }
  cg.putImageData(CI, 0, 0); g.setTransform(1, 0, 0, 1, 0, 0); g.imageSmoothingEnabled = false; g.drawImage(chao, 0, 0, VW * 2, VH * 2); g.setTransform(2, 0, 0, 2, 0, 0);
}
function cobre(x0, y0, w, h, y, fo = 14) {   // o que está na frente tapa: repinta o chão que fica mais perto da câmera do que o pé
  x0 = Math.max(0, x0 | 0); y0 = Math.max(0, y0 | 0); const x1 = Math.min(VW, x0 + w), y1 = Math.min(VH, y0 + h); if (x1 <= x0 || y1 <= y0) return; let ha = false;
  const im = tg.createImageData(x1 - x0, y1 - y0), d = new Uint32Array(im.data.buffer);
  for (let yy = y0; yy < y1; yy++) for (let xx = x0; xx < x1; xx++) if (DEP[yy * VW + xx] > y + fo) { d[(yy - y0) * (x1 - x0) + xx - x0] = C32[yy * VW + xx]; ha = true; }
  if (!ha) return; tmp.width = x1 - x0; tmp.height = y1 - y0; tg.putImageData(im, 0, 0); g.imageSmoothingEnabled = false; g.drawImage(tmp, x0, y0);
}
// ---- gente e peças. o: { q: quem, x, y, z (altura a mais), qd, dir } ----
const passo = (dir, d, pre) => { const P = m.PASSO_Q[dir][pre === 'corre' ? 'corre' : 'passo'], t = P.reduce((a, b) => a + b, 0); let r = d % t; for (let i = 0; i < 8; i++) { if (r < P[i]) return pre + (i + 1); r -= P[i]; } return pre + 1; };
function gente(R, cx, cy, l, plano, sol) {
  l.sort((a, b) => a.y - b.y);
  for (const o of l) { const h = plano ? 0 : R.at(o.x, o.y), X = Math.round(o.x - (cx | 0)), Y = Math.round(o.y - (o.piso ?? h) - (cy | 0));
    if (!o.peca && !o.semSombra) { g.fillStyle = 'rgba(70,34,20,.32)'; g.beginPath(); g.ellipse(X, Y - 1, o.qd === 'caido' ? 40 : 22, 7, 0, 0, 7); g.fill(); }
    if (o.peca) { const p = pecas[o.peca]; if (!p) continue; if (!o.semSombra) { g.fillStyle = 'rgba(70,34,20,.25)'; g.beginPath(); g.ellipse(X, Y, p.img.width * .28, p.img.width * .07, 0, 0, 7); g.fill(); } const N = m.NIT.da && m.NIT.da(p.img); g.drawImage(p.img, X - p.ox, Y - p.oy); cobre(X - p.ox, Y - p.oy, p.img.width, p.img.height, o.y, p.img.height - p.oy + 26); continue; }
    const yy = Y - (o.z || 0); let A, k, D = null;
    if (o.quem.arte) { A = m.ARTE.pede(o.quem.arte, performance.now() / 1000); k = A && m.ARTE.quadro(A, o.qd, o.qd === 'caido' ? 0 : o.dir); } else { D = m.desenhoDe(o.quem, o.qd, o.qd === 'caido' ? 0 : o.dir); if (D) { A = D.A; k = D.k; } }
    if (!k) { window.FALTA = (window.FALTA || 0) + 1; continue; }
    m.ARTE.desenha(g, A, k, X, yy); cobre(X - 90, yy - 170, 180, 215, o.y); }
}
const DIR = (dx, dy) => ((Math.round(Math.atan2(dx, dy * 1.4) / (Math.PI / 4)) % 8) + 8) % 8;
// caminho com distância: anda por pontos [x, y, velocidade] e devolve onde está no tempo t
function caminho(pts, vel = 120, pre = 'passo') { let t = 0, d = 0; const S = []; for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], L = Math.hypot(b[0] - a[0], b[1] - a[1]), v = b[2] || vel, dt = b[3] || L / v; S.push({ a, b, t0: t, t1: t + dt, d0: d, L, dir: L < 1 ? null : DIR(b[0] - a[0], b[1] - a[1]) }); t += dt; d += L; }
  return Object.assign(tt => { if (tt < 0) tt = 0; let ult = 0; for (const s of S) { if (s.dir !== null) ult = s.dir; if (tt < s.t1) { if (s.dir === null) return { x: s.a[0], y: s.a[1], dir: ult, qd: 'parado' }; const k = (tt - s.t0) / (s.t1 - s.t0); return { x: s.a[0] + (s.b[0] - s.a[0]) * k, y: s.a[1] + (s.b[1] - s.a[1]) * k, dir: s.dir, qd: passo(s.dir, s.d0 + s.L * k, pre) }; } } const u = S[S.length - 1]; return { x: u.b[0], y: u.b[1], dir: ult, qd: 'parado' }; }, { dur: t }); }
const segue = (c, a, dt, k = 3) => { const f = 1 - Math.exp(-k * dt); c.x += (a.x - VW / 2 - c.x) * f; c.y += (a.y - VH / 2 - 40 - c.y) * f; };
const limita = (c, R) => { c.x = cl(c.x, 2, R.W - VW - 2); };
function letreiro(tit, sub, a) { if (a <= 0) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; g.font = '700 44px Cinzel'; const w1 = g.measureText(tit).width; g.font = '500 30px "Alegreya Sans"'; const w = Math.max(w1, g.measureText(sub).width) + 72; g.fillStyle = 'rgba(38,24,17,.9)'; g.fillRect(48, 908, w, 124); g.strokeStyle = '#a4763a'; g.lineWidth = 3; g.strokeRect(54, 914, w - 12, 112); g.fillStyle = '#f0d59a'; g.font = '700 44px Cinzel'; g.fillText(tit, 82, 966); g.fillStyle = '#f3e7cf'; g.font = '500 30px "Alegreya Sans"'; g.fillText(sub, 82, 1010); g.restore(); }
const poeira = []; const solta = (x, y, n) => { for (let i = 0; i < n; i++) poeira.push({ x, y, z: 2, vx: (hash(i, 3) - .5) * 160, vy: (hash(i, 5) - .5) * 60, vz: 30 + hash(i, 9) * 60, t: 0, s: 3 + hash(i, 8) * 6 }); };
function pos(R, cx, cy, dt) { for (const p of poeira) { p.t += dt; p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt; p.vx *= .95; p.vz *= .94; const a = 1 - p.t / .9; if (a <= 0) continue; g.fillStyle = `rgba(226,170,120,${a * .7})`; const s = p.s * (1 + p.t); g.fillRect(Math.round(p.x - cx - s / 2), Math.round(p.y - R.at(p.x, p.y) - p.z - cy - s / 2), Math.round(s), Math.round(s)); } }
window.CENAS = {
  um() {   // dunas pintadas: a luz muda, o chão continua plano
    const X0 = 76000, Y0 = 58000, f = (x, y) => crista(fr(fase(x + X0, y + Y0))) * (34 + 44 * ru(x, y, 330, 4)) + ru(x, y, 260, 2) * 34;
    const R = mundo(76000, 58000, 2300, 1300, f), h = caminho([[620, 640], [1050, 560], [1430, 700], [1880, 640]], 118), s = caminho([[540, 610], [970, 530], [1350, 670], [1800, 610]], 118), cam = { x: 620 - VW / 2, y: 640 - VH / 2 - 40 };
    return { dur: 12, quadro(t, dt) { const a = h(t); segue(cam, a, dt); limita(cam, R); const cx = cam.x | 0, cy = cam.y | 0, abre = ss(2.8, 4.4, t);
      const hs = 8 + 8.5 * ss(4, 11.4, t), ph = Math.PI * (hs - 6) / 12, sol = { x: Math.cos(ph), tan: Math.max(.16, 1.25 * Math.sin(ph) / Math.max(.18, Math.abs(Math.cos(ph)))), f: Math.sign(Math.cos(ph)) * (0.55 + .45 * Math.abs(Math.cos(ph))) }; sol.x = -sol.x || .01;
      if (!R.liso) R.liso = new Float32Array(R.L.length).fill(1);
      luz(R, { x: -sol.x, tan: sol.tan, f: Math.abs(sol.f), ky: .5 }, 1.25 - .55 * Math.sin(ph), cx - 160, cx + VW + 160, cy - 10, cy + VH + 10);
      const L = R.L; if (abre < 1) { const lim = cx + VW * abre; for (let y = Math.max(0, cy - 2); y < Math.min(R.D, cy + VH + 4); y++) for (let x = Math.max(0, lim | 0); x < Math.min(R.W, cx + VW + 2); x++) L[y * R.W + x] = 1; }
      terreno(R, cx, cy, true); gente(R, cx, cy, [{ quem: m.eu, ...a }, { quem: J, ...s(t) }, { peca: 'arbusto', x: 720, y: 790 }, { peca: 'ossada', x: 1500, y: 520 }], true);
      if (abre > 0 && abre < 1) { g.fillStyle = '#fff3d0'; g.fillRect(VW * abre - 1, 0, 2, VH); }
      letreiro(t < 2.8 ? 'Como é hoje' : '1 · Relevo pintado', t < 2.8 ? 'O chão é liso, só com desenho.' : 'As dunas ganham volume e sombra do sol. O chão continua plano.', t < 2.8 ? cl(t * 5) * cl((2.8 - t) * 5) : cl((t - 3.1) * 3) * cl((11.8 - t) * 3)); } };
  },
  dois() {   // platô, rampa e beirada
    const W = 2500, D = 1600, topo = x => 640 + ru(x, 0, 190, 2) * 90 + ru(x, 0, 46, 6) * 22;   // a linha da beirada da frente
    const f = (x, y) => { const e = topo(x), e2 = 330 + ru(x, 5, 170, 8) * 80, lado = 560 + ru(0, y, 90, 3) * 60, dir = 2060 + ru(0, y, 90, 5) * 60; let h = y < e && x > lado && x < dir ? 128 : 0; if (y < e2 && x > lado + 210 && x < dir - 260) h = 236;
      const rx = 700, rw = 120; if (Math.abs(x - rx - ru(0, y, 60, 9) * 14) < rw / 2 && y >= 560 && y < 1000) h = Math.max(h > 0 && y > 690 ? 0 : h, 128 * Math.ceil(cl((1000 - y) / 350) * 10) / 10); if (Math.abs(x - rx - 7) < rw / 2 + 8 && y < 690 && y > 560) h = 128;
      const bx = (x - 330) / 130, by = (y - 1080) / 60; if (bx * bx + by * by + ru(x, y, 40, 7) * .3 < 1) h = 92; return h + (h ? 0 : ru(x, y, 200, 1) * 0); };
    const R = mundo(47000, 32300, W, D, f); luz(R, { x: -1, tan: .85, f: .5, macio: 3 }, .5);
    const B = band[0], V = band[1], yB = x => topo(x) - 24;
    const h = caminho([[200, 965], [330, 975, 150], [600, 1075, 150], [700, 1010, 140], [702, 640, 92], [860, 575, 140], [1290, 585, 145], [1395, 612, 90], [1395, 612, 1, 1.1]], 140), s = caminho([[130, 955], [330, 965, 150], [560, 1085, 150], [660, 1100, 140], [660, 1100, 1, 9]], 140);
    const tG = h.dur - 1.0, cam = { x: 2, y: 960 - VH / 2 - 40 }; let bateu = 0; const bx = 1462, by = 634, ch = 128;
    return { R, dur: h.dur + 4.4, quadro(t, dt) { const a = h(t), al = a.y - R.at(a.x, a.y); let q = a.qd, dir = a.dir;
      let piso; if (a.x < 760 && a.y < 1000 && a.y > 640) piso = 128 * cl((1000 - a.y) / 350); if (t > tG) { const k = t - tG; dir = 2; q = k < .28 ? 'golpe1' : k < .40 ? 'golpe2' : k < .55 ? 'golpe3' : k < .75 ? 'golpe4' : 'parado'; if (k > 1.6) dir = 1; }
      const alvo = { x: Math.max(cam.x0 || 380, a.x + (a.x > 900 ? 90 : 60)), y: al + (t > tG + .4 ? 105 : a.x > 1000 ? 90 : 20) }; alvo.x = Math.max(VW / 2 + 2, alvo.x); segue(cam, alvo, dt, 2.4); limita(cam, R); const cx = cam.x | 0, cy = cam.y | 0;
      // o vigia na beirada: leva o golpe e cai
      const k = t - tG - .34; let v = { quem: V, x: bx, y: by, dir: 1, qd: 'parado' };
      if (k > 0) { const q0 = 235; let z = 118 * k - 330 * k * k; const X = bx + 120 * Math.min(k, .95), beira = Math.min(1, k / .2), Y = by + (topo(bx) + 26 - by) * beira + 20 * Math.min(1, Math.max(0, k - .2)); const base = R.at(X, Y); let abs = ch + z; if (base > 100) abs = Math.max(abs, ch); if (abs <= base) { abs = base; if (!bateu) { bateu = 1; solta(X, Y + 4, 26); } } v = { quem: V, x: X, y: Y, z: abs - base, dir: 6, qd: bateu ? 'caido' : 'dano', semSombra: !bateu }; }
      terreno(R, cx, cy); gente(R, cx, cy, [{ quem: m.eu, ...a, qd: q, dir, piso }, { quem: J, ...s(t) }, v, { quem: B, x: 1650, y: 905, dir: bateu ? 5 : 1, qd: 'parado' }, { quem: band[2], x: 1770, y: 860, dir: bateu ? 6 : 7, qd: 'parado' }, { peca: 'fogueira', x: 1712, y: 930 }, { peca: 'tenda', x: 1860, y: 830 }, { peca: 'barril', x: 1560, y: 905 }], false); pos(R, cx, cy, dt);
      letreiro('2 · Relevo por andares', t < h.dur - 1.6 ? 'Rampas para subir, barrancos que escondem quem está atrás.' : 'De cima se vê o acampamento, e dá para derrubar da beirada.', cl((t - .3) * 3) * cl((h.dur + 4.2 - t) * 3)); } };
  },
  tres() {   // morros lisos em qualquer lugar
    const X0 = 70500, Y0 = 57000, f = (x, y) => { const p = fase(x + X0, y + Y0), k = .5 + .5 * Math.cos(fr(p / 2) * 6.283); return Math.pow(k, 1.2) * (120 + 120 * ru(x, y, 420, 5)) + crista(fr(p)) * 16 + ru(x, y, 240, 6) * 22; };
    const R = mundo(70500, 57000, 2500, 2100, f); luz(R, { x: -1, tan: .62, f: .55 }, .62);
    R.suave = true; const pts = [[640, 1720], [700, 1500], [860, 1270], [960, 1010], [1240, 860], [1520, 960], [1740, 820]], h = caminho(pts, 128), s = caminho(pts.map(p => [p[0] - 74, p[1] + 34]), 128), cam = { x: 640 - VW / 2, y: 1720 - R.at(640, 1720) - VH / 2 - 40 };
    // subir é mais devagar, descer é mais rápido
    let T = 0; return { dur: 13.2, quadro(t, dt) { const p0 = h(T), p1 = h(T + .12), sobe = (R.at(p1.x, p1.y) - R.at(p0.x, p0.y)) / 15; T += dt * cl(1.12 - sobe * .45, .62, 1.5); const a = h(T); segue(cam, { x: a.x, y: a.y - R.at(a.x, a.y) }, dt); limita(cam, R); const cx = cam.x | 0, cy = cam.y | 0;
      terreno(R, cx, cy); gente(R, cx, cy, [{ quem: m.eu, ...a }, { quem: J, ...s(T) }, { peca: 'ossada', x: 1330, y: 1130 }, { peca: 'arbusto', x: 560, y: 1330 }, { peca: 'arbusto', x: 1480, y: 760 }, { peca: 'pedra_grande', x: 1080, y: 1330 }], false);
      letreiro('3 · Relevo livre', 'Morros em qualquer lugar: o chão todo sobe e desce.', cl((t - .3) * 3) * cl((13 - t) * 3)); } };
  } };
window.abreCena = n => { poeira.length = 0; window.C = CENAS[n](); return C.dur; };
window.foto = (t, dt) => { C.quadro(t, dt); return saida.toDataURL('image/jpeg', .93); };
return [window.nomes.filter(n => /tenda|foguei|arbusto|pedra|ossada|barril/.test(n)), window.FALTA || 0];
}
