// Rahal, mini jogo: as salas das regiões vivas (26/12/2026): a lista de casas e lugares grandes por dentro, e a pintura delas.
// Ficam na caixa VILAS (vilas.js), da coluna 66000 para a direita. Sala nova: mais de 1700 px da vizinha na horizontal e 1100 na
// vertical. Cada linha traz a própria pintura (estilo) e a própria mobília: regiões novas não precisam mexer em mundo.js.
const hash = (a, b) => { const q = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return q - Math.floor(q); };

// parede, manchas da parede, viga, rodapé, chão, junta do chão, forma do chão
export const ESTILOS = {
  palafita: { pa: '#7a6a44', pb: '#92804f', viga: '#4a3a20', rod: '#3a2e1a', ch: '#7e6238', cb: '#8e7044', ju: '#523e22', piso: 'tabua', varas: true },
  tijolo: { pa: '#6a4640', pb: '#7e5850', viga: '#3a2624', rod: '#2c1c1c', ch: '#5e4a44', cb: '#6c5750', ju: '#3e2e2c', piso: 'laje', fuligem: true },
  casco: { pa: '#4e6068', pb: '#5e727a', viga: '#7a4a30', rod: '#2a343a', ch: '#6a5a44', cb: '#786850', ju: '#443828', piso: 'tabua', rebites: true },
  chapa: { pa: '#5e5650', pb: '#74685e', viga: '#8a4e2e', rod: '#2c2624', ch: '#57504c', cb: '#635b56', ju: '#38322f', piso: 'chapa', rebites: true },
  monge: { pa: '#5e5a6e', pb: '#6e6a80', viga: '#3e3a4c', rod: '#2e2a3a', ch: '#6a6474', cb: '#787284', ju: '#464152', piso: 'laje', cobre: true },
  hospital: { pa: '#a8b0a0', pb: '#94a090', viga: '#5e6e58', rod: '#46543e', ch: '#8a9488', cb: '#98a294', ju: '#66705f', piso: 'ladrilho', hera: true, azulejo: '#7ea498' },
  duna: { pa: '#7a5230', pb: '#8e643c', viga: '#4a2e1a', rod: '#38220f', ch: '#8a6038', cb: '#9a6e42', ju: '#5a3c22', piso: 'tabua', areia: true },
};
export function pintaSala(g, C, x0 = -1e9, y0 = -1e9, CH = 2e9) {
  const T = ESTILOS[C.estilo], S = C.salas || [C.sala], ve = (x, y, w, h) => x < x0 + CH && x + w > x0 && y < y0 + CH && y + h > y0, R = (cor, x, y, w, h) => { if (ve(x, y, w, h)) { g.fillStyle = cor; g.fillRect(x, y, w, h); } };
  const l = S.map(([x, y, w, h]) => ({ x: x - 34, y, w: w + 68, h: h + 46 }));
  for (const s of l) R('#0c0a0c', s.x - 14, s.y - 176, s.w + 28, s.h + 194);
  for (const { x, y, w } of l) {   // a parede do fundo de cada pedaço
    if (!ve(x, y - 162, w, 164)) continue; const Y = y - 162;
    R(T.pa, x, Y, w, 162); for (let i = 0; i < w / 16; i++) R(T.pb, x + hash(i, x) * (w - 26), Y + 8 + hash(y, i) * 134, 12 + (i % 4) * 7, 4);
    if (T.varas) for (let vx = x; vx < x + w; vx += 14) R(hash(vx, 2) < 0.5 ? '#6a5a38' : '#867448', vx, Y, 2, 150);
    if (T.azulejo) for (let j = 0; j < 4; j++) for (let vx = x; vx < x + w - 10; vx += 22) { const r = hash(vx, j + y); if (r > 0.13) R(r > 0.8 ? '#8fb4a6' : T.azulejo, vx + 1, Y + 74 + j * 20, 20, 18); }
    if (C.estilo === 'tijolo') for (let j = 0; j < 9; j++) for (let vx = x + (j % 2) * 18; vx < x + w - 34; vx += 36) if (hash(vx, j) < 0.34) R('#855c52', vx, Y + 6 + j * 16, 33, 13);
    if (T.fuligem) for (let i = 0; i < w / 60; i++) { const fx = x + hash(i, y) * (w - 70); R('rgba(20,12,14,.3)', fx, Y, 60, 60 + hash(i, 3) * 60); R('rgba(20,12,14,.25)', fx + 14, Y, 30, 110 + hash(i, 4) * 30); }
    for (let vx = x; vx < x + w - 8; vx += 156) { R(T.viga, vx, Y, 13, 162); if (T.rebites) for (let j = 0; j < 7; j++) R('#c8b49a', vx + 5, Y + 12 + j * 22, 3, 3); }
    if (T.cobre) { R('#a8663c', x, Y + 62, w, 4); R('#e0a070', x, Y + 62, w, 1); }
    R(T.rod, x, Y, w, 11); R(T.rod, x, Y + 144, w, 18); R(T.viga, x, Y + 144, w, 5);
    if (T.hera) for (let i = 0; i < w / 90; i++) { const fx = x + hash(i, 7) * (w - 30), n = 5 + hash(i, 8) * 13 | 0; for (let k = 0; k < n; k++) R(k % 3 ? '#4e7a3a' : '#6c9a48', fx + Math.sin(k * 1.3 + i) * 7, Y + 6 + k * 9, 11, 7); }
  }
  for (const { x, y, w, h } of l) {   // o chão, por cima: é ele que abre a passagem entre um pedaço e outro
    if (!ve(x, y, w, h)) continue; R(T.ch, x, y, w, h);
    if (T.piso === 'tabua') for (let ty = Math.ceil(y / 20) * 20; ty < y + h; ty += 20) { for (let tx = x + hash(ty, 1) * 90 - 90; tx < x + w; tx += 200) if (hash(tx | 0, ty) < 0.4) R(T.cb, Math.max(x, tx), ty, Math.min(198, x + w - Math.max(x, tx)), 20); R(T.ju, x, ty, w, 2); for (let tx = x + ((ty / 20) % 3) * 66 + 20; tx < x + w; tx += 200) R(T.ju, tx, ty, 2, 20); }
    else { const pw = T.piso === 'ladrilho' ? 30 : T.piso === 'chapa' ? 120 : 62, ph = T.piso === 'ladrilho' ? 18 : T.piso === 'chapa' ? 72 : 34;
      for (let j = Math.floor(y / ph); j * ph < y + h; j++) for (let i = Math.floor(x / pw); i * pw < x + w; i++) {
        const o = T.piso === 'laje' && j % 2 ? pw / 2 : 0, a = Math.max(x, i * pw + o), b = Math.min(x + w, i * pw + o + pw), c = Math.max(y, j * ph), d = Math.min(y + h, j * ph + ph), r = hash(i, j); if (b <= a || d <= c) continue;
        if (T.piso === 'ladrilho' ? (i + j) % 2 : r < 0.4) R(T.cb, a, c, b - a, d - c); R(T.ju, a, d - 2, b - a, 2); R(T.ju, b - 2, c, 2, d - c);
        if (r > 0.94) R(T.ju, a + 8, c + 6, Math.min(16, b - a - 8), 3); if (T.piso === 'chapa') for (const [u, v] of [[6, 6], [pw - 10, 6], [6, ph - 10], [pw - 10, ph - 10]]) if (i * pw + u > x && i * pw + u < x + w - 4 && j * ph + v > y && j * ph + v < y + h - 4) R('#8a8078', i * pw + u, j * ph + v, 3, 3); } }
    R('rgba(0,0,0,.28)', x, y, w, 20); R('rgba(0,0,0,.14)', x, y + 20, w, 14);
  }
  // onde um chão encosta por baixo de outro a sombra da parede não existe: repinta a emenda
  for (const a of l) for (const b of l) if (a !== b && a.y > b.y && a.y < b.y + b.h) { const x = Math.max(a.x, b.x), w = Math.min(a.x + a.w, b.x + b.w) - x; if (w > 0) R(T.ch, x, a.y, w, 34); }
  if (T.areia) for (const { x, y, w, h } of l) for (let i = 0; i < w * h / 26000; i++) { const mx = x + hash(i, 1) * w, my = y + 60 + hash(i, 2) * (h - 70), mw = 40 + hash(i, 3) * 80; for (let q = -20; q < 20; q += 4) { const L = Math.round(mw * Math.sqrt(1 - (q / 20) ** 2)), p = Math.max(x, mx - L), e = Math.min(x + w, mx + L); R(q < -8 ? '#f4cd90' : '#e2b070', p, my + q, e - p, 4); } }
  if (!C.semPorta) { const [x, y, w, h] = C.sala, px = x + w / 2, by = y + h + 46;   // a porta aberta embaixo, com a luz de fora
    R(T.rod, x - 48, by, w + 96, 14); R('#e8c890', px - 50, by - 4, 100, 20); R('#f8e4b4', px - 42, by, 84, 12); R(T.viga, px - 60, by - 40, 120, 32); R(T.pb, px - 56, by - 36, 112, 24); }
  if (C.pinta) C.pinta(g, R, ve, hash);
}

// ---------- as salas ----------
import { COFRES_SOLO, porta, HOSPITAL, ALCAPAO, ESCOTILHA, ENTERRADA } from './fora.js?v=91';
const de = (O, l) => l.map(([x, y, w, h]) => [O[0] + x, O[1] + y, w, h]);
export const H0 = [66400, 132800], F0 = [72600, 132800], A0 = [79000, 132800], K0 = [86600, 132800], Q0 = [90600, 132800];
const HOSP = de(H0, [[1000, 1500, 900, 420], [300, 1120, 2600, 220], [1380, 1300, 180, 240], [200, 420, 900, 500], [560, 880, 160, 280], [1400, 420, 700, 500], [1660, 880, 160, 280], [2500, 300, 800, 600], [2700, 860, 180, 300], [2700, 1300, 180, 440], [2600, 1700, 900, 460]]);
const IMA = de(F0, [[200, 1500, 800, 400], [960, 1640, 180, 140], [1100, 1350, 1100, 560], [1540, 740, 220, 640], [900, 200, 1400, 580], [2160, 1600, 380, 130], [2500, 1350, 720, 560]]);
const ALMI = de(A0, [[1200, 1700, 1000, 420], [900, 1860, 330, 110], [200, 1700, 740, 420], [2160, 1860, 380, 110], [2500, 1700, 900, 420], [480, 1160, 150, 580], [300, 700, 900, 500], [2860, 1180, 170, 560], [1700, 600, 1700, 620]]);
const CARR = de(K0, [[400, 1000, 620, 340], [620, 740, 170, 300], [300, 300, 1100, 480]]);
const MAQU = de(Q0, [[300, 1600, 800, 420], [1060, 1760, 240, 130], [1250, 1450, 1300, 620], [1800, 980, 170, 510], [1400, 480, 1000, 540], [2510, 1700, 330, 130], [2800, 1450, 800, 620], [3120, 1080, 170, 410], [2800, 480, 1000, 640]]);
const c = (id, nome, estilo, sala, ex = {}) => ({ id, nome, vila: true, viva: true, estilo, sala, porta: ex.porta || porta(id), ...ex }), grande = (id, nome, estilo, salas, onde, ex) => c(id, nome, estilo, salas[0], { salas, porta: onde, entra: [salas[0][0] + salas[0][2] / 2, salas[0][1] + salas[0][3] - 40], grande: true, ...ex });
export const CASAS_VIVAS = [
  c('piabaV', 'a casa da Dona Piaba', 'palafita', [66400, 131000, 760, 440]), c('cumbucaV', 'a casa do Mestre Cumbuca', 'palafita', [68800, 131000, 640, 400]), c('canicoV', 'a casa do Caniço e do Tainha', 'palafita', [71200, 131000, 620, 400]),
  c('olindaC', 'a padaria da Olinda', 'tijolo', [73600, 131000, 760, 440]), c('beneditoC', 'a casa do Benedito', 'tijolo', [76000, 131000, 560, 380]), c('zitaC', 'a casa da Zita e do Caco', 'tijolo', [78400, 131000, 620, 400]),
  c('poraoB', 'o Porão', 'casco', [80800, 131000, 900, 520]), c('estopaB', 'a casa da Mestra Estopa', 'chapa', [83400, 131000, 640, 400]), c('diqueB', 'o barraco do Seu Dique', 'chapa', [85800, 131000, 600, 400]),
  c('vigiliaT', 'a sala da vigília', 'monge', [88200, 131000, 820, 500]), c('vidroT', 'a oficina da Irmã Vidro', 'monge', [90700, 131000, 640, 400]), c('celasT', 'as celas', 'monge', [93100, 131000, 700, 420]),
  grande('hospitalV', 'o hospital alagado', 'hospital', HOSP, HOSPITAL, { agua: true, pinta: aguaDoHospital }), grande('imaC', 'embaixo do Ferro-velho', 'chapa', IMA, ALCAPAO), grande('almiranteB', 'o Almirante, por dentro', 'casco', ALMI, ESCOTILHA),
  // 29/12/2026: os quatro lugares fechados (solo.js): entrada embaixo, um corredor e o fundo
  ...[['can', 'a casa embaixo do poço', 'tijolo'], ['sal', 'atrás da porta de ferro', 'chapa'], ['cin', 'o túnel', 'tijolo'], ['ver', 'o outro lado da água', 'hospital']].map(([k, nome, estilo], i) => grande(COFRES_SOLO[k].casa, nome, estilo, de([52400 + i * 3400, 135700], [[300, 940, 620, 340], [i % 2 ? 640 : 420, 680, 170, 300], [120, 300, 1000, 420]]), { x: COFRES_SOLO[k].x + COFRES_SOLO[k].pt[0], y: COFRES_SOLO[k].y + COFRES_SOLO[k].pt[1] }, { solo: k })),
  grande('enterradaD', 'dentro da carroça', 'duna', CARR, { x: ENTERRADA.x, y: ENTERRADA.y + 70 }), grande('maquinasT', 'dentro das máquinas', 'chapa', MAQU, porta('maquinasT')),
];
export const viva = id => CASAS_VIVAS.find(q => q.id === id), sala = id => viva(id).sala;
// a água do hospital: rasa no corredor e nas enfermarias; a ala de baixo é funda até a bomba da cidade girar (beirafunda.js tapa a escada)
export const ALAGADO = [HOSP[1], HOSP[3], HOSP[4], HOSP[5], HOSP[6], HOSP[8], HOSP[9]];
function aguaDoHospital(g, R, ve, h) {
  for (const [x, y, w, a] of ALAGADO) { R('rgba(58,120,118,.42)', x - 34, y + 6, w + 68, a + 40); for (let i = 0; i < w * a / 5200; i++) { const px = x + h(i, x) * (w - 40), py = y + 14 + h(y, i) * (a - 10); R(h(i, 9) < 0.4 ? 'rgba(200,240,230,.35)' : 'rgba(30,80,84,.35)', px, py, 14 + h(i, 2) * 30, 2); } }
  for (const [x, y, w, a] of [HOSP[3], HOSP[5], HOSP[1]]) for (let i = 0; i < 9; i++) { const px = x + h(i, 31) * (w - 30), py = y + 40 + h(i, 32) * (a - 60); R('#3e6a34', px, py, 18, 7); R('#5c8c44', px + 2, py, 13, 4); if (h(i, 33) < 0.3) { R('#e8a0c0', px + 5, py - 5, 6, 5); R('#fff0d0', px + 7, py - 4, 2, 2); } }
}

// ---------- a mobília ----------
export function mobiliaViva(C, poe, luz, vela, coisas) {
  const [x, y, w, h] = C.sala, ponto = (usa, a, b, alcance = 100, ex = {}) => coisas.push({ tipo: 'ponto', x: a, y: b, usa, alcance, ...ex }), CAMA = { caixas: [[-135, -112, 270, 116]] }, MESA = { caixas: [[-65, -40, 130, 44]] }, PRAT = { caixas: [[-76, -20, 152, 24]] }, BAU = { caixas: [[-55, -40, 110, 44]] };
  const balcao = (bx, loja, fr = [200, 460], peca = 'estante_vazia') => { poe('balcao_bar', x + bx, y + 170, { caixas: [[-320, -40, 640, 44]] }); vela(x + bx + 230, y + 170); vela(x + bx - 220, y + 170); fr.forEach((dx, n) => poe(peca, x + dx, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja, n, de: fr.length } })); };
  if (!C.grande) { luz(x + 34, y); luz(x + w - 34, y); }
  if (C.id === 'piabaV') { for (const [dx, dy] of [[150, 130], [390, 130], [620, 130]]) poe('rede', x + dx, y + dy, { caixas: [[-118, -30, 236, 30]] }); poe('mesa_bar', x + 160, y + 330); poe('mesa_bar', x + 600, y + 330); vela(x + 162, y + 330, 1); vela(x + 602, y + 330, 1); poe('barril', x + 30, y + 240); poe('jarro', x + w - 36, y + 250); poe('tapete', x + w / 2, y + 320, { chao: true }); }
  if (C.id === 'cumbucaV') { poe('mesa_remedio', x + 330, y + 170, { caixas: CX.mesa_remedio, usa: 'mesaV', alcance: 125 }); poe('estante_frascos', x + 110, y + 14, { caixas: [[-110, -20, 220, 26]], expoe: { loja: 'cumbuca', n: 0, de: 1 } }); poe('rede', x + 540, y + 130, { caixas: [[-100, -30, 200, 30]] }); poe('jarro', x + 40, y + h - 40); poe('barril', x + w - 40, y + 250); vela(x + 430, y + 150); }
  if (C.id === 'canicoV') { poe('rede', x + 140, y + 130, { caixas: [[-110, -30, 220, 30]] }); poe('rede', x + 480, y + 130, { caixas: [[-110, -30, 220, 30]] }); poe('mesa_casa', x + 310, y + 270, { ...MESA, usa: 'bilheteV', alcance: 95 }); vela(x + 340, y + 270, 1); poe('barricada', x + 310, y + 50, { caixas: [[-92, -26, 176, 40]] }); poe('caixote', x + 40, y + h - 30); poe('pilha_ferro', x + w - 70, y + h - 40, {}); }
  if (C.id === 'olindaC') { balcao(360, 'olinda', [190, 440]); poe('fornalha', x + w - 90, y + 90, { caixas: [[-104, -70, 208, 110]] }); poe('mesa_bar', x + 170, y + 360); poe('mesa_bar', x + 560, y + 380); vela(x + 172, y + 360, 1); vela(x + 562, y + 380, 1); poe('caixote', x + 40, y + h - 26); }
  if (C.id === 'beneditoC') { poe('cama', x + 150, y + 140, CAMA); poe('mesa_casa', x + 420, y + 230, { ...MESA, usa: 'cadernoC', alcance: 95 }); vela(x + 450, y + 230, 1); poe('prateleira', x + 400, y + 16, PRAT); poe('jarro', x + 40, y + h - 34); }
  if (C.id === 'zitaC') { poe('cama', x + 150, y + 140, CAMA); poe('beliche', x + 520, y + 130, { caixas: [[-72, -110, 144, 116]] }); poe('mesa_casa', x + 330, y + 260, MESA); vela(x + 330, y + 260, 1); poe('tapete', x + w / 2, y + 330, { chao: true }); poe('caixote', x + 44, y + h - 30); }
  if (C.id === 'poraoB') { balcao(400, 'maresia', [220, 520]); for (const [dx, dy] of [[150, 340], [420, 420], [690, 330], [800, 460]]) { poe('mesa_bar', x + dx, y + dy); vela(x + dx + 2, y + dy, 1); } for (const dy of [120, 170, 220]) poe('barril', x + w - 40, y + dy); poe('rede', x + w - 150, y + 100, { caixas: [[-80, -26, 160, 26]] }); poe('ancora', x + 60, y + h - 20, {}); }
  if (C.id === 'estopaB') { poe('cama', x + 150, y + 140, CAMA); poe('bancada', x + 430, y + 170, { caixas: [[-90, -40, 180, 50]], usa: 'plantaB', alcance: 110 }); vela(x + 500, y + 160); poe('prateleira', x + 330, y + 16, PRAT); poe('pilha_ferro', x + w - 70, y + h - 50); poe('barril', x + 44, y + h - 34); }
  if (C.id === 'diqueB') { poe('cama', x + 150, y + 140, CAMA); poe('mesa_casa', x + 400, y + 190, { ...MESA, usa: 'mapaCanoB', alcance: 95 }); vela(x + 430, y + 190, 1); poe('caixa_ferramentas', x + 520, y + 120); poe('barril', x + w - 40, y + h - 34); poe('barril', x + w - 90, y + h - 30); poe('jarro', x + 44, y + h - 34); }
  if (C.id === 'vigiliaT') { poe('radio_vigilia', x + w / 2, y + 200, { caixas: CX.radio_vigilia, usa: 'radioT', alcance: 130 }); poe('tapete', x + w / 2, y + 340, { chao: true }); for (const [dx, dy] of [[90, 130], [w - 90, 130]]) { poe('prateleira', x + dx, y + 16, PRAT); vela(x + dx, y + dy); } vela(x + 200, y + 420); vela(x + w - 200, y + 420); }
  if (C.id === 'vidroT') { poe('fornalha', x + 130, y + 100, { caixas: [[-104, -70, 208, 110]] }); poe('estante_frascos', x + 480, y + 14, { caixas: [[-110, -20, 220, 26]], expoe: { loja: 'vidro', n: 0, de: 1 } }); poe('bancada', x + 440, y + 220, { caixas: [[-90, -40, 180, 50]] }); vela(x + 500, y + 200); poe('barril', x + 40, y + h - 34); poe('caixote', x + w - 50, y + h - 30); }
  if (C.id === 'celasT') { for (const [i, dx] of [[0, 90], [1, 270], [2, 450], [3, 620]]) poe('beliche', x + dx, y + 130, { caixas: [[-72, -110, 144, 116]] }); poe('mesa_casa', x + 220, y + 320, { ...MESA, usa: 'cartaT', alcance: 95 }); vela(x + 250, y + 320, 1); poe('bau_casa', x + 540, y + 320, BAU); poe('jarro', x + 36, y + h - 34); }
  if (C.solo) {   // os lugares fechados: o que há dentro muda de um para outro, os três achados não
    const k = C.solo, X = x - 300, Y = y - 940, q = (nome, a, b, ex) => poe(nome, X + a, Y + b, ex), CX1 = { caixote: null, barril: null, bau_casa: BAU.caixas, estante_frascos: [[-110, -20, 220, 26]], caixa_ferramentas: null };
    const L = { can: [['bau_casa', 260, 420], ['caixote', 960, 440], ['barril', 860, 400], ['cama', 560, 460], ['mesa_casa', 420, 1130], ['prateleira', 760, 316], ['jarro', 860, 1240]], sal: [['bau_casa', 240, 420], ['caixote', 1010, 460], ['caixa_ferramentas', 420, 1120], ['pilha_ferro', 620, 420], ['maquina_parada', 820, 420], ['barril', 360, 1230]],
      cin: [['caixote', 250, 430], ['bau_casa', 940, 430], ['caixa_ferramentas', 840, 1120], ['vagoneta', 560, 520], ['pilha_ferro', 420, 1040], ['barril', 700, 380]], ver: [['estante_frascos', 300, 316], ['bau_casa', 940, 440], ['caixote', 380, 1090], ['cama_hospital', 600, 470], ['coluna_hera', 180, 640], ['coluna_hera', 1040, 640]] }[k];
    const T0 = { cama: CAMA.caixas, mesa_casa: MESA.caixas, prateleira: PRAT.caixas, cama_hospital: [[-90, -44, 180, 58]] };
    L.forEach(([nome, a, b], i) => { const cx = CX1[nome] || T0[nome]; q(nome, a, b, { ...(cx ? { caixas: cx } : {}), ...(i < 3 ? { usa: 'achaS', rgi: 'solodentro', sala: k, i, alcance: 115 } : {}) }); });
    if (k !== 'cin') { vela(X + 600, Y + 330); vela(X + 340, Y + 980); } return;
  }
  const O = { hospitalV: H0, imaC: F0, almiranteB: A0, enterradaD: K0, maquinasT: Q0 }[C.id]; if (!O) return;
  const q = (nome, a, b, ex) => poe(nome, O[0] + a, O[1] + b, ex), pt = (usa, a, b, al, ex) => ponto(usa, O[0] + a, O[1] + b, al, ex), acha = (campo, usa, l) => l.forEach(([nome, a, b, cx], i) => q(nome, a, b, { usa, rgi: campo, i, alcance: 100, ...(cx ? { caixas: cx } : {}) })), CB = [[-90, -44, 180, 58]];
  if (C.id === 'hospitalV') {
    q('balcao_bar', 1500, 1640, { caixas: [[-320, -40, 640, 44]] }); q('quadro_chaves', 1730, 1512, { usa: 'escalaV2', alcance: 120 }); q('caixote', 1040, 1890); q('barril', 1870, 1880);
    for (const [a, b] of [[330, 560], [620, 540], [930, 570], [340, 820], [940, 820], [1540, 560], [1950, 570], [1960, 820]]) q('cama_hospital', a, b, { caixas: CB }); q('cama_hospital', 2900, 640, { caixas: CB }); q('coluna_hera', 420, 1180); q('coluna_hera', 2120, 1190);
    acha('verdehosp', 'achaH', [['estante_frascos', 760, 440, [[-110, -20, 220, 26]]], ['bau_casa', 1520, 860, BAU.caixas], ['estante_frascos', 1720, 440, [[-110, -20, 220, 26]]], ['caixote', 3180, 380], ['bau_casa', 3300, 1800, BAU.caixas], ['estante_frascos', 2900, 1716, [[-110, -20, 220, 26]]]]); q('barricada', 2790, 1700, { rgi: 'verdefundo', i: 0, caixas: [[-100, -40, 200, 60]] }); pt('paredeH', 480, 1136, 95); pt('fichaH', 3060, 500, 95);
  }
  if (C.id === 'imaC') {
    q('escada', 600, 1540, {}); pt('sobeC', 600, 1580, 110); q('ferro_velho', 330, 1860); q('ima', 1660, 1480, { caixas: CX.ima }); q('ima', 1600, 380, { caixas: CX.ima }); pt('alavancaC', 1780, 1530, 95, { i: 0 }); pt('alavancaC', 1720, 430, 95, { i: 1 }); for (const [a, b] of [[1200, 1880], [2140, 1880], [980, 740], [2240, 740]]) q('ferro_velho', a, b); q('vagoneta', 1330, 1420, {}); q('maquina_parada', 1160, 380);
    acha('cinzafer', 'achaC', [['caixote', 2640, 1450], ['bau_casa', 3050, 1420, BAU.caixas], ['caixa_ferramentas', 2700, 1860], ['bau_casa', 2180, 320, BAU.caixas], ['barril', 960, 1540]]); pt('lapideC', 2860, 1390, 95);
  }
  if (C.id === 'almiranteB') {
    [[1700, 1960], [560, 1960], [2960, 1960], [760, 1000]].forEach(([a, b], i) => q('lastro', a, b, { caixas: CX.lastro, usa: 'lastroB', i, alcance: 115 })); for (const [i, a, b, s] of [[0, 1070, 1920, 1], [1, 2350, 1920, 0], [2, 555, 1420, 0], [3, 2945, 1450, 1]]) { q('caixote', a - 26, b - 18, { rgi: 'baiatomba', i, lado: s, caixas: [[-90, -60, 230, 90]] }); q('barril', a + 30, b + 6, { rgi: 'baiatomba', i, lado: s }); }
    q('mesa_bar', 360, 1840); q('fornalha', 820, 1790, { caixas: [[-104, -70, 208, 110]] }); q('beliche', 2600, 1830, { caixas: [[-72, -110, 144, 116]] }); q('beliche', 3280, 1830, { caixas: [[-72, -110, 144, 116]] }); q('mesa_casa', 520, 860, { ...MESA, usa: 'diarioB', alcance: 100 }); for (const [a, b] of [[1860, 760], [2100, 740], [2500, 780], [3240, 900]]) q('barril', a, b); q('caixote', 1800, 1120); q('caixote', 2320, 1140); q('ancora', 3260, 1140);
    acha('baiaalm', 'achaB', [['bau_casa', 260, 2070, BAU.caixas], ['caixote', 3340, 2080], ['bau_casa', 1100, 780, BAU.caixas], ['caixote', 1780, 660], ['bau_casa', 3300, 680, BAU.caixas]]); pt('janelaB', 760, 716, 110);
  }
  if (C.id === 'enterradaD') { q('caixote', 470, 1060); q('mesa_casa', 900, 1090, { ...MESA, usa: 'cartaD', alcance: 95 }); q('barril', 350, 700); acha('dunagra', 'achaD', [['bau_casa', 420, 400, BAU.caixas], ['caixote', 760, 370], ['bau_casa', 1240, 400, BAU.caixas], ['barril', 1330, 720]]); }
  if (C.id === 'maquinasT') {
    q('vagoneta', 420, 1700, {}); q('gerador', 3180, 1700, { caixas: CX.gerador, usa: 'geradorT', alcance: 165 }); q('maquina_parada', 1560, 1660); q('maquina_parada', 2230, 1650); q('bancada', 1700, 640, { caixas: [[-90, -40, 180, 50]], usa: 'painelT', alcance: 115 }); q('tanque', 2240, 640); q('para_raio', 2900, 620); q('para_raio', 3700, 620);
    for (const [i, a, b, e] of [[0, 1885, 1440, 0], [1, 3205, 1420, 0]]) q('barricada', a, b, { rgi: 'tempporta', i, caixas: [[-120, -50, 240, 80]] });
    acha('tempmaq', 'achaT', [['caixote', 380, 1960], ['bau_casa', 2300, 940, BAU.caixas], ['caixa_ferramentas', 1500, 960], ['bau_casa', 3500, 1980, BAU.caixas], ['caixote', 3680, 1060]]);
  }
}
import { CX_FORA as CX } from './fora.js?v=91';
