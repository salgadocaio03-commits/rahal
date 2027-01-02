// Rahal: pessoa de ~64 px desenhada por esqueleto (membros com articulações), portada do protótipo.
// Cada pose vira um canvas com contorno (img) e uma silhueta branca (sil) para a sombra; ficam guardados em cache.
import { lerp, sh, hash, canvas, OL } from './core.js?v=0.4.0';

export const PCW = 84, PCH = 96, OX = 42, OY = 90;
export const WANDER = { skin: '#c98e64', hair: '#3a281a', hat: '#b49a64', band: '#5a3a22', wrap: '#d4c8aa', scarf: '#9a4a36', poncho: '#8e8064', shirt: '#6e6250', pants: '#5a5244', patch: '#6e6450', boot: '#3a2a1c', pack: '#6a5838', roll: '#8a5e3e' };
// o fugitivo da mina: sem chapéu, trapos, sem mochila
export const FUGITIVO = { skin: '#b07850', hair: '#2a1c12', hat: null, band: '#5a3a22', wrap: '#b8aa8c', scarf: '#6a5a48', poncho: null, shirt: '#7a6e58', pants: '#5e5444', patch: '#6e6450', boot: '#4a3828', pack: null, roll: null, chain: 1 };
// guarda das Correntes: boné, colete de couro e o lenço vermelho delas
export const GUARDA = { skin: '#9a6a48', hair: '#2a1c12', hat: '#3e342c', band: '#7a2a1e', wrap: '#8a7a5e', scarf: '#8a2a1e', poncho: '#5a3e2a', shirt: '#4a4034', pants: '#3a342c', patch: '#4a4238', boot: '#2a1e14', pack: null, roll: null };
// outros presos da mina (com as mesmas correntes no pulso) e o morto do desabamento
export const PRESOS = [
  Object.assign({}, FUGITIVO, { skin: '#8a5a3a', hair: '#1a120c', wrap: '#a89c80', scarf: '#5a4e40', shirt: '#6a5e4a', pants: '#4e463a' }),
  Object.assign({}, FUGITIVO, { skin: '#c49068', hair: '#5a4a3a', wrap: '#c0b090', scarf: '#7a4a3a', shirt: '#82745c', pants: '#5a4e40' }),
  Object.assign({}, FUGITIVO, { skin: '#6e4a32', hair: '#d8d0c0', wrap: '#9a8e74', scarf: '#4a5a5e', shirt: '#5e5646', pants: '#463e34' }),
];
export const MORTO = Object.assign({}, FUGITIVO, { skin: '#8e8478', hair: '#3a322a', wrap: '#8a8070', scarf: '#4a4038', shirt: '#5a5246', pants: '#433c33' });
export const MORADOR = { skin: '#8a5a3a', hair: '#1e1410', hat: null, wrap: '#7a6a50', scarf: '#4a5a5e', poncho: '#5e5a4e', shirt: '#4a4438', pants: '#3e3a32', patch: '#4e4a40', boot: '#2a1e14', pack: '#5a4a30', roll: '#6a5a48', goggles: 1 };

const pc = canvas(PCW, PCH);
let g = pc.getContext('2d'), C = WANDER;
function R(x, y, w, h, c) { g.fillStyle = c; g.fillRect(Math.round(OX + x), Math.round(OY + y), w, h); }
function L(x0, y0, x1, y1, w, c) { g.fillStyle = c; const dx = x1 - x0, dy = y1 - y0, n = Math.max(1, Math.ceil(Math.max(Math.abs(dx), Math.abs(dy)))); for (let i = 0; i <= n; i++) { const x = x0 + dx * i / n, y = y0 + dy * i / n; g.fillRect(Math.round(OX + x - w / 2), Math.round(OY + y - w / 2), w, w); } }
function limb(a, b, w, c, dark) { const cc = dark ? sh(c, -.25) : c; L(a[0], a[1], b[0], b[1], w, sh(cc, -.32)); L(a[0] - .5, a[1] - .5, b[0] - .5, b[1] - .5, w - 1, cc); L(a[0] - 1.2, a[1] - .8, b[0] - 1.2, b[1] - .8, 1, sh(cc, .16)); }
function wrapped(a, b, w, dark) { limb(a, b, w, C.wrap, dark); const n = 4; for (let i = 1; i < n; i++) { const t = i / n; R(lerp(a[0], b[0], t) - w / 2, lerp(a[1], b[1], t) - .5, w - 1, 1, sh(C.wrap, dark ? -.45 : -.3)); } }
function boot(x, y, side, dark) { const c = dark ? sh(C.boot, -.25) : C.boot; if (side) { R(x - 3, y - 7, 7, 7, c); R(x - 3, y - 3, 9, 3, c); R(x - 3, y - 7, 7, 1, sh(c, .22)); R(x + 5, y - 2, 1, 2, sh(c, -.3)); R(x - 3, y - 1, 9, 1, sh(c, -.4)); } else { R(x - 3.5, y - 7, 7, 7, c); R(x - 3.5, y - 7, 7, 1, sh(c, .22)); R(x - 3.5, y - 1, 7, 1, sh(c, -.4)); R(x + 2.5, y - 6, 1, 5, sh(c, -.25)); } }
function cuff(x, y) { if (!C.chain) return; R(x - 3, y - 1, 6, 2, '#55555c'); R(x - 3, y - 1, 6, 1, '#9a9aa0'); }
function blade(h, ang, len) { const cs = Math.cos(ang), sn = Math.sin(ang), mx = h[0] + cs * 4, my = h[1] + sn * 4, ex = h[0] + cs * len, ey = h[1] + sn * len; L(h[0] - cs * 2, h[1] - sn * 2, mx, my, 3, '#4a3020'); R(mx - 2, my - 2, 4, 4, '#5a5a5e'); L(mx, my, ex, ey, 4, '#4a4642'); L(mx - .5, my - .6, ex - .5, ey - .6, 3, '#8c8478'); L(mx - 1, my - 1.2, ex - 1, ey - 1.2, 1, '#cfc8ba'); }
function hatFront(hx, top, back) { const h = C.hat; if (!h) return; R(hx - 11, top + 2, 22, 3, sh(h, -.3)); R(hx - 10, top + 1, 20, 3, h); R(hx - 10, top + 1, 20, 1, sh(h, .2)); R(hx - 6, top - 4, 12, 6, h); R(hx - 6, top - 4, 12, 1, sh(h, .25)); R(hx + 3, top - 4, 3, 6, sh(h, -.18)); R(hx - 6, top, 12, 2, C.band); if (!back) R(hx - 11, top + 4, 22, 1, sh(h, -.45)); }
function headFront(hx, top, back, wince) {
  R(hx - 2, top + 13, 4, 3, sh(C.skin, -.2)); R(hx - 6, top + 1, 12, 12, C.skin); R(hx - 5, top, 10, 1, C.skin); R(hx - 5, top + 13, 10, 1, sh(C.skin, -.1)); R(hx + 5, top + 1, 1, 12, sh(C.skin, -.16));
  if (!C.hat) { R(hx - 6, top - 1, 12, 5, C.wrap); R(hx - 6, top - 1, 12, 1, sh(C.wrap, .2)); R(hx - 7, top + 1, 2, 4, sh(C.wrap, -.2)); R(hx + 5, top + 1, 2, 4, sh(C.wrap, -.3)); }
  if (back) { R(hx - 6, top + 1, 12, 10, C.hair); R(hx - 6, top + 9, 12, 2, sh(C.hair, -.25)); R(hx - 2, top + 11, 4, 3, C.scarf); R(hx - 7, top + 11, 14, 4, C.scarf); hatFront(hx, top, true); return; }
  R(hx - 6, top + 1, 12, 4, sh(C.skin, -.22)); R(hx - 7, top + 5, 1, 3, sh(C.skin, -.1)); R(hx + 6, top + 5, 1, 3, sh(C.skin, -.25));
  const ey = top + 6;
  if (C.goggles) { R(hx - 5, ey - 1, 10, 3, '#3a3430'); R(hx - 4, ey - 1, 3, 2, '#7a9aa0'); R(hx + 1, ey - 1, 3, 2, '#7a9aa0'); R(hx - 4, ey - 1, 1, 1, '#c8e0e4'); }
  else if (wince) { R(hx - 4, ey, 3, 1, '#2a1810'); R(hx + 2, ey, 3, 1, '#2a1810'); R(hx - 4, ey - 1, 3, 1, sh(C.skin, -.4)); R(hx + 2, ey - 1, 3, 1, sh(C.skin, -.4)); }
  else { R(hx - 4, ey, 2, 2, '#1e140c'); R(hx + 2, ey, 2, 2, '#1e140c'); R(hx - 4, ey, 1, 1, '#e8dcc4'); R(hx + 2, ey, 1, 1, '#e8dcc4'); R(hx - 4, ey - 1, 3, 1, sh(C.skin, -.35)); R(hx + 2, ey - 1, 3, 1, sh(C.skin, -.35)); }
  R(hx, top + 8, 1, 2, sh(C.skin, -.18));
  R(hx - 6, top + 10, 12, 4, C.scarf); R(hx - 6, top + 10, 12, 1, sh(C.scarf, .2)); R(hx - 7, top + 13, 14, 3, sh(C.scarf, -.1)); R(hx + 4, top + 11, 2, 4, sh(C.scarf, -.25)); for (let i = -5; i < 6; i += 3) R(hx + i, top + 12, 1, 1, sh(C.scarf, -.3));
  hatFront(hx, top, false);
}
function headSide(hx, top, wince) {
  R(hx - 1, top + 13, 4, 3, sh(C.skin, -.2)); R(hx - 5, top + 1, 11, 12, C.skin); R(hx - 4, top, 9, 1, C.skin); R(hx + 6, top + 6, 1, 2, C.skin); R(hx - 5, top + 1, 11, 4, sh(C.skin, -.22));
  R(hx - 6, top, 6, 11, C.hair); R(hx - 6, top + 9, 5, 2, sh(C.hair, -.25)); R(hx - 2, top + 5, 2, 3, sh(C.skin, -.25));
  if (!C.hat) { R(hx - 6, top - 1, 12, 5, C.wrap); R(hx - 6, top - 1, 12, 1, sh(C.wrap, .2)); }
  if (C.goggles) { R(hx + 1, top + 5, 5, 3, '#3a3430'); R(hx + 2, top + 5, 3, 2, '#7a9aa0'); } else if (wince) R(hx + 2, top + 6, 3, 1, '#2a1810'); else { R(hx + 3, top + 6, 2, 2, '#1e140c'); R(hx + 3, top + 6, 1, 1, '#e8dcc4'); }
  R(hx - 3, top + 10, 10, 4, C.scarf); R(hx - 3, top + 10, 10, 1, sh(C.scarf, .2)); R(hx - 4, top + 13, 10, 3, sh(C.scarf, -.1));
  if (C.hat) { const h = C.hat; R(hx - 12, top + 2, 25, 3, sh(h, -.3)); R(hx - 11, top + 1, 23, 2, h); R(hx - 11, top + 1, 23, 1, sh(h, .2)); R(hx - 6, top - 4, 12, 6, h); R(hx - 6, top - 4, 12, 1, sh(h, .25)); R(hx - 6, top, 12, 2, C.band); R(hx + 4, top + 4, 9, 1, sh(h, -.45)); }
}
function scarfTail(x, y, w, dir) { let px = x, py = y; for (let i = 1; i <= 5; i++) { const nx = x - dir * i * 2.6, ny = y + i * 1.2 + Math.sin(w - i * .9) * 1.6 * i * .35; L(px, py, nx, ny, i < 3 ? 3 : 2, i % 2 ? C.scarf : sh(C.scarf, -.2)); px = nx; py = ny; } }
function poncho(lx, shY, back, mv, ph) {
  if (!C.poncho) return;
  const sw = mv ? Math.sin(ph * 2) * .8 : 0;
  for (let i = 0; i < 12; i++) { const w = Math.round(18 + i * .55), x = lx * (1 - i / 14) - w / 2 + sw * (i / 12); R(x, shY - 1 + i, w, 1, i < 2 ? sh(C.poncho, .18) : C.poncho); R(x, shY - 1 + i, 1, 1, sh(C.poncho, .25)); R(x + w - 1, shY - 1 + i, 2, 1, sh(C.poncho, -.3)); }
  for (let x = -11; x < 12; x += 3) { const d = (hash(x + 20, 3) * 3) | 0; R(lx * .15 + x + sw, shY + 11, 2, 1 + d, sh(C.poncho, -.12)); }
  if (!back) { R(lx - 1, shY - 1, 2, 6, sh(C.poncho, -.35)); R(lx + 3, shY + 3, 1, 6, sh(C.poncho, -.2)); }
}
// trapos rasgados no lugar do poncho (o fugitivo)
function rags(lx, shY, side) {
  if (C.poncho) return;
  for (let i = 0; i < 14; i++) { const w = side ? 10 : 14; R(lx * (1 - i / 14) - w / 2, shY + i, w, 1, i % 5 === 0 ? sh(C.shirt, -.15) : C.shirt); }
  for (let x = -6; x < 7; x += 3) R(lx * .1 + x, shY + 14, 2, 1 + ((hash(x + 40, 9) * 3) | 0), sh(C.shirt, -.2));
  R(lx - 1, shY + 2, 2, 8, sh(C.shirt, -.25));
}

// pontos de cada parte do corpo no desenho atual (para manchas de sangue e faixas)
const ANC = {};
const PIDX = ['cabeca', 'tronco', 'bracoE', 'bracoD', 'pernaE', 'pernaD'];
function marks(s) {
  for (let i = 0; i < 6; i++) {
    const a = ANC[PIDX[i]]; if (!a) continue;
    const x = a[0], y = a[1];
    if (s.bd & (1 << i)) { R(x - 3, y - 1, 6, 3, '#e8e0cc'); R(x - 3, y + 1, 6, 1, '#b8ae96'); R(x - 1, y - 1, 1, 3, '#cfc6ae'); }
    if (s.wd & (1 << i)) { R(x - 1, y - 1, 3, 2, '#6a1a12'); R(x, y, 2, 2, '#8e2a1a'); R(x + 1, y + 2, 1, 2, '#6a1a12'); }
  }
}
// porrete cravejado: cabo de madeira e cabeça grossa com pregos
function club(h, ang, len) {
  const cs = Math.cos(ang), sn = Math.sin(ang), hx = h[0] + cs * (len - 7), hy = h[1] + sn * (len - 7), ex = h[0] + cs * len, ey = h[1] + sn * len;
  L(h[0] - cs * 2, h[1] - sn * 2, hx, hy, 3, '#4a3020'); L(h[0] - cs * 2 - .5, h[1] - sn * 2 - .5, hx - .5, hy - .5, 1, '#7a5634');
  L(hx, hy, ex, ey, 6, '#3e2818'); L(hx - .5, hy - .5, ex - .5, ey - .5, 4, '#6a4a2e'); L(hx - 1, hy - 1.2, ex - 1, ey - 1.2, 1, '#8e6a44');
  for (let k = 0; k < 3; k++) { const t = .25 + k * .3, nx = lerp(hx, ex, t), ny = lerp(hy, ey, t); R(nx - sn * 3.5, ny + cs * 3.5, 1, 1, '#b8b8c0'); R(nx + sn * 3, ny - cs * 3, 1, 1, '#9a9aa0'); }
}
// picareta: cabo comprido e a ponta de ferro atravessada
function pick(h, ang, len) {
  const cs = Math.cos(ang), sn = Math.sin(ang), ex = h[0] + cs * (len + 3), ey = h[1] + sn * (len + 3);
  L(h[0] - cs * 3, h[1] - sn * 3, ex, ey, 3, '#4a3020'); L(h[0] - cs * 3 - .5, h[1] - sn * 3 - .5, ex - .5, ey - .5, 1, '#7a5634');
  L(ex - sn * 7, ey + cs * 7, ex + sn * 6, ey - cs * 6, 3, '#55555c'); L(ex - sn * 7 - .5, ey + cs * 7 - .5, ex + sn * 6 - .5, ey - cs * 6 - .5, 1, '#9a9aa0');
}
const weapon = (s, h, a, len) => { if (s.wpn === 1) club(h, a, len); else if (s.wpn === 2) pick(h, a, len); else if (s.wpn === 3) blade(h, a, Math.min(len, 13)); else if (s.blade) blade(h, a, len); };

// deitado (desacordado, de barriga para cima) ou rastejando (de bruços, braços puxando o chão)
// desenhado em pé; o render gira 90 graus
function drawLie(s) {
  g.clearRect(0, 0, PCW, PCH);
  const ko = s.ko, back = !ko, cp = s.cp, hipY = -31, shY = hipY - 18;
  for (const i of [-1, 1]) {
    const bend = !ko && (cp + (i < 0 ? 0 : 2)) % 4 === 1 ? 1 : 0;
    const hip = [i * 3, hipY], knee = [i * (4.5 + bend * 3), hipY + 15 - bend * 5], foot = [i * (4.5 + bend * 1.5), -bend * 4];
    limb(hip, knee, 7, C.pants, i > 0); R(knee[0] - 3, knee[1] - 3, 5, 4, C.patch); limb(knee, [foot[0], foot[1] - 6], 6, C.pants, i > 0); boot(foot[0], foot[1], false, i > 0); cuff(foot[0], foot[1] - 8);
    ANC[i < 0 ? 'pernaE' : 'pernaD'] = knee;
  }
  R(-6, hipY - 1, 12, 4, C.pants); R(-6, hipY - 2, 12, 2, '#3a2616');
  for (let i = 0; i < 14; i++) R(-7, shY + i, 14, 1, C.shirt);
  poncho(0, shY, back, false, 0); rags(0, shY, false);
  if (back && C.pack) { R(-8, shY + 1, 16, 17, C.pack); R(-8, shY + 1, 16, 1, sh(C.pack, .25)); }
  ANC.tronco = [0, shY + 6];
  for (const i of [-1, 1]) {
    const sp = [i * 8, shY + 4]; let el, hd;
    if (ko) { el = [i * 13, shY + 9]; hd = [i * 17, shY + 15]; }
    else { const reach = (cp + (i < 0 ? 0 : 2)) % 4 < 2 ? 1 : .35; el = [i * 9.5, shY - 1 - reach * 4]; hd = [i * 7, shY - 6 - reach * 10]; }
    wrapped(sp, el, 5, i > 0); wrapped(el, hd, 5, i > 0); R(hd[0] - 1.5, hd[1] - 1.5, 4, 4, C.skin); cuff(hd[0], hd[1] - 1);
    ANC[i < 0 ? 'bracoE' : 'bracoD'] = el;
  }
  headFront(0, shY - 16, back, ko);
  ANC.cabeca = [-1, shY - 13];
  marks(s);
}

// desenha a pose em pc; s = { dir, mv, run, cr, ph, leg, arm, tired, atk, hv, aim, blk, fl, wpn, wd, bd, armD, lie, ko, cp, bnd, breath, scarf }
function drawPose(s) {
  if (s.lie) return drawLie(s);
  g.clearRect(0, 0, PCW, PCH);
  for (const k in ANC) delete ANC[k];
  const d = s.dir, side = d === 'l' || d === 'r', back = d === 'u', mv = s.mv, run = s.run, ph = s.ph, tired = s.tired, cr = s.cr || s.bnd ? 1 : 0;
  const injSt = s.leg && mv && Math.sin(ph + Math.PI) <= 0;
  const breath = s.breath;
  const atk = s.atk, ease = atk < 0 ? 0 : atk < .3 ? atk / .3 * .15 : atk < .55 ? .15 + (atk - .3) / .25 * .85 : 1;
  const lowAtk = atk >= 0 && s.aim > 0 ? 3 : 0;
  const bob = mv ? Math.abs(Math.sin(ph)) * (run ? 2 : 1.2) : 0, dip = injSt ? 2.5 : 0;
  const hipY = -31 + bob + dip + (tired ? 1 : 0) + cr * 9 + lowAtk;
  const shY = hipY - 18 + (tired ? 2 : 0) + breath * .6 + cr * 3 + (s.fl ? 1 : 0) + (s.blk ? 1 : 0);
  let lean = 0; if (side) lean = s.fl ? -3 : run ? 4 : tired ? 3 : cr ? 5 : s.blk ? 2 : atk >= 0 ? (ease > .3 ? 3 : -1) : s.leg ? 1 : 0; else if (s.leg && mv) lean = injSt ? -2 : -.5;
  const wince = injSt || s.fl;
  const atkSide = s.armD ? -1 : 1;
  // ângulos do golpe: forte começa mais atrás; alto e baixo mudam onde termina
  const fa0 = s.hv ? -2.3 : -1.25, fa1 = 2.1 + s.aim * .45, ba0 = .5, ba1 = s.hv ? -3.0 : -2.6;
  const sa0 = s.hv ? -2.9 : -2.1, sa1 = 1.0 + s.aim * .55;
  if (!side) {
    for (const i of [-1, 1]) {
      const sn = Math.sin(ph + (i < 0 ? 0 : Math.PI)); let lift = mv ? Math.max(0, sn) * (run ? 5 : cr ? 2 : 3) : 0; const inj = s.leg && i > 0; if (inj) lift *= .25;
      const fy = -lift + (mv ? Math.cos(ph + (i < 0 ? 0 : Math.PI)) * (back ? -1 : 1) * 1.2 : 0), fx = i * (4.5 + cr * 3), hip = [i * 3, hipY], knee = [i * (4.6 + cr * 4), hipY + 15 - cr * 6 - lift * .7 + (inj && injSt ? -1 : 0)];
      limb(hip, knee, 7, C.pants, i > 0); R(knee[0] - 3, knee[1] - 3, 5, 4, i > 0 ? sh(C.patch, -.2) : C.patch); limb(knee, [fx, fy - 6], 6, C.pants, i > 0); boot(fx, fy, false, i > 0); cuff(fx, fy - 8);
      ANC[i < 0 ? 'pernaE' : 'pernaD'] = knee;
    }
    R(-6, hipY - 1, 12, 4, C.pants); R(-6, hipY - 2, 12, 2, '#3a2616'); if (!back) R(-1, hipY - 2, 2, 2, '#b8a060');
    for (let i = 0; i < 14; i++) R(lean * (1 - i / 14) - 7, shY + i, 14, 1, C.shirt);
    if (back && C.roll) { const bx = lean * .5; R(bx - 8, shY - 4, 16, 5, C.roll); R(bx - 8, shY - 4, 16, 1, sh(C.roll, .25)); R(bx - 8, shY - 1, 16, 1, sh(C.roll, -.3)); R(bx - 3, shY - 4, 1, 5, sh(C.roll, -.4)); R(bx + 3, shY - 4, 1, 5, sh(C.roll, -.4)); }
    poncho(lean, shY, back, mv, ph); rags(lean, shY, false);
    if (back && C.pack) { const bx = lean * .5; R(bx - 8, shY + 1, 16, 17, C.pack); R(bx - 8, shY + 1, 16, 1, sh(C.pack, .25)); R(bx - 8, shY + 6, 16, 3, sh(C.pack, -.22)); R(bx - 2, shY + 7, 4, 2, '#b8a060'); R(bx - 7, shY + 17, 14, 1, sh(C.pack, -.4)); R(bx + 7, shY + 1, 1, 17, sh(C.pack, -.25)); R(bx - 10, shY + 8, 3, 6, '#5a6a6e'); R(bx - 10, shY + 8, 1, 6, '#7a8a8e'); }
    ANC.tronco = [lean * .6 + 2, shY + 6];
    for (const i of [-1, 1]) {
      const sn = Math.sin(ph + (i < 0 ? Math.PI : 0)), sw = mv ? sn * (run ? 4 : 2.2) : 0, sp = [lean + i * 8, shY + 4];
      const an = i < 0 ? 'bracoE' : 'bracoD';
      if (i === atkSide && atk >= 0) { const a = back ? lerp(ba0, ba1, ease) : lerp(i > 0 ? fa0 : Math.PI - fa0, i > 0 ? fa1 : Math.PI - fa1, ease), hd = [sp[0] + Math.cos(a) * 15, sp[1] + Math.sin(a) * 15], el = [(sp[0] + hd[0]) / 2 + Math.sin(a) * 1.5, (sp[1] + hd[1]) / 2 - Math.cos(a) * 1.5]; if (back) weapon(s, hd, a, 19); wrapped(sp, el, 5); wrapped(el, hd, 5); R(hd[0] - 1.5, hd[1] - 1.5, 4, 4, C.skin); if (!back) weapon(s, hd, a, 19); ANC[an] = el; continue; }
      if (i > 0 && s.armD) { const el = [sp[0] + 1.5, shY + 11], hd = [sp[0] + 2, shY + 19]; wrapped(sp, el, 5, true); wrapped(el, hd, 5, true); R(hd[0] - 1.5, hd[1] - 1, 4, 4, sh(C.skin, -.25)); ANC[an] = el; continue; }
      if (i < 0 && s.arm) { ANC[an] = [sp[0], shY + 9]; if (back) { wrapped(sp, [sp[0] + 1, shY + 16], 5); continue; } const el = [sp[0], shY + 11], hd = [lean + 1, shY + 12]; wrapped(sp, el, 5); wrapped(el, hd, 5); L(el[0] - 1, el[1] + 1, hd[0] + 1, hd[1] + 1, 5, '#efe8d8'); L(hd[0], hd[1], lean + 7, shY + 1, 2, '#efe8d8'); continue; }
      if (s.blk || s.bnd) {
        const el = s.bnd ? [lean + i * 8, shY + 10] : [lean + i * 7, shY + 9], hd = s.bnd ? [lean + i * 2, shY + 12] : [lean + i * 3, shY - 2];
        if (back) { wrapped(sp, el, 5, i > 0); ANC[an] = el; continue; }
        wrapped(sp, el, 5, i > 0); wrapped(el, hd, 5, i > 0); R(hd[0] - 1.5, hd[1] - 1.5, 4, 4, C.skin); cuff(hd[0], hd[1] + 2);
        if (i > 0 && s.blk) weapon(s, hd, -2.0, 17);
        ANC[an] = el; continue;
      }
      const el = [sp[0] + i * 1.5, shY + 11 - sw * .4], hd = [sp[0] + i * 1.8, shY + 18 - sw - cr * 2]; wrapped(el, hd, 5, i > 0); R(hd[0] - 1.5, hd[1] - 1, 4, 4, i > 0 ? sh(C.skin, -.15) : C.skin); cuff(hd[0], hd[1] - 3);
      if (i > 0 && !back) weapon(s, [hd[0] + 1, hd[1] + 1], 1.25, 15);
      ANC[an] = el;
    }
    if (!back) scarfTail(lean * 1.2 - 5, shY - 2, s.scarf, 1);
    headFront(lean * 1.2, shY - 16 + (tired ? 1 : 0), back, wince);
    ANC.cabeca = [lean * 1.2 - 2, shY - 13];
    if (back) scarfTail(lean * 1.2, shY - 4, s.scarf, 1);
    marks(s);
  } else {
    const fwd = d === 'r' ? 1 : -1; g.save(); if (fwd < 0) { g.translate(PCW, 0); g.scale(-1, 1); }
    const legs = []; for (const i of [-1, 1]) { const off = i < 0 ? 0 : Math.PI, inj = s.leg && i > 0, sn = Math.sin(ph + off), c = Math.cos(ph + off), amp = (run ? 9 : cr ? 4 : 6) * (inj ? .55 : 1); legs.push({ i, fx: mv ? sn * amp : 0, lift: mv ? Math.max(0, c) * (run ? 5 : cr ? 2 : 3) * (inj ? .2 : 1) : 0, inj }); }
    const arms = []; for (const i of [-1, 1]) { const sn = Math.sin(ph + (i < 0 ? 0 : Math.PI)); arms.push({ i, hx: mv ? -sn * (run ? 6 : cr ? 2 : 5) : 0 }); }
    const drawLeg = (Lg, dark) => { const hip = [lean * .2, hipY], foot = [Lg.fx + cr * 2, -Lg.lift], knee = [(hip[0] + foot[0]) / 2 + (Lg.inj ? 0 : 1.5 + Lg.lift * .7) + cr * 6, hipY + 15 - cr * 7 - Lg.lift * .5]; limb(hip, knee, 7, C.pants, dark); R(knee[0] - 1, knee[1] - 3, 4, 4, dark ? sh(C.patch, -.2) : C.patch); limb(knee, [foot[0], foot[1] - 6], 6, C.pants, dark); boot(foot[0], foot[1], true, dark); cuff(foot[0], foot[1] - 8); ANC[Lg.i < 0 ? 'pernaE' : 'pernaD'] = knee; };
    const drawArm = (A, dark) => {
      const sp = [lean + 1, shY + 4], an = A.i < 0 ? 'bracoE' : 'bracoD';
      if (A.i === atkSide && atk >= 0) { const a = lerp(sa0, sa1, ease), hd = [sp[0] + Math.cos(a) * 15, sp[1] + Math.sin(a) * 15], el = [(sp[0] + hd[0]) / 2 - Math.sin(a) * 1.5, (sp[1] + hd[1]) / 2 + Math.cos(a) * 1.5]; wrapped(sp, el, 5); wrapped(el, hd, 5); R(hd[0] - 1.5, hd[1] - 1.5, 4, 4, C.skin); weapon(s, hd, a, 19); ANC[an] = el; return; }
      if (A.i > 0 && s.armD) { const el = [sp[0], shY + 11], hd = [sp[0] + 1, shY + 19]; wrapped(sp, el, 5, true); wrapped(el, hd, 5, true); R(hd[0] - 1.5, hd[1] - 1, 4, 4, sh(C.skin, -.25)); ANC[an] = el; return; }
      if (A.i < 0 && s.arm) { const el = [sp[0] + 1, shY + 11], hd = [sp[0] + 7, shY + 10]; wrapped(sp, el, 5, dark); wrapped(el, hd, 5, dark); L(el[0], el[1] + 1, hd[0], hd[1] + 1, 5, '#efe8d8'); ANC[an] = el; return; }
      if (s.blk || s.bnd) {
        const k = A.i < 0 ? 2 : 0, el = s.bnd ? [sp[0] + 4, shY + 11] : [sp[0] + 4 - k, shY + 9], hd = s.bnd ? [sp[0] + 7, shY + 13] : [sp[0] + 9 - k, shY + 1];
        wrapped(sp, el, 5, dark); wrapped(el, hd, 5, dark); R(hd[0] - 1.5, hd[1] - 1.5, 4, 4, dark ? sh(C.skin, -.2) : C.skin);
        if (A.i > 0 && s.blk) weapon(s, hd, -1.35, 17);
        ANC[an] = el; return;
      }
      let el, hd; if (run) { el = [sp[0] + A.hx * .6 - 2, shY + 9]; hd = [sp[0] + A.hx + 3, shY + 13]; } else if (cr) { el = [sp[0] + A.hx * .5 + 3, shY + 9]; hd = [sp[0] + A.hx + 7, shY + 12]; } else { el = [sp[0] + A.hx * .5, shY + 11]; hd = [sp[0] + A.hx, shY + 18]; }
      wrapped(sp, el, 5, dark); wrapped(el, hd, 5, dark); R(hd[0] - 1.5, hd[1] - 1, 4, 4, dark ? sh(C.skin, -.2) : C.skin); cuff(hd[0], hd[1] - 3); if (A.i > 0) weapon(s, [hd[0] + 1, hd[1] + 1], .9, 15);
      ANC[an] = el;
    };
    drawArm(arms[0], true); drawLeg(legs[0], true);
    const bx = lean * .6;
    if (C.roll) { R(bx - 12, shY - 3, 8, 5, C.roll); R(bx - 12, shY - 3, 8, 1, sh(C.roll, .25)); }
    if (C.pack) { R(bx - 12, shY + 1, 7, 18, C.pack); R(bx - 12, shY + 1, 7, 1, sh(C.pack, .25)); R(bx - 12, shY + 18, 7, 1, sh(C.pack, -.4)); R(bx - 12, shY + 7, 7, 2, sh(C.pack, -.25)); R(bx - 14, shY + 9, 3, 7, '#5a6a6e'); }
    for (let k = 0; k < 15; k++) { const t = k / 15, x = lean * (1 - t); R(x - 5, shY + k, 10, 1, C.shirt); }
    R(-5, hipY - 2, 10, 2, '#3a2616'); R(-5, hipY, 10, 3, C.pants);
    if (C.poncho) {
      for (let i = 0; i < 12; i++) { const x = lean * (1 - i / 14); R(x - 6, shY - 1 + i, 12 + i * .3, 1, i < 2 ? sh(C.poncho, .18) : C.poncho); R(x - 6, shY - 1 + i, 1, 1, sh(C.poncho, -.25)); }
      for (let x = -6; x < 8; x += 3) R(x + lean * .15, shY + 11, 2, 1 + ((hash(x + 30, 5) * 3) | 0), sh(C.poncho, -.12));
    } else rags(lean, shY, true);
    ANC.tronco = [lean * .5, shY + 6];
    drawLeg(legs[1], false);
    scarfTail(lean * 1.3 - 3, shY - 3, s.scarf, 1);
    headSide(lean * 1.3 + 1, shY - 16 + (tired ? 2 : 0), wince);
    ANC.cabeca = [lean * 1.3 - 1, shY - 13];
    drawArm(arms[1], false);
    marks(s);
    g.restore();
  }
}

// cache de poses: chave -> { img, sil }
const CACHE = new Map(); const MAXC = 900;
export function poseKey(s, palId) {
  return palId + '|' + s.dir + (s.mv ? 1 : 0) + (s.run ? 1 : 0) + (s.cr ? 1 : 0) + (s.leg ? 1 : 0) + (s.arm ? 1 : 0) + (s.tired ? 1 : 0) + (s.blade ? 1 : 0) + s.breath
    + '|' + s.ph + '|' + s.atk + '|' + s.scarf + '|' + (s.hv ? 1 : 0) + s.aim + (s.blk ? 1 : 0) + (s.fl ? 1 : 0) + s.wpn + (s.armD ? 1 : 0) + (s.bnd ? 1 : 0) + '|' + s.wd + '.' + s.bd + '|' + (s.lie ? (s.ko ? 'k' : 'c' + s.cp) : '');
}
// quantiza o estado para reaproveitar quadros: passo em 16 fases, golpe em 10, lenço em 6
export function quant(e, T) {
  const lie = (e.lieA || 0) > .5;
  const ph = e.moving && !lie ? Math.round(((e.ph % (Math.PI * 2)) + Math.PI * 2) % (Math.PI * 2) / (Math.PI * 2) * 16) % 16 : 0;
  const atk = e.atk >= 0 && !lie ? Math.min(9, Math.floor(e.atk * 10)) : -1;
  const breath = e.moving || lie ? 0 : (Math.sin(T * (e.tired > 0 ? 9 : 2.2) + (e.npc ? 2 : 0)) > (e.tired > 0 ? 0 : .4) ? 1 : 0);
  const sc = lie ? 0 : Math.floor(((e.scarf || 0) % 6.283) / 6.283 * 6);
  const cp = lie && e.crawl && e.moving ? Math.floor(((e.ph % 6.283) + 6.283) % 6.283 / 6.283 * 4) : 0;
  return {
    dir: lie ? 'd' : e.dir, mv: !!e.moving && !lie, run: !!e.run, cr: !!e.crouch, leg: !!e.leg, arm: !!e.arm, tired: e.tired > 0, blade: !!e.blade, breath, ph, atk, scarf: sc,
    hv: !!e.hv, aim: atk >= 0 ? (e.aim || 0) : 0, blk: !!e.blocking && atk < 0, fl: !!e.fl, wpn: e.wpn === 'porrete' ? 1 : e.wpn === 'picareta' ? 2 : e.wpn === 'faca' ? 3 : 0, armD: !!e.armD, bnd: !!e.band,
    wd: e.wd || 0, bd: e.bd || 0, lie, ko: !!e.ko, cp,
  };
}
export function poseCanvas(q, palId, pal, make) {
  const k = poseKey(q, palId);
  let v = CACHE.get(k);
  if (v) { CACHE.delete(k); CACHE.set(k, v); return v; }
  C = pal;
  drawPose({ ...q, ph: q.ph / 16 * Math.PI * 2, atk: q.atk < 0 ? -1 : (q.atk + .5) / 10, scarf: q.scarf / 6 * 6.283 });
  // contorno escuro e silhueta
  const img = canvas(PCW, PCH), og = img.getContext('2d');
  for (const [a, b] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) og.drawImage(pc, a, b);
  og.globalCompositeOperation = 'source-in'; og.fillStyle = OL; og.fillRect(0, 0, PCW, PCH); og.globalCompositeOperation = 'source-over'; og.drawImage(pc, 0, 0);
  const sil = canvas(PCW, PCH), sg = sil.getContext('2d'); sg.drawImage(img, 0, 0); sg.globalCompositeOperation = 'source-in'; sg.fillStyle = '#fff'; sg.fillRect(0, 0, PCW, PCH);
  v = make ? make(img, sil) : { img, sil };
  CACHE.set(k, v);
  if (CACHE.size > MAXC) { const first = CACHE.keys().next().value; const old = CACHE.get(first); CACHE.delete(first); if (old.destroy) old.destroy(); }
  return v;
}
export const poseCacheSize = () => CACHE.size;
