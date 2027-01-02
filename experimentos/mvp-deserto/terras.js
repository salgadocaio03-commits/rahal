// Rahal, mini teste: as terras novas do mapa maior (v56). Lugares, estradas, paradas com água e o que cada região espalha.
// Tudo aqui é sorteado por conta própria (rnd), sem mexer no sorteio do mapa antigo: o que já existia fica onde estava.
// As peças ficam guardadas em quadras de 2500; só as que estão em volta do jogador entram na lista viva do jogo.
import { pecasDeLonge, sinaisDeLonge } from './segredo.js?v=94';
import { pecasDeOficio, pecasDeFora, pecasDeColher, pecasDoSolo, pecasDosBarbeiros, CX_FORA } from './fora.js?v=94';
import { PLANTA, REGIOES, naPlanta, plantaEm, naRegiao, regiaoEm, leva, desloca, VAZIO } from './regioes.js?v=94';

// v73: as medidas daqui são as da planta (o mapa de antes de as regiões se afastarem). O que sai para o jogo já saiu do lugar: leva()
export const NA_PLANTA = {
  forte: { x: 79500, y: 10500, nome: 'Forte da Ferrugem' }, ferrovelho: { x: 69500, y: 13800, nome: 'Ferro-velho' },
  forja: { x: 88500, y: 6500, nome: 'Forja dos Trilhos' }, queimada: { x: 87500, y: 16500, nome: 'Vila Queimada' },
  farol: { x: 49500, y: 8600, nome: 'Farol Tombado' }, minafunda: { x: 48500, y: 15200, nome: 'Mina Funda' },
  ninho: { x: 52500, y: 28800, nome: 'Ninho da Mãe-dos-Cânions' }, passagem: { x: 44500, y: 33000, nome: 'A Passagem' },
  vilapedra: { x: 56500, y: 34000, nome: 'Vila na Pedra' }, covil: { x: 47500, y: 37800, nome: 'Covil do bando' },
  arca: { x: 36500, y: 55000, nome: 'A Arca' }, debaixo: { x: 34000, y: 53200, nome: 'Os de Baixo' },
  porto: { x: 46000, y: 60200, nome: 'Porto Seco' }, almirante: { x: 28000, y: 60500, nome: 'Almirante encalhado' },
  torre: { x: 87500, y: 38000, nome: 'A Torre' }, mosteiro: { x: 76000, y: 36000, nome: 'Mosteiro dos Peregrinos' },
  maquinas: { x: 83500, y: 45000, nome: 'Máquinas paradas' },
  engolida: { x: 9500, y: 49500, nome: 'Cidade engolida' }, lago: { x: 5500, y: 44500, nome: 'Lago fundo' }, trepadeira: { x: 12500, y: 55500, nome: 'Trepadeira' },
  perdida: { x: 62500, y: 60500, nome: 'Caravana perdida' }, abandonado: { x: 80500, y: 57000, nome: 'Posto abandonado' }, osso: { x: 91500, y: 63000, nome: 'Osso do Mundo' },
};
const daqui = l => l.map(p => leva(...p)), umDaqui = o => { const [x, y] = leva(o.x, o.y); return { ...o, x, y }; };
export const LUGARES_NOVOS = Object.fromEntries(Object.entries(NA_PLANTA).map(([k, l]) => [k, umDaqui(l)]));
// v62: a serraria da Dona Serra, na beira norte do Verde, e a pedra de troca, no caminho da estrada para a Trepadeira
// v64: o Mar de Dunas. A rota que a Guilda nega (estacas com pano azul), as quatro paradas do povo que não para, as lajes de pedra
// (em cima delas o que vive embaixo não sente ninguém) e, mais abaixo, os lugares onde o vento cobre e descobre coisas
const ESTACAS0 = Array.from({ length: 23 }, (_, i) => [Math.round(63500 + i * 775), Math.round(60300 - 3200 * Math.sin(i / 22 * 1.35))]);
export const ESTACAS = daqui(ESTACAS0);
const POVO0 = [[67500, 64500], [75000, 53800], [85500, 61800], [74500, 64800]];
export const PARADAS_POVO = daqui(POVO0);
const LAJES0 = [[65800, 57200], [69400, 61200], [70600, 55400], [72600, 58600], [73400, 61900], [76900, 56400], [77800, 60300], [79600, 63400], [82300, 54600], [83600, 59100], [86900, 57300], [88400, 60400], [71200, 66200], [81400, 66000]];
export const LAJES = daqui(LAJES0);
export const naLaje = (x, y) => { for (const [a, b] of LAJES) if (Math.abs(x - a) < 192 && Math.abs(y - b + 10) < 70) return true; return false; };   // em cima da pedra firme: sem pegada, som de pedra, e o bicho não pega
const SERRA0 = { x: 11800, y: 42600 }, TROCA0 = { x: 14150, y: 55250 };
export const LAGO0 = { x: 5500, y: 44500, rx: 900, ry: 480 };
export const SERRARIA = umDaqui(SERRA0), TROCA = umDaqui(TROCA0), LAGO = umDaqui(LAGO0);
// para que serve cada estrada: patrulha (vigiada), bandos, bichos, calma (mais longa) e sol (sem sombra nenhuma)
const RETAS = [
  { tipo: 'patrulha', pts: [[11200, 1600], [22000, 2100], [33000, 1500], [48000, 2600], [60000, 5200], [70000, 8800], [76200, 11200], [79300, 11000]] },
  { tipo: 'bandos', pts: [[19000, 18600], [22500, 25500], [24500, 34500], [29500, 44500], [32400, 52400], [33700, 55900], [36300, 55700]] },
  { tipo: 'bandos', pts: [[28800, 12600], [32000, 19500], [33800, 25600]] },
  { tipo: 'bichos', pts: [[19000, 18600], [31000, 24500], [44500, 33000], [45500, 42500], [40400, 52000], [39700, 55900], [36800, 55700]] },
  { tipo: 'bichos', pts: [[44500, 33000], [50500, 33600], [56500, 34300]] },
  { tipo: 'calma', pts: [[19000, 18600], [11500, 30000], [17800, 43500], [20000, 54500], [35600, 56000]] },
  { tipo: 'calma', pts: [[4000, 11500], [5000, 24000], [7000, 36000], [9300, 48500]] },
  { tipo: 'sol', pts: [[36800, 9300], [45500, 13000], [57500, 20500], [68000, 30000], [75800, 36200]] },
  { tipo: 'patrulha', pts: [[79800, 11500], [78500, 21500], [76300, 35200]] },
];
function onda(pts, sem) {   // a reta vira caminho de gente: curvas largas, sem sair do rumo
  const r = [pts[0]];
  for (let i = 1; i < pts.length; i++) {
    const [ax, ay] = pts[i - 1], [bx, by] = pts[i], L = Math.hypot(bx - ax, by - ay), n = Math.max(2, Math.round(L / 700)), nx = -(by - ay) / L, ny = (bx - ax) / L;
    for (let k = 1; k <= n; k++) { const u = k / n, b = Math.sin(u * Math.PI) * (Math.sin(u * 9 + sem + i * 2.3) * 0.6 + Math.sin(sem * 3 + i)) * Math.min(520, L * 0.045); r.push([Math.round(ax + (bx - ax) * u + nx * b), Math.round(ay + (by - ay) * u + ny * b)]); }
  }
  return r;
}
export const ESTRADAS0 = RETAS.map((e, i) => ({ ...e, pts: onda(e.pts, i + 1) }));
// v73: dentro de cada região a estrada é a mesma, pedra por pedra; entre uma e outra, um trecho novo, por estes pontos (o número é o da estrada)
const PELO = { 0: [[90000, 11000], [122000, 10000], [148000, 14600]], 1: [[27500, 51000], [46000, 76000]], 3: { baia: [[43000, 60000], [50500, 71000]] }, 5: { verde: [[14500, 52000]], baia: [[29000, 82500], [36500, 86000]] }, 6: [[5600, 45500], [8000, 66500]] };
function afasta({ tipo, pts }, n) {
  const r = [], casa = p => { const R = plantaEm(...p, 1.03); return R ? R.id : desloca(...p)[1] ? null : ''; };   // '' é o canto do começo e o sal; null, o meio do caminho
  let era = null;
  for (const p of pts) {
    const c = casa(p); if (c === null) continue;
    const q = leva(...p), a = r[r.length - 1];
    if (a && c !== era) { const P = PELO[n] || []; r.push(...onda([a, ...(Array.isArray(P) ? P : P[c] || []), q], n + 11).slice(1, -1)); }
    r.push(q); era = c;
  }
  return { tipo, pts: r };
}
export const ESTRADAS_NOVAS = ESTRADAS0.map(afasta);
// a estrada do sol cortava o meio do mapa: hoje ela morre na areia dos dois lados do grande deserto
{ const e = ESTRADAS0[7].pts, onde = p => desloca(...p)[0], a = e.filter(p => onde(p) === 0), b = e.filter(p => onde(p) > 80000); ESTRADAS_NOVAS[7] = { tipo: 'sol', pts: a }; ESTRADAS_NOVAS.push({ tipo: 'sol', pts: daqui(b) }); }
ESTRADAS_NOVAS.push({ tipo: 'calma', pts: onda([[53300, 87200], [62500, 90800], [84000, 92000], [118000, 91500], [134000, 87500], [151000, 84600], [160000, 80500], [161300, 67000], [161300, 53700]], 21) },   // a volta pelo sul
  { tipo: 'sol', pts: onda([[54000, 51800], [57600, 51950], [60800, 50200], [65500, 47500]], 23) });   // da Vila na Pedra à última água antes do deserto
// onde o bando cobra passagem: um lugar no meio de cada pedaço das estradas do sul, longe das paradas com água
export const PEDAGIOS = [[1, 0.17], [1, 0.36], [1, 0.62], [1, 0.73], [2, 0.55]].map(([e, k]) => {
  const l = ESTRADAS_NOVAS[e].pts, i = Math.floor(k * (l.length - 1)), [ax, ay] = l[Math.max(0, i - 1)], [bx, by] = l[i + 1], d = Math.hypot(bx - ax, by - ay);
  return { x: l[i][0], y: l[i][1], nx: -(by - ay) / d, ny: (bx - ax) / d, e };
});
// a estrada da Vila do Trilho parava um pouco antes da dos Cânions: agora encosta nela
{ const l = ESTRADAS_NOVAS[2].pts, [x, y] = l[l.length - 1], d = p => Math.hypot(p[0] - x, p[1] - y); l.push(ESTRADAS_NOVAS[3].pts.reduce((a, b) => d(b) < d(a) ? b : a)); }
export const PARADAS0 = [[33000, 1500], [48000, 2600], [60000, 5200], [22500, 25500], [24500, 34500], [29500, 44500], [45500, 42500], [57500, 20500], [68000, 30000], [78500, 21500], [5000, 24000], [7000, 36000], [20000, 54500], [63000, 45500], [72500, 52500]];
const PARADAS_LONGE = [[90000, 11000], [122000, 10000], [148000, 14600], [5600, 45500], [27500, 51000], [14500, 52000], [84000, 92000], [118000, 91500], [134000, 87500]];
export const PARADAS = [...daqui(PARADAS0), ...PARADAS_LONGE];
// v74: o que serve de guia no Vazio, e as três aguadas em que não se confia (vazio.js diz qual tem água)
export const MARCOS = [['marco_mesa', 100500, 35500, 'A Mesa'], ['marco_irmas', 95500, 56500, 'As Três Irmãs'], ['marco_janela', 119000, 41000, 'A Janela'], ['marco_dedo', 111000, 68500, 'O Dedo'], ['barco', 82500, 38500, 'O Barco'],
  ['arco_pedra', 134500, 57500, 'O Arco'], ['pedra_vento', 90500, 69500, 'O Chapéu'], ['maquina_parada', 122500, 62000, 'A Máquina'], ['nave', 78500, 56000, 'O Casco Partido']].map(([peca, x, y, nome]) => ({ peca, x, y, nome }));
export const AGUADAS = [[88000, 46500, 'a Aguada do Poente'], [108500, 54500, 'a Aguada do Meio'], [128000, 48500, 'a Aguada do Nascente']].map(([x, y, nome]) => ({ x, y, nome }));

let sm = 5626;
const rnd = () => ((sm = (sm * 48271) % 2147483647) / 2147483647), ent = (a, b) => a + rnd() * (b - a);
const trechosDe = l => { const t = []; for (const e of l) for (let i = 1; i < e.pts.length; i++) t.push([...e.pts[i - 1], ...e.pts[i]]); return t; };
const TRECHOS = trechosDe(ESTRADAS_NOVAS), TRECHOS0 = trechosDe(ESTRADAS0);
export function pertoDaEstrada(x, y, d, T = TRECHOS) {
  return T.some(([ax, ay, bx, by]) => {
    if (x < Math.min(ax, bx) - d || x > Math.max(ax, bx) + d || y < Math.min(ay, by) - d || y > Math.max(ay, by) + d) return false;
    const dx = bx - ax, dy = by - ay, t = Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy))); return Math.hypot(x - ax - dx * t, y - ay - dy * t) < d;
  });
}
// v59: o caminho do comboio de ferro, da Forja ao portão do Forte. Fica fora de TRECHOS de propósito: assim nada muda de lugar no mapa
const COMBOIO0 = [[88500, 7060], [86900, 7900], [84600, 9000], [82500, 10700], [80900, 11150], [79750, 11000], [79500, 10660]];
export const COMBOIO = daqui(COMBOIO0);
const noComboio = (x, y, d) => COMBOIO0.some(([bx, by], i) => { if (!i) return false; const [ax, ay] = COMBOIO0[i - 1], dx = bx - ax, dy = by - ay, t = Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy))); return Math.hypot(x - ax - dx * t, y - ay - dy * t) < d; });
// o que barra o passo em cada peça grande (o resto usa o raio dela)
const CX = {
  paredao: [[-262, -70, 470, 124]], paredao2: [[-152, -64, 310, 122]], arco_pedra: [[-196, -44, 106, 86], [90, -46, 112, 92]], casa_rocha: [[-164, -52, 328, 124]],
  ferro_velho: [[-104, -46, 210, 88]], ferro_velho2: [[-128, -40, 250, 74]], casa_queimada: [[-116, 58, 232, 24], [-118, -70, 22, 140], [96, -70, 22, 140], [-112, -82, 72, 24]],
  maquina_parada: [[-116, -50, 240, 110]], barco: [[-128, -46, 256, 74]], cais: [[-150, -44, 18, 90], [-56, -44, 20, 90], [38, -44, 20, 90], [130, -44, 20, 90]],
  arca_naves: [[-770, -560, 1540, 585]], fonte: [[-168, -66, 336, 140], [-110, -96, 220, 200]], jardim: [[-124, -34, 248, 58]], estatua: [[-56, -34, 112, 54]], banco_branco: [[-78, -30, 156, 36]], barraco1: [[-122, -70, 244, 122]], barraco2: [[-132, -60, 264, 126]], barraco3: [[-126, -56, 252, 122]], carro_agua: [[-130, -50, 260, 90]], palmeira_vaso: [[-36, -26, 72, 34]], casa_azul: [[-88, -56, 176, 96]], casa_branca: [[-126, -66, 236, 104]],
  muro_branco: [[-272, -44, 544, 84]], portao_arca: [[-262, -58, 524, 112]], muro_forte: [[-242, -44, 484, 100]], muro_rombo: [[-242, -44, 484, 100]], fornalha: [[-104, -70, 208, 110]], pilha_trilhos: [[-130, -40, 260, 66]], pilha_ferro: [[-66, -36, 132, 56]], bigorna: [[-40, -24, 80, 40]], beliche: [[-72, -110, 144, 116]], cadeira_ferro: [[-90, -60, 180, 70]], vagoneta: [[-72, -34, 144, 62]], canteiro: [[-84, -30, 168, 50]], portao_forte: [[-222, -48, 444, 96]],
  predio_engolido: [[-134, -78, 268, 154]], predio_farmacia: [[-134, -78, 268, 154]], predio_hotel: [[-134, -78, 268, 154]], predio_bomba: [[-134, -78, 268, 154], [130, 16, 42, 50]],
  arvore_mae: [[-150, -80, 300, 130], [-215, -40, 430, 66]], pilha_toras: [[-160, -46, 320, 70]], mesa_serra: [[-180, -50, 360, 88]], pedra_troca: [[-84, -34, 168, 56]],
  marco_mesa: [[-290, -86, 580, 170]], marco_irmas: [[-216, -34, 136, 104], [-34, -48, 118, 92], [130, -30, 104, 84]], marco_janela: [[-262, -56, 172, 106], [100, -48, 156, 100], [-100, -44, 206, 84]], marco_dedo: [[-112, -60, 224, 116]],
  carroca: [[-84, -34, 172, 66]], bar_pedra: [[-216, -62, 432, 124], [-30, 62, 190, 28]], roldana: [[-116, -52, 152, 96], [54, 6, 80, 44], [74, -64, 156, 66], [-208, -40, 72, 58]], curral: [[-216, -66, 432, 26], [-222, -66, 22, 118], [200, -66, 22, 118], [-216, 34, 160, 22], [74, 34, 142, 22], [74, -34, 84, 24]], mirante_pedra: [[-92, -44, 184, 92]],
  costela: [], carroca_enterrada: [[-98, -34, 240, 50]], estaca_azul: [[-13, -9, 26, 16]], bau_duna: [[-52, -26, 106, 32]], ferro_duna: [[-88, -26, 176, 30]], fardo_povo: [[-62, -34, 126, 44]], tenda_povo: [[-166, -96, 332, 104]], ninho: [[-150, 30, 300, 74], [-158, -70, 50, 150], [108, -70, 50, 150]],
};
Object.assign(CX, CX_FORA);
const SEM_BARRAR = ['canoa', 'laje_duna', 'lombo_duna', 'capim_alto', 'capim_seco', 'moita', 'mato_alto', 'poca', 'laco', 'escada_corda'];

// v60: a casa de barro vira casa da Arca: a cúpula e os panos ficam azuis, as paredes de barro ficam caiadas (o resto não muda)
const mistura = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t), AZUIS = [[22, 38, 62], [56, 100, 140], [120, 176, 190]], CAL = [[92, 84, 88], [214, 206, 190], [252, 248, 238]];
const doBarro = sobrado => (g, w, h, y0 = 0, y1 = h) => {   // y0 e y1: só uma faixa (as nítidas são tratadas aos poucos)
  const im = g.getImageData(0, y0, w, y1 - y0), d = im.data;
  for (let i = 0; i < d.length; i += 4) {
    const r = d[i], v = d[i + 1], b = d[i + 2], mx = Math.max(r, v, b), mn = Math.min(r, v, b); if (!d[i + 3] || mx < 74 || r < v || v < b || (mx - mn) / mx < 0.24) continue;
    const y = y0 + Math.floor(i / 4 / w), l = (r * 0.3 + v * 0.59 + b * 0.11) / 255, teto = sobrado ? y < h * 0.29 : y < h * 0.62, P = teto ? AZUIS : CAL, t = Math.min(1, l * 1.35);
    const c = t < 0.5 ? mistura(P[0], P[1], t * 2) : mistura(P[1], P[2], t * 2 - 1); d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2];
  }
  g.putImageData(im, 0, y0);
};
// peças que são outra com a cor trocada: [de onde, filtro]
export const TINGE = { veio_enxofre: ['veio_cobre', 'hue-rotate(-95deg) saturate(1.9) brightness(1.25)'], veio_bronze: ['veio_ferro', 'hue-rotate(14deg) saturate(1.5) brightness(1.2)'], veio_ceu: ['veio_ferro', 'saturate(.25) brightness(.62) contrast(1.35)'], capim_seco: ['capim_alto', 'sepia(.75) saturate(1.25) hue-rotate(-8deg) brightness(1.22)'], laje_rosa: ['laje_sal', 'sepia(.55) hue-rotate(-48deg) saturate(1.9)'],
  casa_azul: ['casa_cupula', doBarro(false)], casa_branca: ['casa_sobrado', doBarro(true)] };   // v60: as casas da Arca
export function tingePecas(cen, IMG) {
  for (const [n, [de, f]] of Object.entries(TINGE)) {
    const im = IMG[de], q = cen.pecas[de]; if (!im || !q || IMG[n]) continue;
    const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const g = c.getContext('2d'); if (typeof f === 'string') g.filter = f; g.drawImage(im, 0, 0); if (typeof f !== 'string') f(g, c.width, c.height);
    IMG[n] = c; cen.pecas[n] = { ...q };
  }
}
// v62: peças do Verde que ainda esperam o desenho. Enquanto o arquivo de cada uma não existe em arte/ (e em cenario.json), uma peça que
// já existe fica no lugar dela: [tamanho, pé, raio, [de onde, dx, dy, escala]..., filtro]. Quando o desenho chega, ele entra sozinho.
const PREDIO = [[480, 540], [240, 440], 0, [['predio_engolido', 0, 0, 1]]];
export const ESPERA = {
  predio_farmacia: PREDIO, predio_hotel: PREDIO, predio_bomba: [[520, 540], [260, 440], 0, [['predio_engolido', 0, 0, 1]]],
  arvore_mae: [[1200, 1330], [600, 1180], 0, [['arvore', 0, 0, 3]]], escada_corda: [[130, 500], [65, 470], 0, [['escada', 0, 0, 1]]],
  pedra_troca: [[260, 170], [130, 126], 0, [['banco_branco', 0, 0, 1]], 'sepia(.5) hue-rotate(40deg) brightness(.72)'], laco: [[200, 250], [100, 218], 0, [['arvore_queimada', 0, 0, 0.6]]],
  pilha_toras: [[400, 250], [200, 190], 0, [['pilha_trilhos', 0, 0, 1]], 'sepia(.7) saturate(1.3)'], toco: [[170, 120], [85, 92], 28, [['pedra_pequena', 0, 0, 1]], 'sepia(.8) brightness(.8)'],
  mesa_serra: [[460, 320], [230, 250], 0, [['bancada', 0, 20, 1.6]]], mato_alto: [[420, 250], [210, 214], 0, [['capim_alto', -110, -40, 1.3], ['capim_alto', 0, -46, 1.5], ['capim_alto', 110, -40, 1.3], ['capim_alto', -60, -6, 1.4], ['capim_alto', 64, -4, 1.4]]],
  poca: [[420, 210], [210, 120], 0, [['tanque', 0, 40, 0.8]], 'hue-rotate(-75deg) saturate(.8) brightness(.6)'], rede: [[290, 190], [145, 160], 0, [['esteira_sal', 0, 0, 1]]], quadro_chaves: [[230, 150], [115, 118], 0, [['prateleira', 0, 0, 1]]],
  poco_seco: [[352, 400], [176, 314], 64, [['poco', 0, 0, 1]], semAgua],
  // v64: as peças do Mar de Dunas (a lista para quem desenha está em docs/design/2026-12-23-dunas-e-sal-norte.md)
  estaca_azul: [[70, 220], [35, 200], 0, [['bandeirola', 0, 0, 0.9]], 'hue-rotate(190deg) saturate(1.5)'], laje_duna: [[430, 210], [215, 118], 0, [['laje_sal', 0, 12, 1.35]], 'sepia(1) saturate(1.1) hue-rotate(-12deg) brightness(.66)'],
  carroca_enterrada: [[320, 170], [160, 146], 0, [['carroca', 0, 30, 1]], enterra], bau_duna: [[130, 84], [65, 74], 0, [['bau_casa', 0, 18, 1]], enterra], ferro_duna: [[210, 150], [105, 122], 0, [['veio_ferro', 0, 14, 0.62]], 'saturate(.25) brightness(.7) hue-rotate(180deg)'],
  tenda_povo: [[416, 352], [208, 300], 0, [['tenda', 0, 0, 1]], 'hue-rotate(185deg) saturate(.75)'], fardo_povo: [[190, 190], [95, 160], 26, [['caixote', 0, 0, 1]], 'hue-rotate(185deg) saturate(.6)'],
  lombo_duna: [[720, 420], [360, 350], 0, [['pedra_grande', 0, 40, 2.1]], 'sepia(1) saturate(1.5) hue-rotate(-18deg) brightness(.5)'],
  estante_frascos: [[290, 270], [145, 232], 0, [['estante_util', 0, 0, 1.15]]], bomba_roda: [[420, 400], [210, 330], 0, [['maquina_parada', 0, 0, 0.85]]],
};
function semAgua(g, W, H) {   // o poço do posto abandonado: onde era água, areia
  const d = g.getImageData(0, 0, W, H), a = d.data, cx = W / 2; let n = 0;
  for (let y = H * 0.45 | 0; y < H; y++) for (let x = cx - 90 | 0; x < cx + 90; x++) { const i = (y * W + x) * 4; if (a[i + 3] && a[i + 2] > a[i] + 6 && a[i + 1] > a[i]) { const k = 0.45 + (a[i + 1] + a[i + 2]) / 420; a[i] = Math.min(255, 205 * k); a[i + 1] = Math.min(255, 152 * k); a[i + 2] = Math.min(255, 92 * k); n++; } }
  if (n) g.putImageData(d, 0, 0);
}
function enterra(g, W, H) {   // um monte de areia na frente do pé: tapa o corte da peça emprestada
  for (let x = 0; x < W; x += 2) { const u = x / W * 2 - 1, t = Math.round((1 - u * u) * H * 0.2 * (0.8 + 0.2 * Math.sin(x * 0.11)) + 2 * Math.sin(x * 0.37)); g.clearRect(x, H - 3, 2, 3); if (t < 5) { g.clearRect(x, H - t - 8, 2, t + 8); continue; } g.fillStyle = '#deaa66'; g.fillRect(x, H - t - 3, 2, t); g.fillStyle = '#f4cd90'; g.fillRect(x, H - t - 3, 2, 3); }
}
export const esperando = [];   // as que estão com peça emprestada agora (o teste mostra a lista)
export function emprestaPecas(cen, IMG) {
  for (const [n, [tam, pe, raio, de, filtro]] of Object.entries(ESPERA)) {
    if (cen.pecas[n]) continue;
    const c = document.createElement('canvas'); [c.width, c.height] = tam; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; if (typeof filtro === 'string') g.filter = filtro;
    for (const [q, dx, dy, k] of de) { const o = cen.pecas[q], im = IMG[q]; if (o && im) g.drawImage(im, Math.round(pe[0] + dx - o.pe[0] * k), Math.round(pe[1] + dy - o.pe[1] * k), Math.round(im.width * k), Math.round(im.height * k)); }
    if (typeof filtro === 'function') filtro(g, c.width, c.height);
    IMG[n] = c; cen.pecas[n] = { tam, pe, raio }; esperando.push(n);
  }
}
const CHAO = { sal: [[238, 234, 224], [178, 168, 160]] };
for (const R of REGIOES) CHAO[R.id] = [R.t[4], R.t[1]];
export function pintaRegiao(g, W, y0, y1, R) {   // a areia do pé, nas linhas de y0 a y1; devolve quantos pontos mudou
  const d = g.getImageData(0, y0, W, y1 - y0), a = d.data, [luz, som] = CHAO[R]; let n = 0;
  for (let i = 0; i < a.length; i += 4) { const q = a[i] === 0xd2 && a[i + 1] === 0xa8 && a[i + 2] === 0x72 ? luz : a[i] === 0x9b && a[i + 1] === 0x64 && a[i + 2] === 0x4d ? som : null; if (q) { a[i] = q[0]; a[i + 1] = q[1]; a[i + 2] = q[2]; n++; } }
  if (n) g.putImageData(d, 0, y0); return n;
}
export function montaTerras({ cen, IMG, MONTES, veios, MINERIO, W0, H0, noBranco }) {
  // até levaTudo() as contas são feitas na planta, com o mesmo sorteio de sempre; ali cada peça vai para onde a região dela está hoje
  const l = []; let nova = false, ref = null;   // ref: o lugar a que a peça pertence (vai junto com ele)
  // a areia em volta do pé das peças foi desenhada amarela: aqui ela pega a cor do chão de cada região (uma cópia por região)
  const TINTAS = new Map();
  const tinge = (nome, x, y) => {
    const im = IMG[nome], R = im && (noBranco(x, y, 1) ? 'sal' : ((nova ? regiaoEm : plantaEm)(x, y, 1) || {}).id); if (!R || R === 'dunas') return im;
    const k = nome + '#' + R; if (TINTAS.has(k)) return TINTAS.get(k);
    const c = document.createElement('canvas'), W = c.width = im.width, H = c.height = im.height, g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0);
    const n = pintaRegiao(g, W, 0, H, R);
    let r = im; if (n > 40) { c.src = k; r = c; }   // src: o nome que o jogo usa para lembrar da sombra de cada desenho
    TINTAS.set(k, r); return r;
  };
  const p = (nome, x, y, extra = {}) => {
    const q = cen.pecas[nome]; if (!q) return null;
    const c = { tipo: 'peca', nome, x: Math.round(x), y: Math.round(y), img: tinge(nome, x, y), ox: q.pe[0], oy: q.pe[1], raio: q.raio, ...(CX[nome] ? { caixas: CX[nome] } : {}), ...(SEM_BARRAR.includes(nome) ? { raio: 0 } : {}), ...extra };
    if (ref) c.ref = ref; l.push(c); return c;
  };
  const fechadas = [];   // dentro das muralhas nada se espalha
  const LV = Object.values(NA_PLANTA), novo = (x, y) => x > W0 - 200 || y > H0 - 200;
  const livre = (x, y, d) => x > 200 && y > 320 && x < 99800 && y < 67900 && !pertoDaEstrada(x, y, d + 90, TRECHOS0) && LV.every(L => Math.hypot(L.x - x, (L.y - y) * 1.2) > 900) && !fechadas.some(([a, b, c, e]) => x > a - 260 && x < c + 260 && y > b - 200 && y < e + 200) && PARADAS0.every(([a, b]) => Math.hypot(a - x, b - y) > 420);
  const quad = new Map(), Q = 400;   // para não pôr uma peça em cima da outra
  const cabe = (x, y, d) => { const i = Math.floor(x / Q), j = Math.floor(y / Q); for (let b = j - 1; b <= j + 1; b++) for (let a = i - 1; a <= i + 1; a++) for (const c of quad.get(a + ',' + b) || []) if (Math.hypot(c.x - x, (c.y - y) * 1.4) < d) return false; return true; };
  const anota = c => { if (!c) return; const k = Math.floor(c.x / Q) + ',' + Math.floor(c.y / Q); (quad.get(k) || quad.set(k, []).get(k)).push(c); };
  const sucata = (x, y, boa) => { const c = p('sucata', x, y, { usa: 'sucata', alcance: 105, n: MONTES.length, vazioDia: -1, brilho: rnd() * 3, ...(boa ? { boa: true } : {}) }); MONTES.push(c); return c; };
  const veio = (min, x, y) => { const c = p(MINERIO[min].img, x, y, { usa: 'veio', min, n: veios.length, carga: MINERIO[min].carga, alcance: 110 }); veios.push(c); return c; };

  // ---------- os lugares ----------
  const N = NA_PLANTA, roda = (L, itens) => { ref = L; itens.forEach(([nome, dx, dy, ex]) => anota(p(nome, L.x + dx, L.y + dy, ex))); ref = null; };
  roda(N.arca, [['portao_arca', 0, 0, { usa: 'portao', qual: 'arca', alcance: 200 }], ...[-3, -2, -1, 1, 2, 3].map(k => ['muro_branco', k * 470 + Math.sign(k) * 60, 0]), ['lampiao', -300, 110, { luz: true }], ['lampiao', 300, 110, { luz: true }]]);
  // as duas cidades fechadas: muralha em volta e os telhados aparecendo por cima. Por enquanto o portão não abre.
  const cerca = (L, muro, lado, larg, alto, passo, dentro) => {
    ref = L;
    for (let x = -larg + passo / 2; x <= larg; x += passo) p(muro, L.x + x, L.y - alto);
    for (const s of [-1, 1]) for (let y = L.y - alto + 200; y <= L.y + 40; y += 224) p(lado, L.x + s * (larg + 20), y, { caixas: [[-26, -226, 52, 228]] });
    for (const [nome, dx, dy, ex] of dentro) p(nome, L.x + dx, L.y + dy, ex || { caixas: [[-150, -120, 300, 200]] });
    fechadas.push([L.x - larg, L.y - alto, L.x + larg, L.y]); ref = null;
  };
  cerca(N.arca, 'muro_branco', 'muro_lado_branco', 1720, 2300, 470, [
    // v60: agora dá para entrar. A avenida, a fonte, o jardim, as três casas abertas e, no fundo, as naves empilhadas
    ['arca_naves', 0, -1740, { vao: 700 }], ['fonte', 0, -800, { usa: 'fonteA', alcance: 260 }],
    ['casa_branca', -1050, -430, {}], ['casa_azul', 1050, -430, {}], ['casa_azul', 1120, -1160, {}], ['casa_branca', -1300, -1640, {}], ['casa_azul', -1000, -1700, {}], ['casa_branca', 1250, -1720, {}], ['casa_azul', -1480, -480, {}], ['casa_azul', 1500, -480, {}], ['casa_branca', 540, -390, {}], ['casa_azul', -560, -400, {}],
    ...[[-1420, -1230], [-1190, -1230], [-820, -1230], [-1420, -850], [-1190, -850], [-820, -850]].map(([a, b]) => ['jardim', a, b, {}]), ['estatua', -1057, -1030, {}], ['banco_branco', -1330, -1035, {}], ['banco_branco', -760, -1035, {}],
    ...[[-1540, -1040], [-590, -1300], [-590, -780], [270, -1500], [-270, -1500], [330, -90], [-330, -90]].map(([a, b]) => ['palmeira_vaso', a, b, {}]), ['banco_branco', -330, -610, {}], ['banco_branco', 330, -610, {}], ['estatua', 440, -1330, {}], ['estatua', -440, -1330, {}], ['jardim', 760, -700, {}], ['jardim', 760, -1000, {}],
    ...[[-215, -360], [215, -360], [-440, -760], [440, -760], [-215, -1190], [215, -1190], [-700, -600], [860, -560], [860, -1250], [-700, -1450]].map(([a, b]) => ['poste_ouro', a, b, { luz: true, dl: [0, -170], raioLuz: 250 }])]);
  l.push({ tipo: 'ponto', x: N.arca.x, y: N.arca.y - 1590, usa: 'escadaria', alcance: 150 });
  for (const [casa, dx, dy] of [['galeria', -1010, -375], ['cura', 1020, -375], ['banhos', 1090, -1105]]) l.push({ tipo: 'ponto', x: N.arca.x + dx, y: N.arca.y + dy, usa: 'entrar', casa, alcance: 110 });
  cerca(N.forte, 'muro_forte', 'muro_lado_ferro', 1700, 2100, 480, [
    // v59: agora dá para entrar. O pátio no meio, o quartel no fundo, a fundição de um lado e os depósitos do outro
    ['galpao', 0, -1580], ['galpao', -1200, -620], ['chamine', -1330, -1180], ['chamine', -1060, -1210], ['fornalha', -1190, -1500, {}], ['bigorna', -930, -1380, {}],
    ['galpao', 1180, -1350], ['pilha_trilhos', 1130, -880, {}], ['pilha_trilhos', 1210, -760, {}], ['pilha_ferro', 760, -1480, {}], ['pilha_ferro', 880, -1400, {}], ['vagoneta', 660, -640, {}], ['vagoneta', 900, -600, {}],
    ['bandeira_ferrugem', -250, -1430, {}], ['bandeira_ferrugem', 250, -1430, {}], ['caixote', 1330, -300, {}], ['caixote', 1270, -250, {}], ['barril', 1390, -240, {}], ['tenda', -700, -330, {}],
    ...[[-420, -560], [420, -560], [-420, -1200], [430, -1200], [1500, -420], [-1500, -300]].map(([a, b]) => ['lampiao', a, b, { luz: true }])]);
  l.push({ tipo: 'ponto', x: N.forte.x, y: N.forte.y - 1470, usa: 'entrar', casa: 'quartel', alcance: 130 });
  roda(N.debaixo, [['tenda', -300, 60], ['tenda', 240, -40], ['barco', -20, -200], ['varal', 60, 180, { caixas: [[-76, -6, 12, 12], [64, -6, 12, 12]] }], ['caixote', -160, 200], ['barril', 330, 170], ['lampiao', 0, 40, { luz: true }]]);
  roda(N.porto, [['cais', -260, -120], ['cais', 200, -160], ['barco', 40, 160], ['ancora', -420, 200], ['casa_chapa', 640, -200, { caixas: [[-210, -146, 420, 280]] }], ['caixote', -90, 30], ['barril', -40, 60]]);
  roda(N.almirante, [['almirante', 0, 0, { caixas: [[-370, -70, 740, 110]] }], ['ancora', -560, 170], ['barco', 640, -240]]);
  roda(N.forte, [['portao_forte', 0, 0, { usa: 'portao', qual: 'forte', alcance: 200 }], ...[-3, -2, -1, 1, 2, 3].map(k => ['muro_forte', k * 486 + Math.sign(k) * 10, 0]), ['bandeira_ferrugem', -330, 130], ['bandeira_ferrugem', 330, 130], ['lampiao', -190, 130, { luz: true }], ['lampiao', 190, 130, { luz: true }]]);
  roda(N.ferrovelho, [[-420, -200], [60, -260], [480, -80], [-200, 180], [300, 260], [-620, 90]].map(([x, y], i) => [i % 2 ? 'ferro_velho2' : 'ferro_velho', x, y]));
  roda(N.forja, [['chamine', -260, -120], ['chamine', 260, -150], ['galpao', 0, 60, { caixas: [[-250, -150, 500, 290]] }], ['escoria', -480, 160], ['escoria', 470, 200], ['ferro_velho', 640, -60]]);
  roda(N.queimada, [[-420, -120], [40, -240], [460, -60], [-180, 220], [330, 280]].map(([x, y]) => ['casa_queimada', x, y]).concat([['arvore_queimada', 170, 40], ['arvore_queimada', -640, 160], ['poco', 60, 100, { usa: 'poco', alcance: 120, seco: true }]]));
  roda(N.farol, [['pilar_sal', -430, -100], ['farol', 40, 0, { caixas: [[-320, -44, 116, 78], [-190, -40, 490, 70]] }], ['pilar_sal2', 460, 90]]);
  roda(N.minafunda, [['boca_mina', 0, -60, { caixas: [[-84, -52, 168, 104], [-200, -78, 66, 34]] }], ['barricada', -400, 150, { caixas: [[-92, -26, 176, 40]] }], ['monte_sal', 330, 60], ['monte_sal', -330, -160], ['caixote', 120, 160], ['lampiao', -60, 120, { luz: true }]]);
  roda(N.ninho, [['ninho', 0, 0], ['paredao', -420, -260], ['paredao2', 60, -360], ['paredao', 480, -240], ['ossada', -340, 190, { chao: true }], ['ossos_bicho', 260, 220, { chao: true }], ['ossos_bicho', -60, 260, { chao: true }]]);
  roda(N.passagem, [['arco_pedra', 0, 0], ['agulha', -470, -120], ['agulha', 470, 160]]);
  roda(N.vilapedra, [['casa_rocha', -430, -240], ['casa_rocha', 20, -300], ['casa_rocha', 470, -230], ['poco', 40, 60, { usa: 'poco', alcance: 120 }], ['tenda', -470, 160], ['varal', 330, 120, { caixas: [[-76, -6, 12, 12], [64, -6, 12, 12]] }], ['lampiao', -160, 0, { luz: true }], ['lampiao', 230, -20, { luz: true }], ['barril', 130, -110], ['caixote', -250, -60], ['cacto', 620, 40]]);
  roda(N.covil, [['tenda', -330, -90], ['tenda', 290, -120], ['tenda', 40, -260], ['bandeira_bando', -120, -110], ['barricada', -480, 160, { caixas: [[-92, -26, 176, 40]] }], ['barricada', 420, 190, { caixas: [[-92, -26, 176, 40]] }], ['jaula', 210, 90, { caixas: [[-54, -40, 108, 46]] }], ['caixote', -200, 60], ['barril', -160, 90], ['lampiao', 0, 40, { luz: true }]]);
  roda(N.mosteiro, [['casa_cupula', 0, -120, { caixas: [[-200, -150, 400, 280]] }], ['ruina_sino', -480, 60, { caixas: [[-94, -20, 40, 34], [54, -20, 40, 34]] }], ['poco', 340, 150, { usa: 'poco', alcance: 120 }], ['pedra_vento', 560, -160], ['lampiao', -210, 160, { luz: true }], ['lampiao', 210, 160, { luz: true }]]);
  roda(N.maquinas, [['maquina_parada', -330, -80], ['maquina_parada', 380, 40], ['ferro_velho', 20, -260], ['para_raio', 40, 180], ['para_raio', -640, 60]]);
  roda(N.torre, [['para_raio', -500, 100], ['para_raio', 480, 60], ['para_raio', -200, 300], ['para_raio', 240, 320], ['vidro_raio', -330, 180], ['vidro_raio', 330, 220], ['vidro_raio', 20, 240], ['maquina_parada', 0, -220]]);
  roda(N.engolida, [[-560, -260], [-20, -340], [520, -240], [-320, 220], [360, 260]].map(([x, y]) => ['predio_engolido', x, y]).concat([[-120, -20], [150, -30], [-130, 330], [110, 400], [660, 90]].map(([x, y]) => ['coluna_hera', x, y])));
  roda(N.trepadeira, [['coluna_hera', -190, 0], ['coluna_hera', 190, 0], ['ruina_escada', 0, -90, { caixas: [[-122, -14, 238, 28]] }], ['arvore', -380, -120], ['arvore', 400, -90], ['moita', -70, 120], ['moita', 120, 150]]);
  for (let i = 0; i < 46; i++) { const a = i / 46 * 6.283, k = ent(1.08, 1.4); anota(p(['capim_alto', 'moita', 'capim_alto', 'arvore2'][i % 4], LAGO0.x + Math.cos(a) * LAGO0.rx * k, LAGO0.y + Math.sin(a) * LAGO0.ry * k * (Math.sin(a) > 0 ? 1.15 : 1))); }
  roda(N.perdida, [[-420, -60], [-60, -200], [330, -40], [60, 190]].map(([x, y]) => ['carroca', x, y]).concat([['ossos_bicho', -230, 110, { chao: true }], ['ossos_bicho', 210, 90, { chao: true }], ['ossos_bicho', 480, 160, { chao: true }], ['caixote', -130, 30], ['bandeira_guilda', 110, 20]]));
  roda(N.abandonado, [['casa_chapa', -60, -120, { caixas: [[-210, -146, 420, 280]] }], ['poco', 330, 90, { usa: 'poco', alcance: 120, seco: true }], ['barril', 220, -20], ['caixa_dagua', -430, -60], ['carroca', 200, 270]]);
  roda(N.osso, [['costela', 0, 0], ['costela', 470, 90], ['ossada', -470, 120, { chao: true }]]);
  // as riquezas: longe de tudo, cada uma com o seu perigo por perto
  for (const [m, x, y, n] of [['ferro', 82000, 15500, 5], ['enxofre', 83300, 14300, 4], ['salRosa', 47000, 14400, 5], ['cobre', 53500, 37600, 7], ['ferroCeu', 76000, 61500, 3], ['vidroRaio', 86500, 43500, 5], ['bronze', 38500, 60500, 4], ['ferro', 70500, 15200, 4]])
    for (let i = 0; i < n; i++) { const a = i * 2.4, d = 120 + i * 95, vx = x + Math.cos(a) * d, vy = y + Math.sin(a) * d * 0.7; anota(veio(m, vx, vy)); }
  for (const [x, y, n] of [[38500, 60500, 4], [69500, 13900, 6], [83500, 45100, 3], [62500, 60600, 3], [9500, 49700, 3], [28000, 60700, 3]])
    for (let i = 0; i < n; i++) { const a = i * 2.1 + 0.7, d = 230 + i * 70; anota(sucata(x + Math.cos(a) * d, y + Math.sin(a) * d * 0.7, true)); }
  // as paradas de estrada: água e uma sombra
  const parada = ([x, y], i) => { ref = nova ? null : { x, y }; const s = i % 2 ? 1 : -1;
    anota(p('poco', x + 190 * s, y - 170, { usa: 'poco', alcance: 120 })); anota(p('tenda', x - 160 * s, y - 230)); anota(p('lampiao', x + 60 * s, y - 150, { luz: true })); anota(p(i % 3 ? 'barril' : 'caixote', x - 20 * s, y - 210)); ref = null; };
  PARADAS0.forEach(parada);

  // ---------- os Cânions: cristas de paredão com corredores entre elas ----------
  const C = PLANTA[1];
  for (let j = 0, y = C.y - C.ry; y < C.y + C.ry; y += 1050, j++) for (let x = C.x - C.rx + ent(0, 300), falha = 0; x < C.x + C.rx; x += 430) {
    if (falha > 0) { falha--; continue; }
    if (rnd() < 0.17) { falha = 1 + (rnd() < 0.4 ? 1 : 0); continue; }   // o vão por onde se passa de um corredor ao outro
    const yy = y + Math.sin(x * 0.0011 + j * 1.7) * 230 + Math.sin(x * 0.0031 + j) * 90;
    if (!naPlanta('canions', x, yy, 0.93) || !livre(x, yy, 280)) continue;
    anota(p(rnd() < 0.62 ? 'paredao' : 'paredao2', x, yy));
  }
  // ---------- o que cada região espalha ----------
  const solta = (R, tab, n) => { const tot = tab.reduce((s, t) => s + t[1], 0);
    for (let i = 0, t = 0; i < n && t < n * 6; t++) {
      const a = rnd() * 6.283, d = Math.sqrt(rnd()) * 0.97, x = R.x + Math.cos(a) * R.rx * d, y = R.y + Math.sin(a) * R.ry * d;
      let v = rnd() * tot, k = 0; while ((v -= tab[k][1]) > 0) k++;
      const [nome, , esp, ex] = tab[k]; if (!livre(x, y, 60) || !cabe(x, y, esp)) continue;
      anota(p(nome, x, y, ex ? { ...ex } : {})); i++;
    } };
  const galho = { usa: 'galho', alcance: 95, galhoDia: -1 }, chao = { chao: true };
  const [cinzas, canions, tempestade, baia, verde, dunas] = PLANTA;
  solta(cinzas, [['arvore_queimada', 5, 260], ['escoria', 4, 260], ['ferro_velho', 0.8, 700], ['ferro_velho2', 0.6, 800], ['casa_queimada', 0.5, 1100], ['chamine', 0.3, 900], ['pedra_pequena', 2, 160], ['ossos_bicho', 0.6, 300, chao]], 520);
  solta(canions, [['pedra_rubra', 5, 240], ['agulha', 1.4, 420], ['cacto', 4, 200], ['arbusto', 3, 160, galho], ['arco_pedra', 0.25, 1300], ['ossos_bicho', 0.6, 300, chao]], 380);
  solta(tempestade, [['pedra_vento', 5, 300], ['vidro_raio', 2, 340], ['para_raio', 0.6, 900], ['pedra_pequena', 2, 160], ['maquina_parada', 0.25, 1500]], 380);
  solta(baia, [['coral', 5, 240, { usa: 'colhe', oque: 'madreperola', alcance: 115 }], ['barco', 1.4, 620], ['ancora', 0.7, 500], ['mastro', 0.7, 500], ['cais', 0.4, 1100], ['sal', 2, 200, chao], ['arbusto', 2, 180, galho], ['ossos_bicho', 1, 300, chao]], 480);
  solta(verde, [['arvore', 5, 250], ['arvore2', 5, 210, { usa: 'colhe', oque: 'madeira', alcance: 100 }], ['capim_alto', 9, 110], ['moita', 6, 120, { usa: 'colhe', oque: 'remedio', alcance: 95 }], ['coluna_hera', 0.8, 420], ['predio_engolido', 0.3, 1400]], 900);
  solta(dunas, [['pedra_pequena', 2, 300], ['ossos_bicho', 2, 400, chao], ['arbusto', 1, 300, galho], ['pedra_vento', 0.7, 700]], 130);
  solta({ x: 48500, y: 10200, rx: 7000, ry: 7600 }, [['pilar_sal', 3, 300], ['pilar_sal2', 3, 300], ['monte_sal', 4, 260], ['sal', 3, 200, chao]], 260);
  // o deserto aberto entre uma região e outra
  const TAB = [['pedra_pequena', 4, 200], ['arbusto', 6, 180, galho], ['pedra_grande', 2, 320], ['cacto', 1, 300], ['ossos_bicho', 0.5, 400, chao], ['palmeira', 0.15, 900]], tot = TAB.reduce((s, t) => s + t[1], 0);
  for (let i = 0, t = 0; i < 1500 && t < 9000; t++) {
    const x = ent(300, 99700), y = ent(400, 67800);
    if (!novo(x, y) || PLANTA.some(R => naPlanta(R.id, x, y, 1)) || noBranco(x, y, 1) || !livre(x, y, 60)) continue;
    let v = rnd() * tot, k = 0; while ((v -= TAB[k][1]) > 0) k++;
    const [nome, , esp, ex] = TAB[k]; if (!cabe(x, y, esp)) continue;
    anota(p(nome, x, y, ex ? { ...ex } : {})); i++;
  }
  // montes de sucata comuns, soltos nas regiões de gente
  for (const R of [cinzas, baia, tempestade, canions]) for (let i = 0, t = 0; i < 6 && t < 200; t++) { const a = rnd() * 6.283, d = Math.sqrt(rnd()) * 0.9, x = R.x + Math.cos(a) * R.rx * d, y = R.y + Math.sin(a) * R.ry * d; if (livre(x, y, 80) && cabe(x, y, 260)) { anota(sucata(x, y)); i++; } }

  // ---------- v59: as Cinzas ganham gente (depois de tudo espalhado, para não mudar o lugar de nada) ----------
  { const m = l.find(c => c.nome === 'muro_forte' && Math.abs(c.x - N.forte.x - 3 * 486 - 10) < 3), q = cen.pecas.muro_rombo;
    if (m && q) Object.assign(m, { nome: 'muro_rombo', img: tinge('muro_rombo', m.x, m.y), ox: q.pe[0], oy: q.pe[1], usa: 'rombo', alcance: 135 });
    const some = ['arvore_queimada', 'escoria', 'pedra_pequena', 'ferro_velho', 'ferro_velho2', 'casa_queimada', 'chamine', 'ossos_bicho'];
    for (let i = l.length - 1; i >= 0; i--) if (some.includes(l[i].nome) && Math.hypot(l[i].x - N.forja.x, l[i].y - N.forja.y) > 800 && noComboio(l[i].x, l[i].y, 190)) l.splice(i, 1);
    for (const [nome, dx, dy] of [['fornalha', -560, 360], ['bigorna', -400, 420], ['pilha_trilhos', 330, 330], ['vagoneta', 40, 330], ['pilha_ferro', 640, 330]]) p(nome, N.forja.x + dx, N.forja.y + dy);
    for (const [nome, dx, dy, ex] of [['canteiro', -120, 420], ['canteiro', 90, 440], ['canteiro', -20, 520], ['lampiao', -330, 390, { luz: true }]]) p(nome, N.queimada.x + dx, N.queimada.y + dy, ex || {});
    for (const [nome, dx, dy, ex] of [['tenda', -100, 30], ['caixote', 130, 60], ['lampiao', 170, 130, { luz: true }]]) p(nome, N.ferrovelho.x + dx, N.ferrovelho.y + dy, ex || {}); }

  // ---------- v60: Os de Baixo viram uma rua de zinco, e o carro da água (que só aparece das dez às três) ----------
  for (const [nome, dx, dy, ex] of [['barraco1', -590, 60], ['barraco2', 420, -200], ['barraco3', -340, -230], ['barraco1', 90, -400], ['barraco2', -640, -330], ['barraco3', 640, 130], ['barraco3', 540, -480], ['barraco2', -260, -560], ['varal', -420, 330, { caixas: [[-76, -6, 12, 12], [64, -6, 12, 12]] }], ['caixote', 480, 60], ['barril', -430, 130], ['lampiao', -260, 250, { luz: true }], ['lampiao', 430, 330, { luz: true }], ['carro_agua', 170, 480, { alcance: 190, oculto: true, vai: true }]]) p(nome, N.debaixo.x + dx, N.debaixo.y + dy, ex || {});
  for (const [nome, dx, dy, ex] of [['tenda', 60, 210], ['caixote', 180, 280], ['lampiao', -70, 270, { luz: true }]]) p(nome, N.porto.x + dx, N.porto.y + dy, ex || {});
  p('lampiao', N.almirante.x + 230, N.almirante.y + 130, { luz: true });

  // ---------- v62: O Verde ganha gente (no fim, como sempre: nada do que já existia muda de sorteio) ----------
  { const mato = ['arvore', 'arvore2', 'moita', 'capim_alto', 'coluna_hera', 'predio_engolido'];
    const limpa = (x, y, r, ry = r * 0.8, some = mato) => { const fora = []; for (let i = l.length - 1; i >= 0; i--) { const c = l[i]; if (some.includes(c.nome) && ((c.x - x) / r) ** 2 + ((c.y - y) / ry) ** 2 < 1) fora.push(...l.splice(i, 1)); } return fora; };
    // a cidade engolida: três dos prédios ganham porta
    for (const [dx, dy, nome, casa, px] of [[-560, -260, 'predio_farmacia', 'farmacia', 0], [-20, -340, 'predio_hotel', 'hotel', 0], [520, -240, 'predio_bomba', 'bomba', -30]]) {
      const x = N.engolida.x + dx, y = N.engolida.y + dy, c = l.find(c => c.nome === 'predio_engolido' && c.x === x && c.y === y), q = cen.pecas[nome];
      if (c) Object.assign(c, { nome, img: tinge(nome, x, y), ox: q.pe[0], oy: q.pe[1], caixas: CX[nome] });
      l.push({ tipo: 'ponto', x: x + px, y: y + 106, usa: 'entrar', casa, alcance: 110 });
    }
    // a Trepadeira: a árvore-mãe toma o lugar das colunas; a escada só aparece para quem é querido (verde.js)
    limpa(N.trepadeira.x, N.trepadeira.y, 470, 300, [...mato, 'ruina_escada']);
    p('arvore_mae', N.trepadeira.x, N.trepadeira.y - 40, { vao: 720 }); p('escada_corda', N.trepadeira.x - 215, N.trepadeira.y + 95, { usa: 'entrar', casa: 'copa', alcance: 125, oculto: true });
    limpa(TROCA0.x, TROCA0.y, 230, 170); p('pedra_troca', TROCA0.x, TROCA0.y, { usa: 'trocaV', alcance: 130 });
    for (const [dx, dy] of [[-170, 40], [180, 20], [-120, -90], [130, -100]]) p('moita', TROCA0.x + dx, TROCA0.y + dy);
    // a serraria: a clareira aberta a machado, com os tocos onde havia árvore
    limpa(SERRA0.x, SERRA0.y + 60, 640, 520);
    for (const c of limpa(SERRA0.x, SERRA0.y + 60, 1250, 980)) if (c.nome.startsWith('arvore')) p('toco', c.x, c.y);
    for (const [nome, dx, dy, ex] of [['mesa_serra', 40, 20], ['pilha_toras', -430, -150], ['pilha_toras', -470, -20], ['pilha_toras', 480, -90], ['pilha_toras', 470, 330], ['tenda', -230, -330], ['tenda', 170, -380], ['carroca', -420, 330], ['caixote', 330, -250], ['barril', 270, -230], ['lampiao', -190, 110, { luz: true }], ['lampiao', 290, 130, { luz: true }],
      ['toco', -90, 260], ['toco', 170, 300], ['toco', -260, 200], ['toco', 60, 480], ['toco', -330, 520]]) p(nome, SERRA0.x + dx, SERRA0.y + dy, ex || {});
    // os laços da serra, no caminho dos bichos
    for (const [x, y] of [[SERRA0.x - 1500, SERRA0.y + 900], [SERRA0.x + 1450, SERRA0.y + 1300], [SERRA0.x - 200, SERRA0.y + 2300], [10900, 53300], [14500, 57600]]) { limpa(x, y, 170); p('laco', x, y); }
    // o Seu Remanso na beira do lago, e os pontos de onde dá para lançar
    limpa(LAGO0.x + 420, LAGO0.y + LAGO0.ry + 110, 330, 170);
    for (const [nome, dx, dy, ex] of [['tenda', 560, 60], ['caixote', 440, 130], ['barco', 90, 130], ['lampiao', 250, 150, { luz: true }]]) p(nome, LAGO0.x + dx, LAGO0.y + LAGO0.ry + dy, ex || {});
    for (const a of [0.45, 0.95, 1.31, 1.83, 2.35, 2.9]) l.push({ tipo: 'ponto', x: Math.round(LAGO0.x + Math.cos(a) * (LAGO0.rx + 20)), y: Math.round(LAGO0.y + Math.sin(a) * (LAGO0.ry + 20)), usa: 'pesca', alcance: 105 });
    // a água parada e o mato alto, que esconde
    const poca = { usa: 'pocaV', alcance: 150, chao: true };
    for (const [dx, dy] of [[250, 60], [-430, 0], [760, 20]]) p('poca', N.engolida.x + dx, N.engolida.y + dy, { ...poca });
    for (const [dx, dy] of [[-740, 120], [20, 200], [560, 130], [860, -200]]) p('mato_alto', N.engolida.x + dx, N.engolida.y + dy);
    for (const [x, y] of [[N.trepadeira.x - 620, N.trepadeira.y + 260], [N.trepadeira.x + 640, N.trepadeira.y + 180], [SERRA0.x - 760, SERRA0.y + 560], [SERRA0.x + 800, SERRA0.y + 420]]) p('mato_alto', x, y);
    solta(verde, [['mato_alto', 9, 300], ['poca', 1.4, 420, poca]], 110); }

  // ---------- v64: o Mar de Dunas. Tudo o que o vento move já está aqui, escondido: dunas.js só mostra e esconde ----------
  // v65: a porta caída do farol, a boca da mina e, longe dela, a rachadura por onde se sai agachado
  l.push({ tipo: 'ponto', x: N.farol.x - 222, y: N.farol.y + 62, usa: 'entrar', casa: 'farolD', alcance: 120 }, { tipo: 'ponto', x: N.minafunda.x, y: N.minafunda.y + 30, usa: 'entrar', casa: 'mina1', alcance: 130 }, { tipo: 'ponto', x: N.minafunda.x + 640, y: N.minafunda.y + 430, usa: 'frestaF', alcance: 100 });
  for (const [dx, dy] of [[590, 396], [700, 402]]) p('monte_sal', N.minafunda.x + dx, N.minafunda.y + dy);
  { const D = N.perdida, vai = { vai: true, oculto: true };   // vai: escondida, não barra ninguém
    for (const c of l) if (c.nome === 'carroca' && Math.hypot(c.x - D.x, c.y - D.y) < 700) Object.assign(c, { usa: 'dunaV', alcance: 150, duna: 'carroca', fixa: true, vai: true });
    for (const c of l) if (c.nome === 'poco' && Math.hypot(c.x - N.abandonado.x, c.y - N.abandonado.y) < 700) { const q = cen.pecas.poco_seco; Object.assign(c, { usa: 'pocoD', nome: 'poco_seco', img: IMG.poco_seco, ox: q.pe[0], oy: q.pe[1] }); }
    l.push({ tipo: 'ponto', x: N.abandonado.x + 7, y: N.abandonado.y + 44, usa: 'entrar', casa: 'postoD', alcance: 120 }, { tipo: 'ponto', x: N.osso.x + 40, y: N.osso.y + 40, usa: 'ossoD', alcance: 190 });
    ESTACAS0.forEach(([x, y], i) => p('estaca_azul', x, y, { ...vai, duna: 'estaca', n: i, usa: 'estacaD', alcance: 90 }));
    for (const [x, y] of LAJES0) p('laje_duna', x, y, { chao: true, laje: true });
    POVO0.forEach(([x, y], k) => { for (const [nome, dx, dy, ex] of [['tenda_povo', -330, -70], ['tenda_povo', 40, -190], ['tenda_povo', 390, -50], ['fogueira', 20, 60, { luz: false, fogo: false }], ['fardo_povo', 250, 60, { usa: 'fardoD', alcance: 105 }], ['fardo_povo', -160, 40]]) p(nome, x + dx, y + dy, { ...vai, parada: k, ...ex }); });
    // os lugares do vento: sorteados uma vez, sempre os mesmos
    let s = 64; const h = () => ((s = (s * 48271) % 2147483647) / 2147483647), R = PLANTA.find(r => r.id === 'dunas'), ja = [], TIPOS = ['carroca', 'bau', 'ossada', 'ferro', 'bau', 'ossada'], PECA = { carroca: 'carroca_enterrada', bau: 'bau_duna', ossada: 'ossada', ferro: 'ferro_duna' };
    for (let i = 0; i < 4000 && ja.length < 48; i++) {
      const a = h() * 6.283, d = Math.sqrt(h()) * 0.9, x = R.x + Math.cos(a) * R.rx * d, y = R.y + Math.sin(a) * R.ry * d;
      if (!livre(x, y, 80) || ja.some(([a, b]) => Math.hypot(a - x, b - y) < 1500) || [...POVO0, ...LAJES0, ...ESTACAS0].some(([a, b]) => Math.hypot(a - x, b - y) < 520) || l.some(c => Math.abs(c.x - x) < 320 && Math.abs(c.y - y) < 260)) continue;
      const t = TIPOS[ja.length % TIPOS.length]; ja.push([x, y]); p(PECA[t], x, y, { ...vai, chao: false, duna: t, usa: 'dunaV', alcance: t === 'carroca' ? 150 : 115 });
    } }

  { const q = cen.pecas.poco_seco; for (const c of l) if (c.nome === 'poco' && c.seco && Math.hypot(c.x - N.queimada.x, c.y - N.queimada.y) < 700) Object.assign(c, { nome: 'poco_seco', img: IMG.poco_seco, ox: q.pe[0], oy: q.pe[1] }); }   // seco também no desenho
  // ---------- v68: marcas no cenário (segredo.js) ----------
  for (const [nome, x, y, ex] of pecasDeLonge(N)) p(nome, x, y, ex);
  { const c = document.createElement('canvas'), g = c.getContext('2d'); c.width = 70; c.height = 150;   // o pé do muro da Arca: mancha escura que escorre e capim onde devia ser só sal
    for (let i = 0; i < 150; i += 2) { const w = 18 + Math.sin(i * 0.09) * 9 + (i * 37 % 11); g.fillStyle = 'rgba(58,62,58,.42)'; g.fillRect(0, i, w, 2); if (i % 6 === 0) { g.fillStyle = 'rgba(90,120,130,.5)'; g.fillRect(4, i, w * 0.5, 2); } }
    for (let i = 0; i < 26; i++) { const x = 6 + i * 23 % 34, y = 8 + i * 41 % 134; g.fillStyle = ['#4e6a34', '#6e8a44', '#3c5428'][i % 3]; g.fillRect(x, y, 2, 7); g.fillRect(x + 3, y + 2, 2, 5); g.fillRect(x - 3, y + 3, 2, 4); }
    const m = sinaisDeLonge(N)[0]; l.push({ tipo: 'peca', nome: 'mancha', chao: true, raio: 0, img: c, x: m[1] - 14, y: m[2], ox: 0, oy: 80 }); }
  for (const [sinal, x, y, alcance, dica, quem] of sinaisDeLonge(N)) l.push({ tipo: 'ponto', x, y, usa: 'sinal', sinal, alcance, dica, quem });
  // ---------- v73: cada coisa vai para onde a região dela está hoje ----------
  for (const c of l) { const [dx, dy] = desloca(...(c.ref ? [c.ref.x, c.ref.y] : [c.x, c.y])); c.x += dx; c.y += dy; delete c.ref; }
  for (const f of fechadas) { const [dx, dy] = desloca((f[0] + f[2]) / 2, f[3]); f[0] += dx; f[1] += dy; f[2] += dx; f[3] += dy; }
  nova = true;
  { const LN = Object.values(LUGARES_NOVOS), miudo = ['pedra_pequena', 'arbusto', 'pedra_grande', 'cacto', 'ossos_bicho', 'palmeira', 'arvore', 'arvore2', 'capim_alto', 'moita', 'mato_alto', 'coral', 'barco', 'ancora', 'mastro', 'cais', 'pedra_vento', 'vidro_raio', 'arvore_queimada', 'escoria', 'agulha', 'pedra_rubra', 'poca', 'coluna_hera'];
    const passa = (x, y, d) => pertoDaEstrada(x, y, d) || PARADAS_LONGE.some(([a, b]) => Math.hypot(a - x, b - y) < 460);
    for (let i = l.length - 1; i >= 0; i--) if (miudo.includes(l[i].nome) && !l[i].duna && passa(l[i].x, l[i].y, 120)) l.splice(i, 1);   // o que ficou no meio de um trecho novo de estrada
    quad.clear(); for (const c of l) if (c.tipo === 'peca') anota(c);
    PEDAGIOS.forEach((P, i) => {   // a beira da estrada conta antes de alguém falar: bandeira, barricada, carroça que não pagou
      const s = i % 2 ? 1 : -1, em = (d, dy) => [P.x + P.nx * d * s, P.y + P.ny * d * s * 0.8 + dy];
      p('bandeira_bando', ...em(190, -60), { trecho: i, de: 'bando' }); p('bandeira_ferrugem', ...em(190, -60), { trecho: i, de: 'ferrugem', oculto: true }); p('barricada', ...em(330, 70), { caixas: [[-92, -26, 176, 40]] }); p('carroca', ...em(-360, 40)); p('ossada', ...em(-230, 210));
    });
    PARADAS_LONGE.forEach((q, i) => parada(q, i + PARADAS0.length));
    // a areia entre uma região e outra, no mesmo ralo de antes. No grande deserto do meio, mais ralo ainda
    const G = REGIOES.find(r => r.id === 'verde'), solto = (x, y) => x > 300 && y > 400 && x < 199700 && y < 119800 && (x > 57800 || y > 28200 || x > 40200 && y > 21200) && !REGIOES.some(R => naRegiao(R.id, x, y, 1.02)) && !noBranco(x, y, 1) && !pertoDaEstrada(x, y, 150) && LN.every(L => Math.hypot(L.x - x, (L.y - y) * 1.2) > 900) && !fechadas.some(([a, b, c, e]) => x > a - 260 && x < c + 260 && y > b - 200 && y < e + 200) && PARADAS.every(([a, b]) => Math.hypot(a - x, b - y) > 420);
    const joga = (T, x, y) => { let v = rnd() * T.reduce((s, t) => s + t[1], 0), k = 0; while ((v -= T[k][1]) > 0) k++; const [nome, , esp, ex] = T[k]; if (cabe(x, y, esp)) anota(p(nome, x, y, ex ? { ...ex } : {})); };
    for (let i = 0; i < 7000; i++) { const x = ent(300, 199700), y = ent(400, 119800); if (solto(x, y) && !(((x - VAZIO.x) / VAZIO.rx) ** 2 + ((y - VAZIO.y) / VAZIO.ry) ** 2 < 1 && rnd() < 0.55)) joga(TAB, x, y); }
    // a beirada do Verde: areia, capim seco, moita, árvore baixa e só então a mata
    const LONGE_V = [['capim_seco', 7, 170], ['arbusto', 3, 200, galho], ['pedra_pequena', 1, 220]], MEIO_V = [['capim_seco', 7, 130], ['moita', 2, 190, { usa: 'colhe', oque: 'remedio', alcance: 95 }], ['arbusto', 2, 170, galho]], PERTO_V = [['capim_alto', 5, 120], ['moita', 5, 140, { usa: 'colhe', oque: 'remedio', alcance: 95 }], ['arvore2', 3, 230, { usa: 'colhe', oque: 'madeira', alcance: 100 }]];
    for (let i = 0; i < 4200; i++) { const a = rnd() * 6.283, k = 1.02 + rnd() * 0.8, x = G.x + Math.cos(a) * G.rx * k, y = G.y + Math.sin(a) * G.ry * k; if (rnd() < 1.25 - (k - 1) * 1.1 && solto(x, y)) joga(k < 1.18 ? PERTO_V : k < 1.45 ? MEIO_V : LONGE_V, x, y); }
    // ---------- v74: o Vazio. Por último, para não mudar o lugar de nada do que já foi sorteado ----------
    const abre = (x, y, r) => { for (let i = l.length - 1; i >= 0; i--) if (miudo.includes(l[i].nome) && Math.hypot(l[i].x - x, (l[i].y - y) * 1.3) < r) l.splice(i, 1); };
    MARCOS.forEach((m, i) => { abre(m.x, m.y, 620); p(m.peca, m.x, m.y, { marco: i + 1, larg: { marco_mesa: 600, marco_irmas: 470, marco_janela: 520, marco_dedo: 240, arco_pedra: 400, nave: 420 }[m.peca] || 260, ...(m.peca.startsWith('marco') ? { vao: 520 } : {}) }); });
    AGUADAS.forEach((a, i) => { abre(a.x, a.y, 560);
      p('aguada', a.x, a.y, { chao: true, raio: 0, aguada: i, usa: 'poco', alcance: 205 }); p('aguada_seca', a.x, a.y, { chao: true, raio: 0, aguada: i, usa: 'aguadaS', alcance: 205, oculto: true });
      for (const [nome, dx, dy] of [['palmeira', -270, -40], ['palmeira', 250, -110], ['capim_seco', -210, 110], ['capim_seco', 230, 90], ['arbusto', 330, 60], ['pedra_pequena', -330, 90], ['ossos_bicho', 60, 240]]) p(nome, a.x + dx * (i % 2 ? -1 : 1), a.y + dy); }); }
  // ---------- os serviços longe do começo (biomas.js): cartazes em cada região e a porta das casas de alugar ----------
  { const L = LUGARES_NOVOS, S = SERRARIA;
    for (const [x, y] of [[L.vilapedra.x + 250, L.vilapedra.y + 190], [L.porto.x - 150, L.porto.y + 330], [L.forte.x + 420, L.forte.y + 170], [S.x + 250, S.y + 190], [L.abandonado.x + 600, L.abandonado.y + 110], [L.mosteiro.x - 330, L.mosteiro.y + 260]]) p('mural', x, y, { usa: 'cartazes', alcance: 110 });
    l.push({ tipo: 'ponto', x: L.vilapedra.x - 477, y: L.vilapedra.y - 146, usa: 'casaR', casa: 'pedraA', alcance: 115 }, { tipo: 'ponto', x: L.debaixo.x + 368, y: L.debaixo.y - 112, usa: 'casaR', casa: 'zincoA', alcance: 115 });
    // 26/12/2026: a Vila na Pedra viva (vilapedra.js): o bar embaixo do paredão, a roldana da mina, o curral e a pedra do vigia
    const V = L.vilapedra, limpa = (x, y, rx, ry) => { for (let i = l.length - 1; i >= 0; i--) if (/^(pedra_|arbusto|cacto|coral|osso|moita|costela)/.test(l[i].nome || '') && Math.abs(l[i].x - x) < rx && Math.abs(l[i].y - y) < ry) l.splice(i, 1); };
    for (const [nome, dx, dy, ex] of [['bar_pedra', 1080, 60], ['roldana', -930, -300, { usa: 'roldana', alcance: 150 }], ['curral', -820, 480, { ordem: V.y + 480 - 56 }], ['mirante_pedra', 690, 300]]) { limpa(V.x + dx, V.y + dy, 330, 200); p(nome, V.x + dx, V.y + dy, ex); }
    limpa(V.x + 690, V.y + 40, 300, 170); p('bigorna', V.x + 690, V.y - 58, { caixas: [[-40, -24, 80, 40]] }); p('lampiao', V.x + 1310, V.y + 170, { luz: true }); p('lampiao', V.x - 640, V.y - 190, { luz: true });
    l.push({ tipo: 'ponto', x: V.x + 1080 - 84, y: V.y + 60 + 104, usa: 'entrar', casa: 'barP', alcance: 115 }, { tipo: 'ponto', x: V.x + 423, y: V.y - 136, usa: 'entrar', casa: 'abilioP', alcance: 115 });
    // 26/12/2026: as cinco regiões vivas (fora.js), sempre no fim da lista
    { const tira = (x, y, rx, ry) => { for (let i = l.length - 1; i >= 0; i--) if (/^(pedra_|arbusto|cacto|coral|osso|moita|costela|arvore|mato_alto|capim|palmeira|poca|agulha)/.test(l[i].nome || '') && !l[i].usa && !l[i].rgi && !l[i].marco && Math.abs(l[i].x - x) < rx && Math.abs(l[i].y - y) < ry) l.splice(i, 1); }; pecasDeFora({ p, l, tira }); pecasDeColher({ l, tira }); pecasDoSolo({ p, l, tira }); pecasDosBarbeiros({ p, l, tira }); pecasDeOficio({ p }); } }
  // ---------- as quadras: o jogo só enxerga o que está em volta ----------
  const fim = fechadas.slice();
  const LADO = 2500, quadras = new Map();
  for (const c of l) { c.quadra = Math.floor(c.x / LADO) + ',' + Math.floor(c.y / LADO); (quadras.get(c.quadra) || quadras.set(c.quadra, []).get(c.quadra)).push(c); }
  for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; const c = { tipo: 'ponto', x: LAGO.x + Math.cos(a) * (LAGO.rx + 30), y: LAGO.y + Math.sin(a) * (LAGO.ry + 30), usa: 'lago', alcance: 260, fundo: true }; c.quadra = Math.floor(c.x / LADO) + ',' + Math.floor(c.y / LADO); (quadras.get(c.quadra) || quadras.set(c.quadra, []).get(c.quadra)).push(c); }
  let onde = '', vivas = new Set();
  function perto(x, y, coisas) {
    const i = Math.floor(x / LADO), j = Math.floor(y / LADO), k = i + ',' + j; if (k === onde) return false;
    onde = k; const agora = new Set();
    for (let b = j - 1; b <= j + 1; b++) for (let a = i - 1; a <= i + 1; a++) if (quadras.has(a + ',' + b)) agora.add(a + ',' + b);
    if ([...vivas].some(q => !agora.has(q))) { const fica = coisas.filter(c => !c.quadra || agora.has(c.quadra)); coisas.length = 0; for (const c of fica) coisas.push(c); }
    for (const q of agora) if (!vivas.has(q)) for (const c of quadras.get(q)) coisas.push(c);
    vivas = agora; return true;
  }
  // tem alguma peça ou muralha aqui? (vale para qualquer canto, não só para o que está montado perto)
  function barra(x, y) {
    const i = Math.floor(x / LADO), j = Math.floor(y / LADO);
    for (let b = j - 1; b <= j + 1; b++) for (let a = i - 1; a <= i + 1; a++) for (const c of quadras.get(a + ',' + b) || []) if (!c.chao && Math.hypot(c.x - x, c.y - y) < (c.raio || 30) + (c.caixas ? 260 : 90)) return true;
    return fim.some(([a, b, c, e]) => x > a - 200 && x < c + 200 && y > b - 200 && y < e + 200);
  }
  return { fechadas: fim, todas: l, barra, perto, lampioes: l.filter(c => c.nome === 'lampiao' || c.nome === 'poste_ouro') };
}
