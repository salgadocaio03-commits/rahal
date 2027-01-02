// Rahal, mini jogo: o que as cinco regiões vivas têm do lado de fora (26/12/2026): onde fica cada peça e cada porta, e as passarelas
// de Beira-Funda, em cima do lago. Não importa terras.js, porque é terras.js que chama isto (no fim da lista: a ordem não muda).
import { leva } from './regioes.js?v=94';
const em = (x, y) => { const [a, b] = leva(x, y); return { x: a, y: b }; };
export const LAG = em(5500, 44500), ENG = em(9500, 49500), SERR = em(11800, 42600), QUEI = em(87500, 16500), FERV = em(69500, 13800), PORTO = em(46000, 60200), DEB = em(34000, 53200), ALM = em(28000, 60500), MOST = em(76000, 36000), MAQ = em(83500, 45000);
export const FEIRA = em(72300, 56900), ENTERRADA = em(68300, 59000);
const LRX = 900, LRY = 480;

// ---------- as passarelas (x, y, largura, altura, contados do meio do lago) ----------
export const PRANCHAS = [[-620, -62, 1240, 124], [-62, 40, 94, 540]];
const naPr = (dx, dy, f = 0) => PRANCHAS.some(([x, y, w, h]) => dx >= x - f && dx <= x + w + f && dy >= y - f && dy <= y + h + f);
export const naPrancha = (x, y) => Math.abs(x - LAG.x) < 700 && Math.abs(y - LAG.y) < 700 && naPr(x - LAG.x, y - LAG.y);
export function doLago(p) {   // o lago é fundo: em cima da tábua anda, do lado dela escorrega para a tábua, no resto volta para a beira
  const dx = p.x - LAG.x, dy = p.y - LAG.y, d = Math.hypot(dx / LRX, dy / LRY); if (d >= 1 || d < 0.001 || naPr(dx, dy)) return;
  if (naPr(dx, dy, 46)) { let m = null, md = 1e9; for (const [x, y, w, h] of PRANCHAS) { const a = Math.max(x, Math.min(x + w, dx)), b = Math.max(y, Math.min(y + h, dy)), q = Math.hypot(a - dx, b - dy); if (q < md) { md = q; m = [a, b]; } } p.x = LAG.x + m[0]; p.y = LAG.y + m[1]; return; }
  p.x = LAG.x + dx / d; p.y = LAG.y + dy / d;
}
// quem está de um lado da água e quer ir para o outro: o ponto da passarela por onde tem de passar (ou nada)
export function peloPier(ax, ay, bx, by) {
  if (Math.abs(ax - LAG.x) > 2600 || Math.abs(ay - LAG.y) > 2200) return null; const a = naPrancha(ax, ay), b = naPrancha(bx, by); if (!a && !b) return null; const dx = ax - LAG.x, dy = ay - LAG.y, by0 = by - LAG.y, X = LAG.x - 15;
  if (a && b) return dy > 70 && by0 < 70 ? (Math.abs(bx - X) > 60 ? { x: X, y: LAG.y + 40 } : null) : dy < 70 && by0 > 70 && Math.abs(dx + 15) > 34 ? { x: X, y: LAG.y + 30 } : null;
  if (a) return dy < 70 && Math.abs(dx + 15) > 34 ? { x: X, y: LAG.y + 30 } : dy < 540 ? { x: X, y: LAG.y + 574 } : null;
  if (Math.abs(dx + 15) < 40 && dy > 440) return { x: X, y: LAG.y + 20 };
  if (Math.hypot(dx / LRX, dy / LRY) < 1.4 && dy < 380) return { x: LAG.x + (dx > 0 ? 1 : -1) * 1010, y: LAG.y + (dy < 0 ? 40 : 470) };
  return { x: X, y: LAG.y + 580 };
}
export function pintaPranchas(g, x0, y0, CH) {
  const h0 = (a, b) => { const q = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return q - Math.floor(q); };
  for (const [px, py, w, h] of [PRANCHAS[1], PRANCHAS[0]]) {
    const x = LAG.x + px - x0, y = LAG.y + py - y0; if (x > CH || y > CH || x + w < 0 || y + h + 20 < 0) continue; const pe = h > w;
    g.fillStyle = 'rgba(10,34,40,.45)'; g.fillRect(x + 6, y + 14, w, h); g.fillStyle = '#2e2212'; g.fillRect(x - 2, y - 2, w + 4, h + 8);
    for (let k = 0; k < (pe ? h : w); k += 16) { const r = h0(k, px); g.fillStyle = r < 0.3 ? '#8a6a40' : r < 0.65 ? '#7a5c36' : r < 0.92 ? '#94744a' : '#6a4e2c'; const o = Math.round((r - 0.5) * 5); if (pe) { g.fillRect(x + o, y + k, w, 14); g.fillStyle = '#4a3620'; g.fillRect(x + o, y + k + 12, w, 2); } else { g.fillRect(x + k, y + o, 14, h); g.fillStyle = '#4a3620'; g.fillRect(x + k + 12, y + o, 2, h); } g.fillStyle = '#c8b48a'; if (r > 0.5) pe ? (g.fillRect(x + 8, y + k + 5, 2, 2), g.fillRect(x + w - 10, y + k + 5, 2, 2)) : (g.fillRect(x + k + 6, y + 8, 2, 2), g.fillRect(x + k + 6, y + h - 12, 2, 2)); }
    g.fillStyle = '#5a4426'; for (let k = 20; k < (pe ? h : w); k += 150) for (const s of [0, 1]) pe ? (g.fillRect(x + (s ? w - 5 : -5), y + k, 10, 16), g.fillRect(x + (s ? w - 7 : -7), y + k - 4, 14, 5)) : s && g.fillRect(x + k, y + h - 2, 10, 16);
  }
}

// ---------- as peças ----------
// o que barra o passo em cada uma
export const CX_FORA = {
  palafita: [[-150, -96, 300, 118]], canoa: [], mesa_remedio: [[-100, -40, 200, 58]], cama_hospital: [[-90, -44, 180, 58]], casa_cinza: [[-142, -70, 284, 94], [70, 20, 90, 54]], forno_vila: [[-72, -60, 146, 84], [-190, -34, 110, 50]], ima: [[-160, -18, 52, 40], [90, -18, 66, 46]],
  porao_casco: [[-258, -84, 516, 104], [-170, 14, 74, 48], [64, 14, 146, 46]], guindaste: [[-78, -46, 160, 66], [-110, 4, 60, 26]], casco_navio: [[-215, -44, 430, 60]], cano: [[-200, -26, 400, 36]], lastro: [[-52, -30, 104, 44]], barraca_feira: [[-128, -50, 256, 62]], poste_lanterna: [[-16, -12, 32, 22]],
  casa_monge: [[-146, -76, 292, 98]], antena: [[-58, -30, 116, 48]], radio_vigilia: [[-58, -30, 116, 42]], porta_maquina: [[-190, -80, 380, 98]], gerador: [[-110, -52, 220, 74]],
};
// onde se pisa para bater na porta, contado do pé da peça
const VAO = { palafita: [-2, 80], casa_cinza: [-19, 58], porao_casco: [-20, 86], casa_monge: [0, 58], porta_maquina: [-18, 56], casa_chapa: [67, 92], predio_engolido: [0, 110] };
const PORTAS = {   // sala: [de onde, dx, dy, peça]
  piabaV: [LAG, -400, -132, 'palafita'], cumbucaV: [LAG, 0, -132, 'palafita'], canicoV: [LAG, 400, -132, 'palafita'],
  olindaC: [QUEI, -420, -120, 'casa_cinza'], beneditoC: [QUEI, 40, -240, 'casa_cinza'], zitaC: [QUEI, 460, -60, 'casa_cinza'],
  poraoB: [PORTO, -820, 230, 'porao_casco'], estopaB: [PORTO, 640, -200, 'casa_chapa'], diqueB: [DEB, -700, -300, 'casa_chapa'],
  vigiliaT: [MOST, -1240, -30, 'casa_monge'], vidroT: [MOST, 760, -260, 'casa_monge'], celasT: [MOST, 780, 330, 'casa_monge'],
  maquinasT: [MAQ, 0, 620, 'porta_maquina'],
};
export const porta = id => { const [L, dx, dy, peca] = PORTAS[id], [a, b] = VAO[peca]; return { x: L.x + dx + a, y: L.y + dy + b }; };
export const ALCAPAO = { x: FERV.x + 190, y: FERV.y + 30 }, ESCOTILHA = { x: ALM.x - 130, y: ALM.y + 130 }, HOSPITAL = { x: ENG.x + 940, y: ENG.y + 250 };
// o contorno da mata perto da serraria: recua e volta, uma árvore por vez (a ordem não muda)
export const MATA = Array.from({ length: 14 }, (_, i) => { const a = -2.75 + i * 0.42, k = 760 + (i * 137) % 260; return { x: Math.round(SERR.x + Math.cos(a) * k), y: Math.round(SERR.y + 120 + Math.sin(a) * k * 0.62) }; });
export const HORTA = [[-330, 260], [-120, 330], [110, 300], [330, 340], [520, 240]];
export const LANTERNAS = [[-520, -60], [-250, -250], [230, -260], [540, -40], [-380, 260], [400, 270]], BANCAS = [[-430, 60, 'alvina'], [0, -210, 'troca'], [430, 60, 'prato']];

export function pecasDeFora({ p, l, tira }) {
  const ponto = (usa, o, dx, dy, alcance = 100, ex = {}) => l.push({ tipo: 'ponto', x: Math.round(o.x + dx), y: Math.round(o.y + dy), usa, alcance, ...ex });
  const entrar = casa => { const q = porta(casa); l.push({ tipo: 'ponto', ...q, usa: 'entrar', casa, alcance: 95, rgi: casa }); };
  const casa = (id, ex) => { const [L, dx, dy, peca] = PORTAS[id]; tira(L.x + dx, L.y + dy, 330, 240); p(peca, L.x + dx, L.y + dy, ex); entrar(id); };
  // o Verde: Beira-Funda
  const muda = (x, y, dx, dy) => { const c = l.find(c => c.nome === 'barco' && Math.hypot(c.x - x, c.y - y) < 60); if (c) { c.x += dx; c.y += dy; } };   // dois barcos antigos: um fechava a passarela, o outro ficava embaixo da tenda
  muda(LAG.x + 90, LAG.y + 610, 330, 60); muda(PORTO.x + 40, PORTO.y + 160, -330, -10);
  tira(LAG.x - 15, LAG.y + 620, 260, 150); tira(LAG.x - 620, LAG.y + 760, 480, 230);
  for (const id of ['piabaV', 'cumbucaV', 'canicoV']) casa(id);
  for (const [dx, dy] of [[-250, 150], [250, 170], [-420, 210]]) p('canoa', LAG.x + dx, LAG.y + dy);
  for (const [dx, dy] of [[-604, -40], [604, -40], [-46, 90], [-330, 92], [270, 92], [84, 600]]) p('lampiao', LAG.x + dx, LAG.y + dy, { luz: true });
  p('barril', LAG.x - 230, LAG.y - 46); p('caixote', LAG.x + 226, LAG.y - 44); p('curral', LAG.x - 620, LAG.y + 780, { ordem: LAG.y + 780 - 56 }); ponto('lago', LAG, -500, 60, 110, { fundo: true }); ponto('lago', LAG, 480, 60, 110, { fundo: true }); ponto('canoaV', LAG, -200, 50, 90);
  MATA.forEach((q, i) => { tira(q.x, q.y, 60, 50); p('toco', q.x, q.y, { rgi: 'verdetoco', i, usa: 'tocoV', alcance: 90 }); p('arvore2', q.x, q.y - 4, { rgi: 'verdemata', i, usa: null }); });
  for (const [i, dx] of [[0, -560], [1, -190], [2, 190], [3, 560]]) p('estaca_azul', SERR.x + dx, SERR.y + 560 - Math.abs(dx) * 0.2, { rgi: 'verdelimite', i });
  { const m = l.find(c => c.nome === 'mesa_serra'); if (m) ponto('serraQ', m, 0, 40, 130); }
  p('predio_engolido', HOSPITAL.x, HOSPITAL.y - 110, {}); entrarEm(l, 'hospitalV', HOSPITAL);
  // as Cinzas: a vila que se levanta
  const queimadas = l.filter(c => c.nome === 'casa_queimada' && Math.hypot(c.x - QUEI.x, c.y - QUEI.y) < 700);
  [['olindaC', -420, -120], ['beneditoC', 40, -240], ['zitaC', 460, -60], [null, -180, 220], [null, 330, 280]].forEach(([id, dx, dy], i) => {
    const x = QUEI.x + dx, y = QUEI.y + dy, velha = queimadas.find(c => Math.hypot(c.x - x, c.y - y) < 60); if (velha) Object.assign(velha, { rgi: 'cinzaruina', i }); p('casa_cinza', x, y, { rgi: 'cinzacasa', i }); if (id) entrar(id);
  });
  tira(QUEI.x + 840, QUEI.y + 190, 300, 200); p('forno_vila', QUEI.x + 840, QUEI.y + 190); ponto('bocaC', QUEI, 842, 232, 85); ponto('foleC', QUEI, 690, 224, 85); p('ruina_sino', QUEI.x - 830, QUEI.y + 80, { usa: 'sinoC', alcance: 120 }); p('lampiao', QUEI.x - 200, QUEI.y - 60, { luz: true }); p('lampiao', QUEI.x + 660, QUEI.y + 240, { luz: true });
  entrarEm(l, 'imaC', ALCAPAO);
  // a Baía Seca: o desmanche, a taverna e o cano
  casa('poraoB'); entrar('estopaB'); casa('diqueB');
  tira(PORTO.x - 300, PORTO.y + 700, 560, 240); p('casco_navio', PORTO.x - 300, PORTO.y + 700); for (const [i, dx] of [[0, -150], [1, 0], [2, 150]]) ponto('chapaB', PORTO, -300 + dx, 742, 80, { i, rgi: 'baiachapa' });
  tira(PORTO.x + 240, PORTO.y + 640, 260, 180); p('guindaste', PORTO.x + 240, PORTO.y + 640); tira(PORTO.x + 860, PORTO.y + 330, 420, 240); p('curral', PORTO.x + 860, PORTO.y + 330, { ordem: PORTO.y + 330 - 56 }); p('lampiao', PORTO.x - 560, PORTO.y + 340, { luz: true });
  tira(DEB.x - 180, DEB.y - 430, 260, 100); p('cano', DEB.x - 180, DEB.y - 430, { usa: 'canoB', alcance: 170 }); HORTA.forEach(([dx, dy], i) => p('canteiro', DEB.x + dx, DEB.y + dy, { rgi: 'baiahorta', i, usa: 'hortaB', alcance: 90 })); ponto('baldeB', DEB, 660, -330, 110);
  entrarEm(l, 'almiranteB', ESCOTILHA);
  // o Mar de Dunas: a feira só existe em duas noites cheias, e a carroça grande, quando o vento quer
  tira(FEIRA.x, FEIRA.y, 760, 420); BANCAS.forEach(([dx, dy, quem], i) => p('barraca_feira', FEIRA.x + dx, FEIRA.y + dy, { rgi: 'dunafeira', i, quem })); LANTERNAS.forEach(([dx, dy], i) => p('poste_lanterna', FEIRA.x + dx, FEIRA.y + dy, { rgi: 'dunafeira', i: 10 + i })); p('fogueira', FEIRA.x, FEIRA.y + 130, { rgi: 'dunafeira', i: 20 });
  p('carroca_enterrada', ENTERRADA.x, ENTERRADA.y, { rgi: 'dunagrande', i: 0, usa: 'enterradaD', alcance: 130 });
  // a Tempestade: a casa do rádio, o vidro, as celas, a antena e a porta das máquinas
  for (const id of ['vigiliaT', 'vidroT', 'celasT']) casa(id);
  tira(MOST.x - 480, MOST.y + 560, 200, 140); p('antena', MOST.x - 480, MOST.y + 560, { rgi: 'tempantena', i: 0, usa: 'antenaT', alcance: 130 }); tira(MOST.x - 960, MOST.y + 420, 420, 240); p('curral', MOST.x - 960, MOST.y + 420, { ordem: MOST.y + 420 - 56 }); p('lampiao', MOST.x - 560, MOST.y - 60, { luz: true }); p('lampiao', MOST.x + 520, MOST.y + 60, { luz: true });
  casa('maquinasT');
}
function entrarEm(l, casa, q) { l.push({ tipo: 'ponto', x: q.x, y: q.y, usa: 'entrar', casa, alcance: 110, rgi: casa }); }
// o que se colhe em volta de Beira-Funda: [o quê, x, y] (a ordem não muda: o save guarda por ela)
export const PLANTAS = [['florNoite', LAG.x - 1090, LAG.y - 210], ['florNoite', LAG.x + 1060, LAG.y + 160], ['florNoite', LAG.x + 260, LAG.y + 690], ['florNoite', LAG.x - 420, LAG.y - 640], ['raizFunda', LAG.x - 1240, LAG.y + 330], ['raizFunda', LAG.x + 1180, LAG.y - 330], ['raizFunda', LAG.x + 720, LAG.y + 610], ['raizFunda', LAG.x + 380, LAG.y - 690],
  ['lodoAzul', LAG.x - 760, LAG.y + 330], ['lodoAzul', LAG.x + 800, LAG.y - 260], ['lodoAzul', ENG.x + 330, ENG.y + 80], ['lodoAzul', ENG.x - 500, ENG.y + 20], ['florNoite', ENG.x + 1080, ENG.y + 420], ['raizFunda', ENG.x + 700, ENG.y + 480]];
// 29/12/2026: os quatro lugares fechados (solo.js). pt: onde se para, contado da peça; a sala tem o mesmo nome
export const COFRES_SOLO = { can: { ...em(52200, 31300), casa: 'cofreCan', pt: [0, 60] }, sal: { ...em(53800, 17800), casa: 'cofreSal', pt: [-18, 60] }, cin: { ...em(72600, 17600), casa: 'cofreCin', pt: [40, 26] }, ver: { ...em(5200, 53200), casa: 'cofreVer', pt: [0, 70] } };
// 01/01/2027: onde ficam os cinco moradores de braço ou perna mecânica (mecanicos.js)
export const ONDE_MEC = { custodia: { x: 17092, y: 9000 }, legua: { x: 19110, y: 19110 }, zulmira: { x: 178150, y: 15080 }, heloisa: { x: 53140, y: 85377 }, issk: { x: 62650, y: 91740 } };
export function pecasDoSolo({ p, l, tira }) {
  const poe = (k, peca, ex = {}) => { const o = COFRES_SOLO[k]; tira(o.x, o.y, 330, 260); p(peca, o.x, o.y, ex); l.push({ tipo: 'ponto', x: o.x + o.pt[0], y: o.y + o.pt[1], usa: 'cofreS', sala: k, alcance: 125, rgi: 'solo' }); return o; };
  let o = poe('can', 'poco_seco'); p('carroca_quebrada', o.x + 260, o.y - 60);
  o = poe('sal', 'porta_maquina'); p('caixote', o.x + 250, o.y + 30);
  o = poe('cin', 'muro_rombo'); p('vagoneta', o.x + 270, o.y + 50); p('barricada', o.x - 260, o.y + 40);
  o = COFRES_SOLO.ver; tira(o.x, o.y, 380, 300); p('poca', o.x, o.y + 10, { chao: true, raio: 0 }); o = poe('ver', 'ruina_escada', { caixas: [[-122, -14, 238, 28]] }); p('coluna_hera', o.x - 300, o.y - 60); p('coluna_hera', o.x + 300, o.y - 40);
}
// 02/01/2027: a placa de cada ofício [desenho, x, y] (os desenhos em mundo.js, SIMB). Sem colisão, para não tapar o caminho de ninguém; placa nova vai no fim
export const PLACAS_OFICIO = [['comida', 2330, 1500], ['bigorna', 11340, 1700], ['comida', 24420, 8400], ['fardo', 19280, 18460], ['corda', 54150, 51340], ['bigorna', 178140, 14860], ['panela', 177560, 24860], ['roda', 159660, 21950], ['ancora', 62710, 92030], ['peixe', 6950, 75600],
  ['cura', 54130, 86160], ['quadro', 52100, 86160], ['agua', 54200, 85430], ['bar', 55106, 51674], ['tesoura', 16668, 9262], ['tesoura', 53778, 52002], ['tesoura', 50388, 85342]];
export function pecasDeOficio({ p }) { for (const [t, x, y] of PLACAS_OFICIO) p('placa_' + t, x, y);
  p('canteiro', 1580, 1650); p('canteiro', 1580, 1760); p('pedra_grande', 9712, 1040); }   // a horta da Iaiá e a pedra do Tito (cenas.js)
// 31/12/2026: a cadeira e o espelho de cada barbeiro (pessoal.js)
export const BARBEARIAS = { navalha: { x: 16750, y: 9250 }, tesoura: { x: 53860, y: 51990 }, lixa: { x: DEB.x - 30, y: DEB.y + 630 } };
export function pecasDosBarbeiros({ p, tira }) { for (const k in BARBEARIAS) { const o = BARBEARIAS[k]; tira(o.x + 30, o.y, 200, 130); p('cadeira_barbeiro', o.x + 96, o.y - 6); } }
export function pecasDeColher({ l, tira }) { PLANTAS.forEach(([k, x, y], i) => { tira(x, y, 50, 40); l.push({ tipo: 'ponto', x: Math.round(x), y: Math.round(y), usa: 'colheV', alcance: 85, rgi: 'verdeplanta', i }); }); }
