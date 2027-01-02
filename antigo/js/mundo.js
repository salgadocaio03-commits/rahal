// Rahal: monta o mundo da Fase 1 (objetos, prédios, luzes, colisão). Os objetos ficam guardados por pedaço;
// render.js só cria os sprites dos pedaços perto da câmera.
import { TS, MW, MH, CH, NCX, NCY, Rng, hash, hyp } from './core.js?v=0.4.0';
import { kindAt, K } from './terreno.js?v=0.4.0';
import { roadY, BUILDINGS, PLAZA, MESA, BARRIER_X, START, MINE, mineTile, inMineBlock, DOORWAY } from './lugares.js?v=0.4.0';
import { SPR, mkRoof } from './sprites.js?v=0.4.0';

export const solid = new Uint8Array(MW * MH);
export const low = new Uint8Array(MW * MH);   // fresta baixa: só passa agachado (os guardas não passam)
export const OBJ = [];                       // todos os objetos desenháveis
export const BUCKET = Array.from({ length: NCX * NCY }, () => []);
export const LIGHTS = [];                    // luzes que acendem à noite
export const TALL = [];                      // objetos que ficam transparentes quando você passa atrás
export const ROOFS = [];                     // telhados e cobertura do posto
export const INTER = [];                     // coisas com que dá para interagir (mirante, morador)
export const TUFTS = [];
// montes de sucata (em tiles), perto das ruínas
export const JUNK = [[124, 178.5], [265, 143], [74.5, 124.5], [113, 97], [255, 124], [170.5, 153], [93, 174], [202, 60], [344, 126]];

function bucketOf(x, y) {
  const cx = Math.max(0, Math.min(NCX - 1, Math.floor(x / (CH * TS)))), cy = Math.max(0, Math.min(NCY - 1, Math.floor(y / (CH * TS))));
  return cy * NCX + cx;
}
export function addObj(o) { OBJ.push(o); BUCKET[bucketOf(o.x, o.y)].push(o); return o; }
function setSolid(tx0, ty0, w, h) { for (let y = ty0; y < ty0 + h; y++) for (let x = tx0; x < tx0 + w; x++) if (x >= 0 && y >= 0 && x < MW && y < MH) solid[y * MW + x] = 1; }
export const isSolidT = (tx, ty) => tx < 0 || ty < 0 || tx >= MW || ty >= MH || solid[ty * MW + tx] === 1;

// sprite comum: (x,y) é o pé em pixels do mundo; ax,ay é o ponto do pé dentro do desenho
function put(spr, x, y, o = {}) {
  const c = SPR[spr];
  const e = { kind: 'spr', spr, x, y, ax: o.ax ?? Math.round(c.width / 2), ay: o.ay ?? c.height - 2, cast: o.cast !== false, fa: 1, z: o.z ?? 0 };
  e.tall = o.tall ?? e.ay > 80;
  if (e.tall) TALL.push(e);
  if (o.solid) setSolid(...o.solid);
  if (o.light) LIGHTS.push(Object.assign({ x, y: y - (o.light.dy || 0) }, o.light));
  return addObj(e);
}
const T = v => v * TS;

// ---------- prédios ----------
export const BLD = [];
function building(b) {
  const B = Object.assign({}, b, { inside: false, fa: 1 });
  BLD.push(B);
  const pre = b.mat === 'zinco' ? 'zw' : 'mw';
  for (let x = b.x0; x <= b.x1; x++) {
    addObj({ kind: 'wall', b: B, tx: x, ty: b.y0, pre, x: x * TS + 16, y: (b.y0 + 1) * TS - 1 }); solid[b.y0 * MW + x] = 1;
    if (x !== b.door) { addObj({ kind: 'wall', b: B, tx: x, ty: b.y1, pre, south: 1, x: x * TS + 16, y: (b.y1 + 1) * TS - 1 }); solid[b.y1 * MW + x] = 1; }
  }
  for (let y = b.y0 + 1; y < b.y1; y++) for (const x of [b.x0, b.x1]) { addObj({ kind: 'wall', b: B, tx: x, ty: y, pre, x: x * TS + 16, y: (y + 1) * TS - 1 }); solid[y * MW + x] = 1; }
  const key = 'roof_' + b.id; SPR[key] = mkRoof(b);
  const roof = addObj({ kind: 'roof', b: B, spr: key, x: (b.x0 + b.x1 + 1) * TS / 2, y: (b.y1 + 1) * TS, left: b.x0 * TS - 9, top: b.y0 * TS - 61, fa: 1, cast: true });
  B.roof = roof; ROOFS.push(roof);
  B.inRect = (px, py) => px > b.x0 * TS && px < (b.x1 + 1) * TS && py > (b.y0 + 1) * TS && py < (b.y1 + 1) * TS + 2;
  // janela acesa à noite
  LIGHTS.push({ x: (b.x0 + b.x1 + 1) * TS / 2, y: (b.y0 + b.y1 + 1) * TS / 2, r: 70 + (b.x1 - b.x0) * 10, c: 0xffb060, k: 'casa', b: B });
  return B;
}

// ---------- dentro da mina ----------
const ML = (x, y, r) => put('mlamp', T(x), T(y), { cast: false, light: { r, c: 0xffb868, dy: 34, k: 'mina' } });
function buildMineInside() {
  const P = (s, x, y, o = {}) => put(s, T(x), T(y), Object.assign({ cast: false }, o));
  // galeria do sal: onde os presos cavam. O desabamento derrubou a parede do sul e abriu a fresta
  ML(15, 22.9, 130);
  P('escora', 10.4, 23.12); P('escora', 19.2, 23.12); P('escora', 9.2, 25.12);
  P('entulho1', 9.6, 30.7, { solid: [9, 30, 1, 1] }); P('entulho0', 13.1, 30.6); P('entulho0', 12.7, 29.2); P('entulho0', 8.6, 31.0);
  P('carrinho', 18.6, 29.6, { solid: [18, 29, 2, 1] });
  P('picks', 16.8, 30.3);
  // túnel principal com trilho e a encruzilhada
  P('escora', 23.6, 26.12); P('escora', 27.2, 26.12);
  P('carrinho', 25, 27.25, { solid: [24, 26, 2, 1] });
  ML(30.5, 24.3, 110);
  P('crate', 32.6, 24.6); put('drumB', T(33.3), T(28.8), { cast: false, solid: [33, 28, 1, 1] });
  // depósito
  P('shelf', 36.2, 23.08); P('crate', 35.6, 24.1); P('crate', 36.9, 24.3); put('drumR', T(37.3), T(26.4), { cast: false, solid: [37, 25, 1, 2] });
  INTER.push({ id: 'trapos', x: T(36.6), y: T(24.9), r: 30, label: 'Revirar a caixa' });
  // corredor do sul
  ML(32.6, 36.4, 95);
  // salão dos guardas: lado oeste iluminado (mesa e fogo), lado leste no escuro
  ML(27.4, 43.15, 160);
  P('sino', 25.6, 43.12);
  P('table', 27.1, 47.4, { solid: [26, 47, 2, 1] });
  P('cot', 25.7, 50.6, { solid: [25, 49, 1, 2] });
  put('firepit', T(28.4), T(50.3), { cast: false, light: { r: 90, c: 0xff8a3a, dy: 6, k: 'fogo' } });
  P('escora', 34.6, 43.12); P('crate', 35.5, 43.7, { solid: [35, 43, 1, 1] }); P('crate', 36.4, 44.5, { solid: [36, 44, 1, 1] });
  put('drumB', T(35.9), T(50.6), { cast: false, solid: [35, 50, 1, 1] }); P('pots', 26.6, 44.3);
  // saída para a boca
  ML(34.75, 54.5, 90);
  // corredor do oeste e túnel velho (escuros: a ronda traz a lanterna)
  P('escora', 18.4, 46.12); P('entulho0', 10.7, 49.6); P('bones', 9.6, 53.3); P('entulho1', 9.3, 40.7); P('picks', 11.1, 44.2);
}

// ---------- montagem ----------
export function buildWorld() {
  const R = new Rng(1234);
  // estrada velha: lugares no lugar certo em relação à curva
  const rAt = tx => roadY(T(tx)) / TS;

  // ---- Mina das Correntes: a montanha, os túneis cavados e a boca (aberta no meio) ----
  for (let ty = MINE.y0; ty <= MINE.y1; ty++) for (let tx = MINE.x0; tx <= MINE.x1; tx++) {
    const m = mineTile(tx, ty);
    if (m === 0) solid[ty * MW + tx] = 1; else if (m === 2) low[ty * MW + tx] = 1;
  }
  put('mine', T(34), T(62), { ay: 189, tall: true });
  setSolid(29, 57, DOORWAY.x0 - 29, 6); setSolid(DOORWAY.x1 + 1, 57, 38 - DOORWAY.x1, 6);
  buildMineInside();
  put('drumR', T(39.2), T(61.4), { solid: [39, 60, 1, 2] });
  put('crate', T(40.4), T(60.8));
  put('lamp', T(29.6), T(62.6), { light: { r: 90, c: 0xffb060, dy: 54, k: 'lampiao' } });
  // posto do guarda das Correntes, na trilha logo abaixo da mina (o guarda em si fica em main.js)
  put('firepit', T(47.2), T(80.4), { cast: false, light: { r: 80, c: 0xff8a3a, dy: 6, k: 'fogo' } });
  put('crate', T(48.4), T(79.3));
  put('drumB', T(49.4), T(80.6), { solid: [49, 79, 1, 2] });

  // ---- Posto 7 (o barraco do protótipo, a cobertura do posto e o ônibus) ----
  const bar = building(BUILDINGS[0]);
  put('ant', T(172.5), T(134.6), { ax: 116, ay: 246, solid: [171, 133, 4, 2] });
  const tw = put('tower', T(182), T(136), { ax: 38, ay: 296, solid: [181, 135, 2, 1] }); tw.blink = 1;
  LIGHTS.push({ x: T(182) + 1, y: T(136) - 292, r: 26, c: 0xff4b3a, k: 'vermelha' });
  put('drumB', T(156), T(135.2), { solid: [156, 134, 1, 2] }); put('drumR', T(156.6), T(135.9));
  put('tires', T(156), T(137.6), { solid: [156, 137, 1, 1] });
  put('sign', T(149), T(140.4), { solid: [149, 140, 1, 1] });
  const radio = put('crate', T(153.4), T(135.6), { cast: false }); radio.radio = 1; solid[135 * MW + 153] = 1;
  put('cot', T(151), T(137.4), { cast: false }); solid[136 * MW + 151] = 1;
  put('shelf', T(151.4), T(134.98), { cast: false });
  // cobertura com bombas
  for (const [x, y] of [[158.4, 140.8], [166, 140.8], [158.4, 137.6], [166, 137.6]]) put('pillar', T(x), T(y), { solid: [Math.floor(x), Math.floor(y) - 1, 1, 1] });
  put('pump', T(161), T(139.4), { solid: [160, 138, 1, 1] }); put('pump', T(163.6), T(139.4), { solid: [163, 138, 1, 1] });
  const can = addObj({ kind: 'roof', spr: 'canopy', x: T(162.4), y: T(141.2), left: T(158) - 8, top: T(136.9) - 88, fa: 1, cast: true });
  can.inRect = (px, py) => px > T(157.6) && px < T(167.4) && py > T(137) && py < T(141.6);
  ROOFS.push(can);
  put('bus', T(140), T(139.6), { solid: [137, 138, 6, 1] });
  put('tarpG', T(145.5), T(141.6), { solid: [145, 140, 2, 1] });
  put('crate', T(147.2), T(142.4)); put('drumY', T(143.8), T(141.8));
  put('lamp', T(157), T(142.6), { light: { r: 110, c: 0xffb060, dy: 54, k: 'lampiao' } });
  put('firepit', T(147), T(137.5), { cast: false, light: { r: 80, c: 0xff8a3a, dy: 6, k: 'fogo' } });
  put('truck', T(167), T(150.8), { ax: 70, ay: 82, solid: [165, 149, 4, 2] });
  put('ribs', T(158), T(157), { ax: 111, ay: 128, solid: [154, 156, 8, 1] });
  INTER.push({ id: 'radio', x: radio.x, y: radio.y, r: 34, label: 'Rádio' });

  // ---- Cisterna (cidade pequena de barro em volta do poço) ----
  for (const b of BUILDINGS.slice(1)) building(b);
  put('well', T(PLAZA.x), T(PLAZA.y), { solid: [PLAZA.x - 1, PLAZA.y - 1, 3, 2] });
  INTER.push({ id: 'poco', x: T(PLAZA.x), y: T(PLAZA.y) + 10, r: 48, label: 'Poço' });
  [[291, 174], [305, 174], [291, 182], [305, 182]].forEach(([x, y], i) => put('stall' + i, T(x), T(y), { solid: [x - 1, y - 1, 2, 1] }));
  for (const [x, y] of [[289, 172], [307, 172], [289, 184], [307, 184], [299, 166.4]]) put('lamp', T(x), T(y), { light: { r: 120, c: 0xffb060, dy: 54, k: 'lampiao' } });
  put('signC', T(300.5), T(160.4), { solid: [300, 160, 1, 1] });
  put('pots', T(282.6), T(171.2)); put('pots', T(312.4), T(176)); put('drumB', T(301), T(186.4)); put('crate', T(302.2), T(186.6));
  put('deadtree', T(312), T(180), { solid: [312, 179, 1, 1] });
  // móveis
  const F = (b, list) => { const B = BUILDINGS.find(q => q.id === b); for (const [s, dx, dy] of list) put(s, T(B.x0 + dx), T(B.y0 + dy), { cast: false }); };
  F('casaA', [['rugR', 2.5, 2.6], ['cot', 1.6, 3.2], ['pots', 4.4, 1.6], ['table', 3, 3.4]]);
  F('casaB', [['rugB', 2.4, 2.4], ['cot', 1.6, 2.4], ['shelf', 3.2, 1.0]]);
  F('casaC', [['rugR', 3, 3], ['table', 3.2, 3.6], ['pots', 1.6, 1.6], ['crate', 4.4, 4.2]]);
  F('pousada', [['cot', 1.6, 2.4], ['cot', 2.6, 2.4], ['cot', 3.6, 2.4], ['table', 5.4, 3.6], ['rugB', 4.6, 4.4], ['pots', 6.4, 1.6]]);
  F('casaE', [['rugB', 3, 2.6], ['cot', 1.6, 3.0], ['crate', 4.4, 1.6]]);
  F('clinica', [['cot', 1.6, 2.4], ['cot', 3.2, 2.4], ['shelf', 4.2, 1.0], ['table', 3, 3.6]]);

  // ---- Mirante da Caixa-d'Água ----
  put('wtower', T(MESA.x), T(MESA.y), { ax: 65, ay: 248, solid: [MESA.x - 2, MESA.y - 1, 4, 1] });
  INTER.push({ id: 'mirante', x: T(MESA.x), y: T(MESA.y) + 14, r: 44, label: 'Subir no mirante' });
  for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283, r = MESA.r + 1.5; const x = MESA.x + Math.cos(a) * r, y = MESA.y + Math.sin(a) * r * .8; if (Math.sin(a) > .6 && Math.abs(Math.cos(a)) < .4) continue; put(i % 3 ? 'rockM' + (i % 3) : 'rockL0', T(x), T(y), { solid: [Math.floor(x) - 1, Math.floor(y), 2, 1] }); }

  // ---- ruínas espalhadas (gigantes caídos de uma civilização antiga) ----
  const RU = [
    ['ant', 110, 95, 116, 246, [109, 94, 4, 2]], ['ant', 252, 122, 116, 246, [251, 121, 4, 2]], ['ant', 320, 62, 116, 246, [319, 61, 4, 2]],
    ['tower', 90, 172, 38, 296, [89, 171, 2, 1]], ['tower', 200, 58, 38, 296, [199, 57, 2, 1]], ['tower', 342, 124, 38, 296, [341, 123, 2, 1]],
    ['truck2', 122, 176, 70, 82, [120, 175, 4, 2]], ['truck', 262, 141, 70, 82, [260, 140, 4, 2]], ['truck2', 72, 122, 70, 82, [70, 121, 4, 2]],
    ['ribs', 212, 222, 111, 128, [208, 221, 8, 1]], ['ribs', 332, 232, 111, 128, [328, 231, 8, 1]], ['ribs', 165, 196, 111, 128, [161, 195, 8, 1]],
    ['slab0', 62, 92], ['slab1', 140, 62], ['slab0', 240, 202], ['slab1', 302, 112], ['slab0', 82, 232], ['slab1', 352, 212], ['slab0', 186, 104], ['slab1', 120, 250],
  ];
  for (const [s, x, y, ax, ay, so] of RU) {
    const o = { solid: so || [x - 1, y - 1, 3, 1] }; if (ax) { o.ax = ax; o.ay = ay; }
    put(s, T(x), T(y), o);
    if (s === 'tower') LIGHTS.push({ x: T(x) + 1, y: T(y) - 292, r: 22, c: 0xff4b3a, k: 'vermelha' });
  }

  // ---- montes de sucata perto das ruínas (dá para catar uma vez por dia) ----
  JUNK.forEach(([x, y], n) => {
    put('junk', T(x), T(y), { solid: [Math.floor(x), Math.floor(y) - 1, 1, 1] });
    INTER.push({ id: 'sucata', n, x: T(x), y: T(y) + 8, r: 42, label: 'Catar sucata' });
  });

  // ---- barreira da Ferrugem: fecha a estrada no leste ----
  for (let i = -3; i <= 3; i++) {
    const y = rAt(BARRIER_X) + i * 3.2, x = BARRIER_X + (i & 1) * .6;
    put('barricade', T(x), T(y), { solid: [Math.floor(x) - 3, Math.floor(y) - 1, 7, 1] });
  }
  put('firepit', T(BARRIER_X + 4), T(rAt(BARRIER_X) + 1), { cast: false, light: { r: 90, c: 0xff6a2a, dy: 6, k: 'fogo' } });

  // ---- espalhados: capim seco, pedras, ossos, tambores ----
  for (let ty = 2; ty < MH - 2; ty++) for (let tx = 2; tx < MW - 2; tx++) {
    if (solid[ty * MW + tx] || inMineBlock(tx, ty) || (tx >= 7 && tx <= 14 && ty >= 57 && ty <= 62) || (tx >= 31 && tx <= 36 && ty >= 57 && ty <= 64)) continue;
    const px = T(tx) + 16, py = T(ty) + 16, k = kindAt(px, py), h = hash(tx * 7 + 3, ty * 13 + 1);
    if (k === K.ASF || k === K.CONC || k === K.PISO || k === K.TERRA) continue;
    const pT = k === K.AREIA ? .05 : k === K.CASC ? .07 : k === K.ROCHA ? .025 : .008;
    if (h < pT) { const t = { kind: 'tuft', x: px + R.r(-12, 12), y: py + R.r(-12, 12), v: R.i(0, 2), bend: 0, cut: 0, cast: false }; TUFTS.push(t); addObj(t); continue; }
    const h2 = hash(tx * 5 + 11, ty * 3 + 7);
    if (k === K.ROCHA) {
      if (h2 < .012) put('rockL' + R.i(0, 1), px, py + 8, { solid: [tx - 1, ty, 3, 1] });
      else if (h2 < .05) put('rockM' + R.i(0, 2), px, py + 6, { solid: [tx, ty, 1, 1] });
      else if (h2 < .09) put('rockS' + R.i(0, 2), px, py + 4, { cast: false });
    } else if (h2 < .0035) put('rockS' + R.i(0, 2), px, py + 4, { cast: false });
    else if (h2 < .0055) put('rockM' + R.i(0, 2), px, py + 6, { solid: [tx, ty, 1, 1] });
    else if (h2 < .0062) put('bones', px, py + 2, { cast: false });
    else if (h2 < .0065 && k !== K.SAL) put('deadtree', px, py + 8, { solid: [tx, ty, 1, 1] });
  }
  // bolas de feno e besourinhos ficam em ambiente.js
  return { start: START };
}

// colisão: pontos do pé contra a grade. lowOk: está agachado (passa pela fresta baixa)
export function blocked(x, y, r = 6, lowOk = false) {
  for (const [a, b] of [[-r, 0], [r, 0], [0, -3], [0, 3]]) {
    const tx = Math.floor((x + a) / TS), ty = Math.floor((y + b) / TS);
    if (isSolidT(tx, ty)) return true;
    if (!lowOk && low[ty * MW + tx]) return true;
  }
  return false;
}
export const isLowT = (tx, ty) => tx >= 0 && ty >= 0 && tx < MW && ty < MH && low[ty * MW + tx] === 1;
// linha de visão: a rocha esconde, a fresta baixa não
export function losClear(x0, y0, x1, y1) {
  const d = hyp(x1 - x0, y1 - y0), n = Math.ceil(d / 8);
  for (let i = 1; i < n; i++) { const t = i / n; if (isSolidT(Math.floor((x0 + (x1 - x0) * t) / TS), Math.floor((y0 + (y1 - y0) * t) / TS))) return false; }
  return true;
}
// dá para andar em linha reta (com a largura do corpo)?
export function walkClear(x0, y0, x1, y1, r = 7) {
  const d = hyp(x1 - x0, y1 - y0), n = Math.ceil(d / 6);
  for (let i = 1; i <= n; i++) { const t = i / n; if (blocked(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r)) return false; }
  return true;
}
// caminho pela grade (busca em largura numa janela em volta dos dois pontos); devolve pontos em pixels ou null
export function findPath(x0, y0, x1, y1, maxNodes = 7000) {
  const sx = Math.floor(x0 / TS), sy = Math.floor(y0 / TS), ex = Math.floor(x1 / TS), ey = Math.floor(y1 / TS);
  const bx0 = Math.max(0, Math.min(sx, ex) - 14), by0 = Math.max(0, Math.min(sy, ey) - 14), bx1 = Math.min(MW - 1, Math.max(sx, ex) + 14), by1 = Math.min(MH - 1, Math.max(sy, ey) + 14);
  const bw = bx1 - bx0 + 1, bh = by1 - by0 + 1, prev = new Int32Array(bw * bh).fill(-1);
  const free = (tx, ty) => tx >= bx0 && ty >= by0 && tx <= bx1 && ty <= by1 && !isSolidT(tx, ty) && !isLowT(tx, ty);
  if (!free(ex, ey)) return null;
  const q = [(sy - by0) * bw + sx - bx0]; prev[q[0]] = q[0];
  let found = false, n = 0;
  for (let h = 0; h < q.length && n < maxNodes; h++, n++) {
    const i = q[h], tx = i % bw + bx0, ty = (i / bw | 0) + by0;
    if (tx === ex && ty === ey) { found = true; break; }
    for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const nx = tx + a, ny = ty + b; if (!free(nx, ny)) continue;
      const j = (ny - by0) * bw + nx - bx0; if (prev[j] >= 0) continue; prev[j] = i; q.push(j);
    }
  }
  if (!found) return null;
  const pts = []; let i = (ey - by0) * bw + ex - bx0;
  while (prev[i] !== i) { pts.push([(i % bw + bx0) * TS + 16, ((i / bw | 0) + by0) * TS + 16]); i = prev[i]; }
  pts.reverse(); if (pts.length) pts[pts.length - 1] = [x1, y1]; else pts.push([x1, y1]);
  // puxa a corda: pula pontos quando dá para ir reto
  const out = []; let cx = x0, cy = y0, k = 0;
  while (k < pts.length) { let far = k; for (let j = pts.length - 1; j > k; j--) if (walkClear(cx, cy, pts[j][0], pts[j][1])) { far = j; break; } out.push(pts[far]); cx = pts[far][0]; cy = pts[far][1]; k = far + 1; }
  return out;
}
// limite do mapa da Fase 1, com o motivo
export const LIMIT = { x0: T(5), x1: T(BARRIER_X + 2), y0: T(5), y1: T(MH - 6) };
export function limitReason(x, y) {
  if (x <= LIMIT.x0 + 1) return 'A encosta fica íngreme demais. Lá em cima, as Correntes vigiam.';
  if (x >= LIMIT.x1 - 1) return 'Cercas e fumaça da Ferrugem. Não dá para passar por aqui.';
  if (y <= LIMIT.y0 + 1) return 'O sal segue branco até onde a vista alcança. Sem água, ninguém volta de lá.';
  if (y >= LIMIT.y1 - 1) return 'A tempestade de areia come o horizonte. Hoje não.';
  return null;
}
export function nearInter(x, y) {
  let best = null, bd = 1e9;
  for (const it of INTER) { if (it.off) continue; const d = hyp(x - it.x, y - it.y); if (d < it.r && d < bd) { bd = d; best = it; } }
  return best;
}
