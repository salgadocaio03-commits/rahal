// Rahal, mini teste: o mapa. Lugares, peças, chão de areia pintado pixel a pixel, colisão e o que já foi descoberto.

// o mapa é grande e quase vazio: a região do começo fica no canto noroeste, e o resto é deserto de verdade
// O mapa foi desenhado menor e depois esticado: cada lugar (com tudo o que tem em volta) fica igual por dentro, mas a
// distância entre os lugares dobra. As posições escritas aqui são da planta antiga; estica() leva para o mapa de verdade.
import { REGIOES, VAZIO } from './regioes.js?v=94';
import { CH, hash, criaPintor } from './chao.js?v=94';
import { pintaLados } from './muros.js?v=94';
import { CASAS_VILAS, VILAS, nasVilas, mobiliaVila } from './vilas.js?v=94';
import { pintaVelha, mobiliaCobre } from './cobre.js?v=94';
import { CASAS_FUNDO, FUNDO, mobiliaFundo, pintaFundo } from './fundo.js?v=94';
import { sinaisDaqui } from './segredo.js?v=94';
import { doLago, pintaPranchas } from './fora.js?v=94';
import { pintaSala } from './salas.js?v=94';
import { LUGARES_NOVOS, ESTRADAS_NOVAS, COMBOIO, LAGO, montaTerras, tingePecas, emprestaPecas, pertoDaEstrada } from './terras.js?v=94';
export const K = 2;
// v56: o mapa ficou seis vezes maior. O de antes (VW0 × VH0) é o canto noroeste, no mesmo lugar; o resto é terra nova
export const VW0 = 20000 * K, VH0 = 14000 * K;
export const MW = 200000, MH = 120000;
// os túneis e o lado de dentro das casas foram para baixo do mapa, fora dele (só se chega pelas portas e pela boca)
export const DESCE = 110000;   // v73: mais 60000 (DESCE_MAIS em regioes.js), porque o mapa cresceu para baixo
const PLANTA = {
  poco: { x: 1400, y: 1500, nome: 'Poço' },
  onibus: { x: 2750, y: 1050, nome: 'Posto 7' },
  cisterna: { x: 820, y: 600, nome: 'Cisterna' },
  acampamento: { x: 3850, y: 1480, nome: 'Acampamento' },
  ossada: { x: 1900, y: 2620, nome: 'Ossada' },
  ferrugem: { x: 3560, y: 470, nome: 'Posto da Ferrugem' },
  pedreira: { x: 3240, y: 250, nome: 'Pedreira' },
  salina: { x: 560, y: 2720, nome: 'Salina' },
  cidade: { x: 8400, y: 4300, nome: 'Ponto Final' },
};
// cada lugar leva junto o que está a este raio dele (na planta); a cidade leva tudo o que está dentro da muralha
const RAIO = { poco: 460, onibus: 520, cisterna: 460, acampamento: 540, ossada: 380, ferrugem: 480, pedreira: 320, salina: 650 };
const CID = [6500, 3100, 10300, 5700];
// v46: os lugares do começo se espalharam (estavam espremidos no canto de cima à esquerda). Cada lugar vai inteiro, com o que
// tem em volta (o raio dele); o que fica solto no deserto (sucata, veios, pedras, bichos) fica onde estava. As trilhas são refeitas.
const NOVO = { poco: [1800, 2300], cisterna: [1000, 700], onibus: [3300, 1300], acampamento: [5000, 2600], ferrugem: [5600, 800], pedreira: [5000, 350], salina: [900, 5200], ossada: [2900, 4300] };
function lugarDe(x, y) {
  let a = null, md = 1e9;
  for (const [k, r] of Object.entries(RAIO)) { const l = PLANTA[k], d = Math.hypot(x - l.x, y - l.y); if (d < r && d < md) { md = d; a = k; } }
  return a;
}
const naCidade = (x, y) => x > CID[0] && x < CID[2] && y > CID[1] && y < CID[3];
export function esticaVelha(x, y) {   // como era até a v45 (os saves antigos são convertidos com ela)
  const C = PLANTA.cidade;
  if (naCidade(x, y)) return [x + C.x * (K - 1), y + C.y * (K - 1)];
  const k = lugarDe(x, y), a = k && PLANTA[k];
  return a ? [x + a.x * (K - 1), y + a.y * (K - 1)] : [x * K, y * K];
}
export function estica(x, y) {
  const C = PLANTA.cidade;
  if (naCidade(x, y)) return [x + C.x * (K - 1), y + C.y * (K - 1)];
  const k = lugarDe(x, y);
  if (!k) return [x * K, y * K];
  const a = PLANTA[k], n = NOVO[k] || [a.x, a.y];
  return [x - a.x + n[0] * K, y - a.y + n[1] * K];
}
// um ponto do mapa de verdade como era na v45 para onde ele foi na v46 (para converter os saves)
export function migraV46(x, y) {
  let best = null, md = 1e9;
  for (const [k, r] of Object.entries(RAIO)) { const l = PLANTA[k], d = Math.hypot(x - l.x * K, y - l.y * K) ; if (d < r && d < md) { md = d; best = k; } }
  if (!best) return [x, y];
  const l = PLANTA[best], n = NOVO[best];
  return [x + (n[0] - l.x) * K, y + (n[1] - l.y) * K];
}
export const MUDOU = Object.entries(NOVO).map(([k, n]) => ({ de: [PLANTA[k].x * K, PLANTA[k].y * K], para: [n[0] * K, n[1] * K] }));
const est = ([x, y, ...r]) => [...estica(x, y), ...r];
export const LUGAR = Object.fromEntries(Object.entries(PLANTA).map(([k, l]) => { const [x, y] = estica(l.x, l.y); return [k, { ...l, x, y }]; }));
// ---------- o leste e o sul (v42): lugares novos, escritos já no mapa de verdade ----------
// a Vila do Trilho na linha do trem velho, o oásis ao sul dela, a Estação Velha no fim dos trilhos
// e os túneis debaixo da estação (num canto vazio do mapa: só se chega pela boca do túnel)
Object.assign(LUGAR, {
  vila: { x: 24400, y: 8600, nome: 'Vila do Trilho' },
  oasis: { x: 21800, y: 14000, nome: 'Oásis da Palmeira Torta' },
  estacao: { x: 28600, y: 12000, nome: 'Estação Velha' },
  tuneis: { x: 31600, y: 21400 + DESCE, nome: 'Túneis da Estação' },
});
// v49 (Carga e máquinas): o Posto da Guilda das Caravanas, ao sul do oásis, e o Cemitério de Naves, no fundo do mar seco
Object.assign(LUGAR, {
  guilda: { x: 19000, y: 18600, nome: 'Posto da Guilda' },
  naves: { x: 17000, y: 24200, nome: 'Cemitério de Naves' },
});
// v53 (Sal Branco): a planície de sal no leste vazio, a Vila das Fendas, dos Filhos do Sal, cavada numa rachadura do chão
// (corre de oeste a leste; entra-se pela ponta oeste, pela passagem da beira sul ou pela escada de corda do norte), e a Raspagem, o acampamento das Correntes
Object.assign(LUGAR, {
  fendas: { x: 36200, y: 8600, nome: 'Vila das Fendas' },
  raspagem: { x: 33400, y: 5200, nome: 'A Raspagem' },
});
Object.assign(LUGAR, LUGARES_NOVOS);   // v56: os lugares do mapa maior
export const BRANCO = { x: 35200, y: 9000, rx: 4300, ry: 6200 };
export const BRANCO2 = { x: 46500, y: 10200, rx: 9000, ry: 8000 };   // v56: o sal continua para o leste, mais fundo e mais vazio
const noOval = (P, x, y, k) => ((x - P.x) / (P.rx * k)) ** 2 + ((y - P.y) / (P.ry * k)) ** 2 < 1;
const noBranco0 = (x, y, k = 1) => noOval(BRANCO, x, y, k);   // só a parte da v53 (as peças de lá são sorteadas com ela)
export const noBranco = (x, y, k = 1) => noOval(BRANCO, x, y, k) || noOval(BRANCO2, x, y, k);
export const FENDA = { x0: 34900, x1: 37560, alto: 236 };   // alto: a altura da parede de rocha do lado norte
// o pé da parede norte e a beira sul do chão da fenda, em cada x (a ponta leste vai fechando)
export const fendaN = x => 8390 + Math.round(26 * Math.sin(x * 0.0052) + 13 * Math.sin(x * 0.017) + Math.max(0, x - 37200) * 0.22);
export const fendaS = x => 8830 + Math.round(22 * Math.sin(x * 0.0061 + 2) + 11 * Math.sin(x * 0.021) - Math.max(0, x - 37100) * 0.42);
export const naFenda = (x, y, m = 0) => x > FENDA.x0 - 260 - m && x < FENDA.x1 + 90 + m && y > fendaN(x) - FENDA.alto - m && y < fendaS(x) + 60 + m;
// as portas cavadas na rocha; as com id abrem (as outras são de quem mora lá)
export const PORTAS_FENDA = [{ x: 35290, cor: 0 }, { x: 35640, id: 'fendas', cor: 1 }, { x: 35960, cor: 2 }, { x: 36260, id: 'pouso', cor: 3 }, { x: 36560, cor: 1 }, { x: 37180, id: 'gruta', cor: 4 }];
export const CORDAS = [{ x: 36860, sul: false }];
export const PASSO_SUL = 36080;   // a beirada sul é baixa: ali ela se desfez, e se passa andando (era uma escada de três degraus)
const TRILHA_SAL = [[28700, 12050], [30300, 11300], [32000, 9900], [33500, 8900], [34500, 8640], [35000, 8620]];
// as naves tombadas do cemitério: onde ficam e para que lado deitaram (o raio é para não pôr nada em cima)
export const NAVES = [[16300, 23500], [17900, 24000], [16700, 25000], [18300, 25300], [15500, 24600]];
const MURALHA_R = [...estica(6761, 3301), ...estica(10039, 5519)];
export const MURALHA = { x0: 6760, x1: 10040, y0: 3300, y1: 5520, portal: 7900 };   // a muralha do Ponto Final (o portal fica no lado de cima)
export const TUNEL = { box: [30400, 20400 + DESCE, 39600, 27600 + DESCE], boca: { x: 28950, y: 12230 }, chega: { x: 31300, y: 21420 + DESCE } };
// onde os pés podem pisar lá embaixo: salas e corredores (cada corredor entra um pouco nas salas que liga)
export const SALAS = [
  [31020, 131060, 1160, 630],    // a entrada, com a escada
  [32140, 131300, 1420, 150],    // corredor com trilho
  [33520, 130860, 1660, 1130],   // o salão das Correntes, com as jaulas
  [34220, 131950, 220, 1420],    // a descida
  [33320, 133360, 2160, 1430],   // o pátio do Capataz
  [35440, 133860, 820, 430],     // a sala do cofre
];
// v45: por dentro das lojas e do bar. Ficam no escuro da rocha dos túneis, embaixo e longe das salas de lá e uma da outra
// (mais de meia tela de distância, para não aparecer a vizinha), na camada eu.sub.
// sala = o chão onde se anda; porta = onde fica a porta lá fora (preenchida em montaMundo, no mapa de verdade)
export const CASAS = [
  { id: 'armas', nome: 'Forja do Bento', sala: [31500, 135900, 820, 480], porta: null },
  { id: 'utilidades', nome: 'casa do Seu Lauro', sala: [33600, 135900, 820, 480], porta: null },
  { id: 'roupas', nome: 'casa da Dona Íris', sala: [35700, 135900, 820, 480], porta: null },
  { id: 'bar', nome: 'A Última Gota', sala: [37700, 135900, 900, 640], porta: null },
  // v47: a sua casa (a da porta azul), por dentro: cama, baú, bancada, mesa e o buraco do telhado
  { id: 'casa', nome: 'Sua casa', sala: [37000, 134500, 720, 460], porta: null },
  // v53: a loja de sal, o pouso e a gruta da água, cavados na parede da fenda (rocha em vez de tábua)
  { id: 'fendas', nome: 'loja do Tesh', sala: [31200, 133100, 820, 480], porta: null, rocha: true },
  { id: 'pouso', nome: 'Pouso das Fendas', sala: [37600, 130800, 760, 420], porta: null, rocha: true },
  { id: 'gruta', nome: 'Gruta da água', sala: [37300, 132300, 1300, 800], porta: null, rocha: true },
  // v60: por dentro da Arca (parede branca, faixa azul, chão de mármore)
  { id: 'galeria', nome: 'a Galeria', sala: [31500, 137080, 820, 440], porta: { x: LUGARES_NOVOS.arca.x - 1010, y: LUGARES_NOVOS.arca.y - 350 }, branca: true },
  { id: 'cura', nome: 'a casa de cura', sala: [33600, 137080, 820, 440], porta: { x: LUGARES_NOVOS.arca.x + 1020, y: LUGARES_NOVOS.arca.y - 350 }, branca: true },
  { id: 'banhos', nome: 'a casa de banhos', sala: [38700, 133800, 780, 460], porta: { x: LUGARES_NOVOS.arca.x + 1090, y: LUGARES_NOVOS.arca.y - 1080 }, branca: true },
  { id: 'quartel', nome: 'o quartel', sala: [31000, 134400, 1240, 640], porta: { x: LUGARES_NOVOS.forte.x, y: LUGARES_NOVOS.forte.y - 1400 } },   // v59: por dentro do Forte
  // v62: a Cidade engolida por dentro, e a copa da Trepadeira (a escada de corda leva até ela)
  { id: 'farmacia', nome: 'a farmácia', sala: [35700, 137080, 820, 440], porta: { x: LUGARES_NOVOS.engolida.x - 560, y: LUGARES_NOVOS.engolida.y - 154 }, mata: true },
  { id: 'hotel', nome: 'o Grande Hotel', sala: [37500, 137120, 900, 400], porta: { x: LUGARES_NOVOS.engolida.x - 20, y: LUGARES_NOVOS.engolida.y - 234 }, mata: true },
  { id: 'bomba', nome: 'a casa da bomba', sala: [35900, 132450, 780, 480], porta: { x: LUGARES_NOVOS.engolida.x + 490, y: LUGARES_NOVOS.engolida.y - 134 }, rocha: true },
  { id: 'postoD', nome: 'o posto abandonado', sala: [31000, 132240, 800, 400], porta: { x: LUGARES_NOVOS.abandonado.x + 7, y: LUGARES_NOVOS.abandonado.y + 60 } },   // v64: o único abrigo certo do Mar de Dunas
  { id: 'base', nome: 'Sua casa', sala: [38700, 134880, 780, 460], porta: null },   // v63: a casa que você levantou (a porta fica onde ela estiver: base.js)
  { id: 'copa', nome: 'a copa da árvore', sala: [35950, 130850, 840, 440], porta: { x: LUGARES_NOVOS.trepadeira.x - 215, y: LUGARES_NOVOS.trepadeira.y + 100 }, mata: true },
  ...CASAS_VILAS,   // por dentro das casas das terras longe (vilas.js), noutra caixa
  ...CASAS_FUNDO,   // v65: por dentro do Farol Tombado e os três andares da Mina Funda (fundo.js), numa caixa só deles
];
export const SALAS_E_CASAS = [...SALAS, ...CASAS.flatMap(c => c.salas || [c.sala])];   // salas: quando a casa tem mais de um pedaço de chão
const pisaEm = ([a, b, w, h], x, y) => x >= a - 40 && x <= a + w + 40 && y >= b - 60 && y <= b + h + 60;
export const casaEm = (x, y) => CASAS.find(c => c.salas ? c.salas.some(s => pisaEm(s, x, y)) : pisaEm(c.sala, x, y)) || null;
export const chaoSala = ([x, y, w, h]) => [x - 16, y - 60, w + 32, h + 70];
// o trilho do trem, do muro do Ponto Final até a Estação Velha (passa pela Vila do Trilho)
export const FERRO = [[18600, 8800], [21000, 8900], [23800, 8800], [24900, 8900], [26300, 9900], [27500, 11100], [28200, 11750]];
export const OASIS = { x: 21800, y: 14000, rx: 300, ry: 165 };
export const dentroTunel = (x, y, m = 0) => { const B = TUNEL.box; return x > B[0] - m && x < B[2] + m && y > B[1] - m && y < B[3] + m; };
const distSeg = (x, y, [ax, ay], [bx, by]) => { const dx = bx - ax, dy = by - ay, t = Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy))); return Math.hypot(x - ax - dx * t, y - ay - dy * t); };
const pertoFerro = (x, y, d) => FERRO.some((p, i) => i && distSeg(x, y, FERRO[i - 1], p) < d);
const TRILHAS_R = [
  [[16300, 7520], [17400, 7300], [18800, 7250], [20500, 7700], [22500, 8300], [23900, 8600]],   // do portal à vila
  [[24000, 8900], [23200, 10500], [22400, 12300], [21950, 13700]],                                // da vila ao oásis
  FERRO.slice(3),                                                                                  // da vila à estação, pelos trilhos
  [[21700, 14250], [21100, 15700], [20200, 17200], [19300, 18300]],                               // v49: do oásis ao Posto da Guilda
  [[18800, 18900], [18300, 20600], [17700, 22300], [17200, 23300]],                               // v49: da Guilda ao Cemitério de Naves
  TRILHA_SAL,                                                                                      // v53: da estação à Vila das Fendas (sempre por último)
];
// Minério, pensado para não sobrar: poucos veios, cada um com carga pequena que volta devagar (por dia de jogo).
// O ferro fica longe das lojas ou perto de perigo; o cobre, raro, só onde o Rastejante caça ou no canto mais longe;
// o sal, na salina do sudoeste, longe de tudo. Carregar pesa: a mochila decide quanto vale cada viagem.
const SALINAS0 = [{ x: 560, y: 2720, rx: 470, ry: 250 },
  // v46: mais três salinas, longe de tudo (o sal das lajes vale a viagem)
  { x: 12000, y: 10600, rx: 560, ry: 270 }, { x: 4800, y: 11200, rx: 430, ry: 220 }, { x: 17200, y: 8200, rx: 400, ry: 210 }];
export const SALINAS = SALINAS0.map(S => { const [x, y] = estica(S.x, S.y); return { ...S, x, y }; });
const VEIOS0 = [
  // ferro (carga 4, volta 1 por dia): a pedreira ao norte, perto da Ferrugem; o leste, perto dos bandidos; o oeste, longe
  ['ferro', 3170, 270], ['ferro', 3330, 215],
  ['ferro', 4190, 1900], ['ferro', 4290, 1580],
  ['ferro', 250, 1720], ['ferro', 380, 1960],
  ['ferro', 3620, 2620],
  // cobre (carga 3, volta 1 a cada dois dias): dentro do território do Rastejante e no canto nordeste
  ['cobre', 1640, 2790], ['cobre', 2240, 2560], ['cobre', 4270, 290],
  // sal (carga 5, volta 1 por dia): a salina
  ['sal', 420, 2650], ['sal', 640, 2610], ['sal', 500, 2840], ['sal', 760, 2800],
  // v46 (sempre no fim da lista: o save guarda a carga pela ordem): veios soltos no deserto grande e as lajes das salinas novas
  ['ferro', 9800, 8800], ['ferro', 15200, 2200], ['ferro', 6200, 7600], ['ferro', 13000, 12800], ['ferro', 1600, 9400],
  ['cobre', 18600, 9000], ['cobre', 3000, 8800], ['cobre', 13600, 13000],
  ['sal', 11850, 10550], ['sal', 12150, 10680], ['sal', 4750, 11150], ['sal', 17150, 8250],
];
export const VEIOS = VEIOS0.map(([m, x, y]) => [m, ...estica(x, y)]);
export const MINERIO = {
  ferro: { carga: 4, volta: 1, cada: 2, tempo: 2.6, img: 'veio_ferro', vazio: 'veio_vazio', verbo: 'Minerar ferro' },
  cobre: { carga: 3, volta: 1, cada: 3, tempo: 3.4, img: 'veio_cobre', vazio: 'veio_vazio', verbo: 'Minerar cobre' },
  sal: { carga: 5, volta: 1, cada: 2, tempo: 1.9, img: 'laje_sal', vazio: 'laje_sal', verbo: 'Cortar sal' },
  // v56: as riquezas das terras novas. Voltam devagar.
  salRosa: { carga: 3, volta: 1, cada: 4, tempo: 2.4, img: 'laje_rosa', vazio: 'laje_rosa', verbo: 'Cortar sal rosa' },
  enxofre: { carga: 3, volta: 1, cada: 4, tempo: 2.8, img: 'veio_enxofre', vazio: 'veio_vazio', verbo: 'Raspar enxofre' },
  bronze: { carga: 3, volta: 1, cada: 5, tempo: 3.2, img: 'veio_bronze', vazio: 'veio_vazio', verbo: 'Arrancar bronze de navio' },
  vidroRaio: { carga: 2, volta: 1, cada: 4, tempo: 3, img: 'vidro_raio', vazio: 'veio_vazio', verbo: 'Soltar vidro de raio' },
  ferroCeu: { carga: 2, volta: 1, cada: 9, tempo: 4.2, img: 'veio_ceu', vazio: 'veio_vazio', verbo: 'Quebrar o ferro do céu' },
};
const TRILHAS0 = [
  [[1400, 1560], [1800, 1420], [2250, 1240], [2600, 1140], [2780, 1150]],
  [[1380, 1480], [1200, 1150], [1000, 860], [860, 680]],
  [[2960, 1150], [3300, 1300], [3650, 1470], [3780, 1560]],
  [[1420, 1580], [1600, 2000], [1820, 2480]],
  [[2900, 1000], [3150, 780], [3420, 560], [3540, 520]],
  // a estrada velha até o Ponto Final, a primeira cidade de verdade, bem a sudeste
  [[2960, 1150], [3500, 1260], [4500, 1800], [5400, 2350], [6200, 2900], [7000, 3150], [7900, 3220]],
];
// as ruas do Ponto Final: a rua do portal (norte-sul), a rua grande que cruza a praça e as de trás
const RUAS0 = [
  [[7900, 3220], [7900, 4380]],
  [[6850, 4380], [9950, 4380]], [[6950, 3600], [9850, 3600]], [[6950, 5150], [9850, 5150]],
  [[7000, 3600], [7000, 5150]], [[9800, 3600], [9800, 5150]], [[8400, 4560], [8400, 5150]],
];
TRILHAS0.push(...RUAS0);
export const RUAS = RUAS0.map(t => t.map(est));
// v46: as trilhas entre os lugares que se espalharam, refeitas no mapa de verdade: das mesmas pontas, com curva leve
function curva(t, k) {
  const [ax, ay] = estica(...t[0]), [bx, by] = estica(...t[t.length - 1]), L = Math.hypot(bx - ax, by - ay), n = Math.max(3, Math.round(L / 700));
  const nx = -(by - ay) / L, ny = (bx - ax) / L, amp = Math.min(900, L * 0.09) * (k % 2 ? 1 : -1);
  const pts = [];
  for (let i = 0; i <= n; i++) { const u = i / n, b = Math.sin(u * Math.PI) * amp + Math.sin(u * Math.PI * 3 + k) * Math.min(160, L * 0.02) * Math.sin(u * Math.PI); pts.push([Math.round(ax + (bx - ax) * u + nx * b), Math.round(ay + (by - ay) * u + ny * b)]); }
  return pts;
}
export const TRILHAS = [...TRILHAS0.map((t, k) => k < 6 ? curva(t, k) : t.map(est)), ...TRILHAS_R];

// ---------- v54 (Estradas): as três rotas das caravanas, por cima das trilhas ----------
// Cada rota é uma linha só, de ponta a ponta. paradas: [lugar, índice do ponto onde a caravana para].
const vira = t => t.slice().reverse();
const junta = (...ts) => ts.flat();
const NO_POSTO = [[7080, 2790]], NO_PORTAL = [[15990, 7350]], NA_VILA = [[23930, 8800]];
// a estrada das caravanas dá a volta no acampamento dos bandidos (a trilha velha passa no meio dele)
const VOLTA = 1650;
function contorna(pts) {
  const A = LUGAR.acampamento, r = [];
  for (let i = 1; i < pts.length; i++) {
    const [ax, ay] = pts[i - 1], [bx, by] = pts[i], n = Math.max(1, Math.round(Math.hypot(bx - ax, by - ay) / 260));
    for (let j = 0; j < n; j++) r.push([ax + (bx - ax) * j / n, ay + (by - ay) * j / n]);
  }
  r.push(pts[pts.length - 1]);
  return r.map(([x, y]) => { const dx = x - A.x, dy = y - A.y, d = Math.hypot(dx, dy) || 1, k = d < VOLTA ? VOLTA / d : 1; return [Math.round(A.x + dx * k), Math.round(A.y + dy * k)]; });
}
export const ROTAS = [
  { id: 'oeste', pts: junta([[10900, 1720]], vira(TRILHAS[4].slice(1, 6)), NO_POSTO, contorna(TRILHAS[5].slice(1, -1)), NO_PORTAL) },
  { id: 'sal', pts: junta(NO_PORTAL, TRILHAS_R[0].slice(1, -1), NA_VILA, [[24250, 9010], [24950, 9010]], TRILHAS_R[2].slice(1, 3), [[28000, 12330], [28800, 12470]], TRILHA_SAL.slice(1, 4), [[34300, 8650]]) },
  { id: 'sul', pts: junta([[19260, 18380]], vira(TRILHAS_R[3].slice(0, 3)), [[22250, 13750]], vira(TRILHAS_R[1].slice(1, 3)), NA_VILA, vira(TRILHAS_R[0].slice(1, -1)), NO_PORTAL) },
];
const PARADA_EM = { ferrugem: [10900, 1720], posto: NO_POSTO[0], pontofinal: NO_PORTAL[0], vila: NA_VILA[0], fendas: [34300, 8650], guilda: [19260, 18380] };
// onde cada caravana descansa em cada parada (oeste, sal, sul): fora da estrada, longe uma da outra, sem tapar o portal
export const VAGAS = {
  ferrugem: [[10660, 1720]], posto: [[7080, 3030]], pontofinal: [[15750, 7350], [16110, 7050], [15690, 6870]],
  vila: [null, [23690, 8800], [24170, 8800]], fendas: [null, [34060, 8650]], guilda: [null, null, [19440, 18200]],
};
for (const r of ROTAS) {   // o comprimento acumulado de cada ponto e a que distância fica cada parada
  r.L = [0]; for (let i = 1; i < r.pts.length; i++) r.L.push(r.L[i - 1] + Math.hypot(r.pts[i][0] - r.pts[i - 1][0], r.pts[i][1] - r.pts[i - 1][1]));
  r.paradas = Object.entries(PARADA_EM).map(([k, [x, y]]) => [k, r.pts.findIndex(p => p[0] === x && p[1] === y)]).filter(([, i]) => i >= 0).map(([k, i]) => ({ lugar: k, s: r.L[i] })).sort((a, b) => a.s - b.s);
}
export function pontoDaRota(r, s) {   // onde fica a distância s na rota, e para que lado ela vai ali
  const n = r.L.length; s = Math.max(0, Math.min(r.L[n - 1], s));
  let i = 1; while (i < n - 1 && r.L[i] < s) i++;
  const [ax, ay] = r.pts[i - 1], [bx, by] = r.pts[i], d = r.L[i] - r.L[i - 1] || 1, k = (s - r.L[i - 1]) / d;
  return { x: ax + (bx - ax) * k, y: ay + (by - ay) * k, ux: (bx - ax) / d, uy: (by - ay) / d };
}

let semente = 20261217;
export const sorte = () => ((semente = (semente * 16807) % 2147483647) / 2147483647);
export const entre = (a, b) => a + sorte() * (b - a);

const TRILHAS_E = () => TRILHAS;
// As casas da cidade já vêm no tamanho certo, de arte/nitido (NO_TAMANHO em nitido.js).
function preparaPecas(cen, IMG) {
  const tela = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; return [c, g]; };
  pintaLados(cen, IMG);   // o lado das muralhas (muros.js)
  // a placa pendurada de cada loja: tábua com o desenho do que vende
  const SIMB = {
    armas: (g) => { g.fillStyle = '#d8dce0'; g.fillRect(22, 10, 6, 30); g.fillStyle = '#5a3a22'; g.fillRect(16, 38, 18, 5); g.fillRect(22, 42, 6, 8); g.fillStyle = '#8a8e92'; g.fillRect(26, 10, 2, 30); },
    utilidades: (g) => { g.fillStyle = '#3a3e42'; g.fillRect(14, 22, 24, 22); g.fillRect(10, 20, 32, 5); g.fillStyle = '#5a5e62'; g.fillRect(16, 26, 6, 14); g.fillStyle = '#c8a46a'; g.fillRect(34, 12, 4, 12); },
    casa: (g) => { g.fillStyle = '#e8c860'; g.fillRect(8, 22, 12, 12); g.fillStyle = '#8a6038'; g.fillRect(12, 26, 4, 4); g.fillStyle = '#e8c860'; g.fillRect(20, 26, 22, 4); g.fillRect(34, 30, 4, 8); g.fillRect(40, 30, 4, 6); g.fillStyle = '#3c6ea0'; g.fillRect(14, 42, 24, 6); },
    bar: (g) => { g.fillStyle = '#e8d8b0'; g.fillRect(12, 14, 22, 30); g.fillStyle = '#c8a046'; g.fillRect(14, 22, 18, 20); g.fillStyle = '#e8d8b0'; g.fillRect(34, 20, 6, 4); g.fillRect(38, 20, 4, 16); g.fillRect(34, 32, 6, 4); g.fillStyle = '#fff8e0'; g.fillRect(12, 10, 22, 6); },
    roupas: (g) => { g.fillStyle = '#a63c2c'; g.fillRect(14, 16, 24, 28); g.fillRect(6, 16, 10, 12); g.fillRect(36, 16, 10, 12); g.fillStyle = '#e8d8b0'; g.fillRect(22, 16, 8, 5); g.fillStyle = '#7a2a1e'; g.fillRect(14, 40, 24, 4); },
    // 02/01/2027: um desenho para cada ofício (PLACAS_OFICIO em fora.js diz onde cada uma fica)
    comida: (g) => { g.fillStyle = '#c8823a'; g.fillRect(8, 24, 36, 14); g.fillRect(12, 20, 28, 4); g.fillStyle = '#e8b464'; g.fillRect(12, 22, 28, 4); g.fillStyle = '#8a5220'; for (const x of [16, 24, 32]) g.fillRect(x, 22, 3, 9); g.fillRect(8, 37, 36, 3); },
    bigorna: (g) => { g.fillStyle = '#3a3e42'; g.fillRect(10, 18, 34, 10); g.fillRect(4, 18, 8, 5); g.fillRect(20, 28, 14, 8); g.fillRect(14, 36, 26, 8); g.fillStyle = '#8a8e92'; g.fillRect(10, 18, 34, 3); g.fillStyle = '#f4a040'; g.fillRect(24, 11, 12, 5); },
    fardo: (g) => { g.fillStyle = '#b08850'; g.fillRect(10, 18, 32, 26); g.fillStyle = '#d0a868'; g.fillRect(10, 18, 32, 5); g.fillStyle = '#5a3a1e'; g.fillRect(18, 18, 3, 26); g.fillRect(31, 18, 3, 26); g.fillRect(10, 30, 32, 3); },
    corda: (g) => { const t = (c, l) => { g.fillStyle = c; for (const [x, y, w, h] of l) g.fillRect(x, y, w, h); }; t('#d8c090', [[8, 20, 24, 6], [6, 28, 28, 6], [8, 36, 24, 6], [30, 10, 4, 12], [32, 8, 16, 4], [46, 10, 4, 12]]); t('#b4945c', [[12, 20, 2, 6], [20, 20, 2, 6], [28, 20, 2, 6], [10, 28, 2, 6], [18, 28, 2, 6], [26, 28, 2, 6], [12, 36, 2, 6], [20, 36, 2, 6], [28, 36, 2, 6]]); t('#d8dce0', [[46, 22, 4, 20], [40, 40, 16, 4], [38, 32, 4, 10], [54, 32, 4, 10]]); },   // rolo de corda e gancho de duas pontas
    panela: (g) => { g.fillStyle = '#2e3236'; g.fillRect(10, 24, 32, 18); g.fillRect(6, 22, 40, 4); g.fillRect(14, 42, 24, 3); g.fillStyle = '#5a5e62'; g.fillRect(12, 26, 4, 12); g.fillStyle = '#e8e0d0'; for (const [x, y] of [[16, 14], [18, 9], [26, 12], [24, 7], [34, 14], [36, 9]]) g.fillRect(x, y, 3, 5); },
    roda: (g) => { g.fillStyle = '#8a8e92'; g.fillRect(16, 16, 20, 28); g.fillRect(12, 20, 28, 20); g.fillRect(23, 10, 6, 40); g.fillRect(6, 27, 40, 6); for (const [x, y] of [[10, 14], [37, 14], [10, 41], [37, 41]]) g.fillRect(x, y, 6, 6); g.fillStyle = '#3a2a1c'; g.fillRect(21, 25, 10, 10); },
    ancora: (g) => { g.fillStyle = '#4a6068'; g.fillRect(24, 12, 5, 34); g.fillRect(16, 18, 21, 4); g.fillRect(21, 7, 11, 3); g.fillRect(21, 7, 3, 7); g.fillRect(29, 7, 3, 7); g.fillRect(12, 42, 29, 5); g.fillRect(9, 34, 5, 10); g.fillRect(39, 34, 5, 10); },
    peixe: (g) => { g.fillStyle = '#6a9a9a'; g.fillRect(8, 24, 26, 12); g.fillRect(12, 20, 18, 20); g.fillRect(34, 27, 5, 6); g.fillRect(39, 20, 5, 20); g.fillStyle = '#b8d8d0'; g.fillRect(12, 32, 18, 4); g.fillStyle = '#1e2a2a'; g.fillRect(13, 25, 3, 3); },
    cura: (g) => { g.fillStyle = '#e8e0cc'; g.fillRect(12, 14, 28, 32); g.fillStyle = '#4a8a4e'; g.fillRect(23, 18, 6, 24); g.fillRect(15, 27, 22, 6); },
    tesoura: (g) => { g.fillStyle = '#d8dce0'; for (let i = 0; i < 10; i++) { g.fillRect(13 + i * 2, 10 + i * 2, 4, 3); g.fillRect(35 - i * 2, 10 + i * 2, 4, 3); } g.fillStyle = '#a63c2c'; for (const x of [10, 30]) { g.fillRect(x, 32, 13, 13); } g.fillStyle = '#8a6038'; g.fillRect(14, 36, 5, 5); g.fillRect(34, 36, 5, 5); },
    agua: (g) => { g.fillStyle = '#4a8ab0'; g.fillRect(24, 10, 5, 6); g.fillRect(20, 16, 13, 8); g.fillRect(16, 24, 21, 14); g.fillRect(20, 38, 13, 5); g.fillStyle = '#a8d8e8'; g.fillRect(20, 26, 4, 8); },
    quadro: (g) => { g.fillStyle = '#d8b04a'; g.fillRect(8, 14, 36, 30); g.fillStyle = '#6a9ab0'; g.fillRect(12, 18, 28, 12); g.fillStyle = '#d8a860'; g.fillRect(12, 30, 28, 10); g.fillStyle = '#f4e0a0'; g.fillRect(30, 20, 6, 6); },
  };
  for (const [t, f] of Object.entries(SIMB)) {
    if (cen.pecas['placa_' + t]) continue;
    const [c, g] = tela(120, 230);
    g.fillStyle = '#3a2414'; g.fillRect(4, 0, 10, 230); g.fillStyle = '#5a3a22'; g.fillRect(6, 0, 6, 230);   // o poste
    g.fillStyle = '#3a2414'; g.fillRect(4, 10, 100, 8); g.fillStyle = '#6e4e2e'; g.fillRect(4, 11, 98, 5);   // o braço
    g.fillStyle = '#2a1a0e'; g.fillRect(40, 18, 2, 14); g.fillRect(96, 18, 2, 14);   // as correntes
    g.fillStyle = '#2a1a0e'; g.fillRect(28, 30, 84, 64); g.fillStyle = '#8a6038'; g.fillRect(30, 32, 80, 60); g.fillStyle = '#a07448'; g.fillRect(30, 32, 80, 6); g.fillStyle = '#6e4a2a'; g.fillRect(30, 60, 80, 2);
    g.save(); g.translate(44, 36); f(g); g.restore();
    IMG['placa_' + t] = c; cen.pecas['placa_' + t] = { tam: [120, 230], pe: [9, 226], raio: 0 };
  }
}
// peças novas feitas aqui mesmo (v42): esqueleto, boca do túnel, escada, cofre
function pecasNovas(cen, IMG) {
  const tela = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; return [c, g]; };
  const R = (g, cor, x, y, w, h) => { g.fillStyle = cor; g.fillRect(x, y, w, h); };
  if (!cen.pecas.esqueleto) {   // ossos deitados na areia, de lado: crânio, costelas, braço estendido
    const [c, g] = tela(120, 44), osso = '#e8dcc0', som = '#a89878', esc = '#3a2a1e';
    R(g, som, 14, 24, 18, 14); R(g, osso, 12, 20, 18, 14); R(g, esc, 16, 24, 4, 4); R(g, esc, 23, 24, 4, 4); R(g, esc, 19, 30, 6, 2);   // crânio
    R(g, osso, 30, 28, 54, 3);   // espinha
    for (let i = 0; i < 6; i++) { R(g, som, 36 + i * 8, 20, 3, 18); R(g, osso, 35 + i * 8, 19, 3, 16); }   // costelas
    R(g, osso, 84, 26, 22, 3); R(g, osso, 104, 22, 3, 8); R(g, osso, 60, 34, 30, 3); R(g, osso, 88, 36, 3, 6);   // bacia, pernas
    R(g, '#4e3e2a', 44, 6, 26, 12); R(g, '#6a5434', 46, 8, 22, 8);   // um trapo de uniforme
    R(g, '#c8a040', 54, 10, 4, 4);   // o botão de latão da farda do Reino
    IMG.esqueleto = c; cen.pecas.esqueleto = { tam: [120, 44], pe: [60, 40], raio: 0 };
  }
  if (!cen.pecas.boca) {   // a boca do túnel: buraco escuro com escada de pedra descendo e uma moldura de vigas
    const [c, g] = tela(260, 200);
    R(g, '#6e5a42', 20, 70, 220, 120); R(g, '#16100c', 40, 86, 180, 104);
    for (let i = 0; i < 5; i++) R(g, ['#5a4a3a', '#4a3c2e', '#3a2e24', '#2a2018', '#1e1812'][i], 46 + i * 6, 100 + i * 18, 168 - i * 12, 12);
    R(g, '#2a1a0e', 26, 30, 22, 160); R(g, '#5a3a22', 30, 30, 14, 160); R(g, '#2a1a0e', 212, 30, 22, 160); R(g, '#5a3a22', 216, 30, 14, 160);   // vigas
    R(g, '#2a1a0e', 16, 20, 228, 22); R(g, '#6e4a2a', 18, 22, 224, 14); R(g, '#8a6038', 18, 22, 224, 4);   // lintel
    R(g, '#8a8278', 60, 4, 140, 16); R(g, '#c8bca8', 62, 6, 136, 12);   // placa
    g.fillStyle = '#2a1a0e'; g.font = 'bold 10px monospace'; g.textAlign = 'center'; g.fillText('SEFAR · LINHA 4', 130, 15);
    IMG.boca = c; cen.pecas.boca = { tam: [260, 200], pe: [130, 190], raio: 0 };
  }
  if (!cen.pecas.escada) {   // escada de ferro presa na parede do túnel, subindo para a luz
    const [c, g] = tela(80, 240);
    const gr = g.createLinearGradient(0, 0, 0, 90); gr.addColorStop(0, 'rgba(255,230,170,.55)'); gr.addColorStop(1, 'rgba(255,230,170,0)');
    g.fillStyle = gr; g.fillRect(4, 0, 72, 90);
    R(g, '#2a2420', 14, 0, 8, 236); R(g, '#6a625a', 16, 0, 4, 236); R(g, '#2a2420', 58, 0, 8, 236); R(g, '#6a625a', 60, 0, 4, 236);
    for (let y = 14; y < 236; y += 22) { R(g, '#2a2420', 18, y, 44, 6); R(g, '#8a8278', 18, y, 44, 3); }
    IMG.escada = c; cen.pecas.escada = { tam: [80, 240], pe: [40, 236], raio: 0 };
  }
  if (!cen.pecas.cofre) {   // o cofre do trem: ferro rebitado, roda de abrir e a âncora do Reino gravada
    const [c, g] = tela(130, 130);
    R(g, '#1a1410', 8, 18, 114, 108); R(g, '#4a4c50', 12, 22, 106, 100); R(g, '#5e6064', 16, 26, 98, 92); R(g, '#3a3c40', 16, 110, 98, 8);
    for (const [x, y] of [[20, 30], [104, 30], [20, 104], [104, 104]]) R(g, '#8a8c90', x, y, 5, 5);
    g.fillStyle = '#2a2c30'; g.beginPath(); g.arc(65, 66, 24, 0, 6.283); g.fill(); g.strokeStyle = '#a8a090'; g.lineWidth = 4; g.beginPath(); g.arc(65, 66, 17, 0, 6.283); g.stroke();
    for (let i = 0; i < 4; i++) { const a = i * 1.571; g.beginPath(); g.moveTo(65, 66); g.lineTo(65 + Math.cos(a) * 22, 66 + Math.sin(a) * 22); g.stroke(); }
    R(g, '#b08a3a', 60, 32, 10, 3); R(g, '#b08a3a', 63, 32, 4, 12); R(g, '#b08a3a', 56, 42, 18, 3);   // a âncora
    IMG.cofre = c; cen.pecas.cofre = { tam: [130, 130], pe: [65, 124], raio: 0 };
  }  if (!cen.pecas.porta_azul) {   // v44: a porta azul da casa que se aluga (tábuas pintadas, a tinta descascando)
    const [c, g] = tela(82, 140);
    R(g, '#1a1410', 0, 0, 82, 140); R(g, '#24405e', 2, 2, 78, 138);
    for (let x = 2; x < 78; x += 19) { R(g, '#3c6ea0', x + 1, 2, 16, 138); R(g, '#4c82b4', x + 2, 2, 3, 138); }
    R(g, '#24405e', 2, 28, 78, 6); R(g, '#24405e', 2, 104, 78, 6);   // as travessas
    for (const [x, y, w, h] of [[14, 46, 6, 10], [48, 72, 9, 6], [30, 120, 7, 8], [60, 14, 5, 8]]) R(g, '#9a7a52', x, y, w, h);   // tinta descascada
    R(g, '#c8a46a', 66, 68, 5, 5); R(g, '#6e5432', 67, 73, 3, 6);   // a maçaneta e o cadeado
    IMG.porta_azul = c; cen.pecas.porta_azul = { tam: [82, 140], pe: [41, 140], raio: 0 };
  }
}
// v45: o que vai dentro das lojas e do bar, e a porta de madeira de fora
function pecasDeDentro(cen, IMG) {
  const tela = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; return [c, g]; };
  const R = (g, cor, x, y, w, h) => { g.fillStyle = cor; g.fillRect(x, y, w, h); };
  const balcao = (nome, w) => {   // tábua grossa por cima, frente de pranchas
    if (cen.pecas[nome]) return;
    const [c, g] = tela(w, 110);
    R(g, '#1a100a', 0, 20, w, 90); R(g, '#5a3a22', 4, 44, w - 8, 62);
    for (let x = 8; x < w - 8; x += 36) { R(g, '#6e4a2c', x, 46, 30, 58); R(g, '#7e5634', x, 46, 30, 4); }
    R(g, '#2a1a0e', 0, 18, w, 30); R(g, '#8a6038', 2, 20, w - 4, 22); R(g, '#a87a4a', 2, 20, w - 4, 5); R(g, '#4a2e18', 2, 40, w - 4, 4);
    IMG[nome] = c; cen.pecas[nome] = { tam: [w, 110], pe: [w / 2, 104], raio: 0 };
  };
  balcao('balcao', 420); balcao('balcao_bar', 640);
  const estante = (nome, enche) => {   // estante com potes, sacos e cantis (o arquivo de reserva da estante de frascos parte dela)
    if (cen.pecas[nome]) return;
    const [c, g] = tela(240, 200);
    R(g, '#1a100a', 6, 0, 228, 196); R(g, '#4a2e1a', 10, 4, 220, 188);
    for (const y of [60, 120, 180]) { R(g, '#2a1a0e', 10, y, 220, 10); R(g, '#7a5434', 10, y, 220, 6); }
    enche(g, R);
    IMG[nome] = c; cen.pecas[nome] = { tam: [240, 200], pe: [120, 196], raio: 0 };
  };
  // a estante vazia: quem enche é a vitrine.js, com o que a loja tem mesmo. Uma de tábua e uma de pedra (a do Tesh)
  for (const [nome, C] of [['estante_vazia', ['#160d08', '#3a2415', '#432a19', '#6a4629', '#8e6238', '#a87a4a', '#2a1a0e']], ['estante_pedra', ['#3a322a', '#5a5046', '#635a4e', '#7a6e60', '#a0927e', '#b8aa94', '#3a322a']]]) {
    if (cen.pecas[nome]) continue;
    const [c, g] = tela(240, 200);
    R(g, C[0], 2, 0, 236, 198); for (let x = 12; x < 228; x += 27) { R(g, C[1], x, 6, 26, 184); R(g, C[2], x, 6, 2, 184); }   // o fundo, de tábuas em pé
    for (let i = 0; i < 26; i++) R(g, C[0], 14 + (i * 53) % 210, 10 + (i * 37) % 170, 1, 5 + i % 7);
    for (const y of [60, 120, 180]) { R(g, 'rgba(0,0,0,.34)', 12, y + 11, 216, 9); R(g, 'rgba(0,0,0,.18)', 12, y + 20, 216, 8); }   // a sombra embaixo de cada tábua
    R(g, 'rgba(0,0,0,.34)', 12, 6, 216, 9);
    for (const y of [60, 120, 180]) { R(g, C[6], 10, y, 220, 11); R(g, C[4], 10, y, 220, 7); R(g, C[5], 10, y, 220, 2); for (let i = 0; i < 7; i++) R(g, C[3], 18 + (i * 61 + y) % 200, y + 3, 14, 1); }
    for (const x of [4, 226]) { R(g, C[3], x, 2, 10, 194); R(g, C[4], x, 2, 3, 194); R(g, C[6], x + 9, 2, 1, 194); for (const y of [64, 124, 184]) R(g, C[0], x + 4, y, 2, 2); }
    R(g, C[4], 2, 0, 236, 6); R(g, C[5], 2, 0, 236, 2); R(g, C[6], 2, 6, 236, 1);
    IMG[nome] = c; cen.pecas[nome] = { tam: [240, 200], pe: [120, 196], raio: 0 };
  }
  estante('estante_util', (g, R) => {
    for (let i = 0; i < 6; i++) { R(g, i % 2 ? '#c8a46a' : '#8a9a6a', 20 + i * 34, 28, 24, 32); R(g, '#3a2a1a', 24 + i * 34, 24, 16, 6); }   // potes
    for (let i = 0; i < 4; i++) { R(g, '#b89a6a', 20 + i * 52, 80, 44, 40); R(g, '#8a6e44', 20 + i * 52, 80, 44, 6); }   // sacos
    for (let i = 0; i < 5; i++) { R(g, '#4a6a8a', 24 + i * 42, 150, 26, 30); R(g, '#7a9aba', 28 + i * 42, 154, 6, 20); }   // cantis
  });
  // v47: os móveis da sua casa
  const peca = (nome, w, h, pe, desenho, raio = 0) => { if (cen.pecas[nome]) return; const [c, g] = tela(w, h); desenho(g); IMG[nome] = c; cen.pecas[nome] = { tam: [w, h], pe, raio }; };
  peca('cama', 270, 150, [135, 146], g => {   // estrado de tábua, colchão de palha, cobertor listrado e travesseiro
    R(g, '#1a100a', 0, 30, 270, 120); R(g, '#5a3a22', 4, 34, 262, 110); R(g, '#3a2414', 4, 122, 262, 22);
    R(g, '#c8b07a', 12, 40, 246, 76); R(g, '#a8905e', 12, 108, 246, 8);
    R(g, '#e8dcc0', 18, 46, 60, 54); R(g, '#c8bca0', 18, 92, 60, 8);
    for (let i = 0; i < 8; i++) R(g, i % 2 ? '#3c6ec0' : '#a63c2c', 86 + i * 21, 42, 21, 70);
    R(g, '#00000033', 86, 104, 168, 8); R(g, '#1a100a', 0, 30, 8, 120); R(g, '#1a100a', 262, 30, 8, 120);
  });
  peca('bau_casa', 110, 84, [55, 80], g => {   // baú de madeira com cintas de ferro e cadeado
    R(g, '#1a100a', 0, 8, 110, 76); R(g, '#6e4a2c', 4, 12, 102, 68); R(g, '#86603a', 4, 12, 102, 22); R(g, '#3a2414', 4, 32, 102, 4);
    R(g, '#5e5650', 16, 12, 8, 68); R(g, '#5e5650', 86, 12, 8, 68); R(g, '#8a827a', 16, 12, 8, 3); R(g, '#8a827a', 86, 12, 8, 3);
    R(g, '#c8a46a', 48, 32, 14, 14); R(g, '#3a2414', 53, 38, 4, 6);
  });
  peca('bancada', 220, 130, [110, 126], g => {   // a bancada do falecido: tampo grosso, pedra de afiar, martelo e lima
    R(g, '#1a100a', 0, 40, 220, 90); R(g, '#3a2414', 10, 70, 16, 56); R(g, '#3a2414', 194, 70, 16, 56); R(g, '#4a2e1a', 26, 96, 168, 8);
    R(g, '#2a1a0e', 0, 40, 220, 32); R(g, '#8a6038', 2, 42, 216, 26); R(g, '#a87a4a', 2, 42, 216, 5);
    R(g, '#6a6e72', 30, 24, 56, 20); R(g, '#9a9ea2', 32, 26, 52, 5);           // a pedra de afiar
    R(g, '#5a3a22', 110, 34, 40, 6); R(g, '#8a8e92', 146, 26, 14, 18);          // o martelo
    R(g, '#a8acb0', 172, 30, 34, 4); R(g, '#5a3a22', 200, 28, 12, 8);           // a lima
    R(g, '#3a2a1a', 120, 50, 20, 14); R(g, '#c8a46a', 124, 52, 12, 4);          // a lata de pregos
  });
  peca('mesa_casa', 130, 100, [65, 96], g => {   // mesinha com caneca e lampião apagado
    R(g, '#1a100a', 0, 30, 130, 70); R(g, '#3a2414', 10, 56, 12, 40); R(g, '#3a2414', 108, 56, 12, 40);
    R(g, '#2a1a0e', 0, 30, 130, 28); R(g, '#7a5434', 2, 32, 126, 22); R(g, '#96683e', 2, 32, 126, 4);
    R(g, '#8a8e92', 30, 16, 16, 18); R(g, '#5e5650', 46, 20, 5, 10); R(g, '#5a3a22', 80, 8, 18, 26); R(g, '#e8c890', 84, 14, 10, 10);
  });
  peca('tapete', 240, 130, [120, 126], g => {   // tapete de lã gasto, com franja
    R(g, '#6a2e22', 6, 6, 228, 118); R(g, '#8a3e2c', 14, 14, 212, 102); R(g, '#c8a046', 30, 30, 180, 4); R(g, '#c8a046', 30, 96, 180, 4);
    for (let i = 0; i < 5; i++) R(g, '#5c405e', 54 + i * 30, 50, 14, 30);
    for (let x = 6; x < 234; x += 8) { R(g, '#c8b894', x, 0, 3, 6); R(g, '#c8b894', x, 124, 3, 6); }
  });
  peca('prateleira', 160, 120, [80, 116], g => {   // prateleira com potes, uma garrafa e um pano dobrado
    R(g, '#1a100a', 4, 0, 152, 116); R(g, '#4a2e1a', 8, 4, 144, 108);
    for (const y of [54, 104]) { R(g, '#2a1a0e', 8, y, 144, 8); R(g, '#7a5434', 8, y, 144, 4); }
    for (let i = 0; i < 4; i++) { R(g, i % 2 ? '#c8a46a' : '#8a9a6a', 16 + i * 34, 24, 22, 30); R(g, '#3a2a1a', 20 + i * 34, 20, 14, 6); }
    R(g, '#3e6a3a', 20, 70, 12, 34); R(g, '#3e6a3a', 23, 62, 6, 10); R(g, '#c8b894', 60, 84, 70, 20); R(g, '#a8987a', 60, 96, 70, 4);
  });
  if (!cen.pecas.porta_loja) {   // porta de tábuas de madeira com tranca
    const [c, g] = tela(82, 140);
    R(g, '#1a1410', 0, 0, 82, 140); R(g, '#3a2414', 2, 2, 78, 138);
    for (let x = 2; x < 78; x += 19) { R(g, '#6e4a2c', x + 1, 2, 16, 138); R(g, '#86603a', x + 2, 2, 3, 138); }
    R(g, '#3a2414', 2, 28, 78, 6); R(g, '#3a2414', 2, 104, 78, 6);
    R(g, '#c8a46a', 64, 66, 6, 6);
    IMG.porta_loja = c; cen.pecas.porta_loja = { tam: [82, 140], pe: [41, 140], raio: 0 };
  }
}
export function montaMundo(cen, IMG, AREIA, SAL) {
  pecasDeDentro(cen, IMG);
  pecasNovas(cen, IMG);
  preparaPecas(cen, IMG);
  pecasDoSal(cen, IMG);
  emprestaPecas(cen, IMG);   // v62: o que ainda não tem desenho usa uma peça parecida
  const coisas = [];
  function poe(nome, x, y, extra = {}) {
    const p = cen.pecas[nome];
    const c = { tipo: 'peca', nome, x, y, img: IMG[nome], ox: p.pe[0], oy: p.pe[1], raio: p.raio, ...extra };
    coisas.push(c);
    return c;
  }
  const L = PLANTA, RUAS = RUAS0, TRILHAS = TRILHAS0, VEIOS = VEIOS0;
  // Posto 7: o ônibus da Zuleica com barris e caixotes em volta
  poe('onibus', L.onibus.x, L.onibus.y, { caixas: [[-236, -38, 472, 70], [-92, 34, 160, 34]] });
  poe('barril', L.onibus.x + 290, L.onibus.y + 85); poe('barril', L.onibus.x + 335, L.onibus.y + 48);
  poe('caixote', L.onibus.x - 205, L.onibus.y + 85, { usa: 'furto', dono: 'zuleica', alcance: 90, furtadoDia: -1 }); poe('caixote', L.onibus.x - 250, L.onibus.y + 50);
  // o poço
  poe('poco', L.poco.x, L.poco.y, { usa: 'poco', alcance: 120 });
  poe('barril', L.poco.x + 135, L.poco.y + 40); poe('caixote', L.poco.x - 140, L.poco.y + 50);
  // a cisterna, a barraca e a esteira da Dona Celeste
  poe('cisterna', L.cisterna.x, L.cisterna.y, { caixas: [[-82, -30, 84, 36], [12, -20, 98, 44]] });
  coisas.push({ tipo: 'ponto', x: L.cisterna.x - 40, y: L.cisterna.y + 40, usa: 'torneira', alcance: 90 });
  poe('esteira', L.cisterna.x + 250, L.cisterna.y + 50, { usa: 'esteira', alcance: 90, chao: true });
  poe('caixote', L.cisterna.x + 175, L.cisterna.y - 10);
  // acampamento dos bandidos
  const A = L.acampamento;
  poe('tenda', A.x + 30, A.y - 110);
  const fogueira = poe('fogueira', A.x - 20, A.y + 60, { fogo: true });
  poe('barril', A.x + 220, A.y - 60); poe('caixote', A.x - 170, A.y - 80); poe('caixote', A.x - 205, A.y - 40);
  const caixaF = poe('caixa_ferramentas', A.x + 170, A.y + 10, { usa: 'ferramentas', alcance: 105, raio: 0 });
  const jaula = poe('jaula', A.x - 280, A.y + 170, { usa: 'jaula', alcance: 115, caixas: [[-54, -40, 108, 46]] });
  // Posto avançado da Ferrugem: barraca, armaria, barris, caixotes e lampiões
  const F = L.ferrugem;
  poe('tenda', F.x - 160, F.y - 70);
  poe('caixote', F.x + 90, F.y - 40); poe('caixote', F.x + 130, F.y - 10, { usa: 'furto', dono: 'ferrugem', alcance: 90, furtadoDia: -1 }); poe('caixote', F.x + 100, F.y + 20);
  poe('barril', F.x - 260, F.y + 30); poe('barril', F.x + 210, F.y - 60);
  poe('mural', F.x - 30, F.y + 60, { usa: 'mural', alcance: 110 });
  poe('lampiao', F.x - 70, F.y + 120, { luz: true }); poe('lampiao', F.x + 170, F.y + 110, { luz: true });
  // a ossada gigante
  poe('ossada', L.ossada.x, L.ossada.y);
  // ---------- o Ponto Final: praça com poço, o bar A Última Gota ao norte, três barracas ao sul e casas em volta ----------
  // as peças partidas em fundo e frente deixam quem atende ficar entre as duas (ordem = o y usado para ordenar o desenho)
  const C = L.cidade, bar = { x: C.x, y: C.y - 230 };
  poe('bar_fundo', bar.x, bar.y, { ordem: bar.y - 90, caixas: [[-190, -100, 380, 18], [-200, -90, 20, 150], [180, -90, 20, 150]] });
  poe('bar_frente', bar.x, bar.y, { ordem: bar.y - 2, caixas: [[-180, -38, 270, 32]] });
  const mesas = [[bar.x - 120, bar.y + 50], [bar.x + 60, bar.y + 70], [bar.x - 250, bar.y + 150], [bar.x + 240, bar.y + 140]]
    .map(([x, y]) => poe('mesa_bar', x, y));
  poe('poco', C.x, C.y + 90, { usa: 'poco', alcance: 120 });
  // as três lojas: cada uma numa casa de verdade, espalhadas pela cidade, com o balcão na porta (quem vende fica atrás dele)
  const LOJAS_CASA = [['armas', 'galpao', 7450, 4250], ['utilidades', 'casa_chapa', 9450, 4250], ['roupas', 'casa_sobrado', 7450, 5020]];
  const barracas = LOJAS_CASA.map(([t, casa, x, y]) => {
    const pg = cen.pecas[casa], fundoCasa = y - 64;   // a casa logo atrás do balcão
    const pz = { galpao: [-344, -164, 688, 328], casa_chapa: [-212, -144, 424, 280], casa_sobrado: [-292, -152, 528, 304] }[casa];
    const hy = fundoCasa - (pz[1] + pz[3]);
    poe(casa, x, hy, { caixas: [pz] });
    poe('barraca_' + t + '_fundo', x, y, { ordem: y - 50, caixas: [[-86, -52, 172, 8]] });
    poe('barraca_' + t + '_frente', x, y, { ordem: y + 40, caixas: [[-86, 12, 172, 30], [-92, -50, 8, 92], [84, -50, 8, 92]] });
    poe('placa_' + t, x + pz[0] + pz[2] - 40, y + 36, { caixas: [[-8, -6, 16, 12]] });
    void pg;
    return { t, x, y, casa, hy };
  });
  for (const [x, y] of [[C.x - 420, C.y - 40], [C.x + 420, C.y - 40], [C.x - 420, C.y + 250], [C.x + 420, C.y + 250]]) poe('bandeirola', x, y);
  for (const [x, y] of [[C.x - 300, C.y + 60], [C.x + 300, C.y + 60], [C.x - 200, bar.y + 120], [C.x + 220, bar.y + 110], [C.x + 150, C.y + 240], [7800, 4060], [6600, 3180], [5000, 2080]])
    poe('lampiao', x, y, { luz: true });
  poe('barril', bar.x + 230, bar.y - 40); poe('barril', bar.x + 270, bar.y - 10); poe('caixote', bar.x - 250, bar.y - 30);
  poe('caixote', C.x + 520, C.y + 430); poe('barril', C.x - 520, C.y + 420);
  const fogueiraCidade = poe('fogueira', C.x - 160, C.y + 120, { fogo: true });
  // ---------- o resto do Ponto Final: muralha com portal ao norte, quarteirões de casas (só por fora), palmeiras ----------
  const PEGADA = {   // o retângulo que cada casa ocupa no chão (relativo ao pé da peça)
    casa_barro: [-122, -78, 244, 150], casa_chapa: [-106, -72, 212, 140], casa_sobrado: [-146, -76, 264, 152],
    casa_cupula: [-88, -82, 176, 164], galpao: [-172, -82, 344, 164],
  };
  const retDe = c => c.caixas ? c.caixas.map(([bx, by, bw, bh]) => [c.x + bx, c.y + by, bw, bh]) : c.raio ? [[c.x - c.raio, c.y - c.raio * 0.6, c.raio * 2, c.raio * 1.2]] : [];
  const cruza = (a, b, m) => a[0] < b[0] + b[2] + m && b[0] < a[0] + a[2] + m && a[1] < b[1] + b[3] + m && b[1] < a[1] + a[3] + m;
  const naRua = (r, m) => RUAS.some(([[ax, ay], [bx, by]]) => { for (let t = 0; t <= 1; t += 0.01) { const x = ax + (bx - ax) * t, y = ay + (by - ay) * t; if (x > r[0] - m && x < r[0] + r[2] + m && y > r[1] - m && y < r[1] + r[3] + m) return true; } return false; });
  const livre = (r, m = 36) => !naRua(r, 70) && coisas.every(c => Math.abs(c.x - r[0] - r[2] / 2) > r[2] / 2 + 800 || Math.abs(c.y - r[1] - r[3] / 2) > r[3] / 2 + 600 || retDe(c).every(q => !cruza(q, r, m)));
  const praca = (x, y) => ((x - C.x) / 560) ** 2 + ((y - C.y - 100) / 420) ** 2 < 1;
  // a muralha em volta da cidade inteira: o portal ao norte é a única entrada (com dois guardas)
  const MUR = MURALHA;
  poe('portal', 7900, MUR.y0, { caixas: [[-304, -44, 88, 88], [216, -44, 88, 88]] });
  poe('mural', 8200, 3480, { usa: 'quadro', alcance: 115 });   // v42: o Quadro do Ponto Final, logo depois do portal
  for (let x = MUR.x0 + 224; x <= MUR.x1 - 224 + 1; x += 448) {
    if (Math.abs(x - 7900) > 600) poe('muro_barro', x, MUR.y0, { caixas: [[-224, -24, 448, 46]] });
    poe('muro_barro', x, MUR.y1, { caixas: [[-224, -24, 448, 46]] });
  }
  for (const x of [MUR.x0 - 26, MUR.x1 + 26]) for (let y = MUR.y0 + 230; y <= MUR.y1 + 10; y += 224) poe('muro_lado', x, y, { caixas: [[-26, -226, 52, 228]] });
  // as casas: o dobro do tamanho de antes, poucas e grandes, sempre fora das ruas (para ninguém ficar preso)
  const PEGADA2 = Object.fromEntries(Object.entries(PEGADA).map(([k, [a, b, c, d]]) => [k, [a * 2, b * 2, c * 2, d * 2]]));
  // v44: a casa da porta azul, na rua de baixo: aluga-se (ou compra-se, consertando o telhado). A placa do lado da porta é a entrada.
  const minhaCasa = poe('casa_barro', 9150, 4900, { caixas: [PEGADA2.casa_barro] });
  poe('porta_azul', 9150 - 101, 4900 + 68, { ordem: 4900 + 3 });
  const placaCasa = poe('placa_casa', 9150 - 48, 4900 + 100, { caixas: [[-8, -6, 16, 12]], usa: 'casa', alcance: 150 });
  const TIPOS = ['casa_barro', 'casa_barro', 'casa_chapa', 'casa_sobrado', 'casa_cupula', 'casa_cupula', 'galpao'];
  for (let y = 3780; y <= 5420; y += 300) for (let x = 7000; x <= 9900; x += 330) {
    const px = x + entre(-50, 50), py = y + entre(-40, 40);
    if (praca(px, py)) continue;
    for (const tipo of [TIPOS[sorte() * TIPOS.length | 0], 'casa_cupula']) {
      const pg = PEGADA2[tipo], r = [px + pg[0], py + pg[1], pg[2], pg[3]];
      if (r[0] < MUR.x0 + 70 || r[0] + r[2] > MUR.x1 - 70 || r[1] < MUR.y0 + 60 || r[1] + r[3] > MUR.y1 - 60 || !livre(r, 60)) continue;
      poe(tipo, px, py, { caixas: [pg] });
      if (sorte() < 0.45) {   // um barril ou caixote do lado da porta
        const dx = entre(-pg[2] / 2 + 30, pg[2] / 2 - 30), q = [px + dx - 30, py + pg[1] + pg[3] + 10, 60, 40];
        if (livre(q, 10)) poe(sorte() < 0.5 ? 'barril' : 'caixote', px + dx, py + pg[1] + pg[3] + 30);
      }
      break;
    }
  }
  // caixas d'água, palmeiras e lampiões nas ruas
  for (const [x, y] of [[7300, 3800], [9500, 4900], [8800, 3450], [7250, 5000]]) {
    const r = [x - 36, y - 36, 72, 72];
    if (livre(r)) poe('caixa_dagua', x, y, { raio: 0, caixas: [[-33, -33, 6, 6], [27, -33, 6, 6], [-33, 27, 6, 6], [27, 27, 6, 6]] });
  }
  for (let k = 0, t = 0; k < 22 && t < 400; t++) {
    const pr = k < 7, a = sorte() * 6.283;
    const x = pr ? C.x + Math.cos(a) * 600 : entre(6900, 9900), y = pr ? C.y + 100 + Math.sin(a) * 450 : entre(3450, 5300);
    if (!livre([x - 16, y - 10, 32, 20], 24)) continue;
    poe('palmeira', x, y); k++;
  }
  for (const [[ax, ay], [bx, by]] of RUAS) {
    const n = Math.floor(Math.hypot(bx - ax, by - ay) / 460);
    for (let i = 1; i <= n; i++) {
      const t = i / (n + 1), lado = i % 2 ? 1 : -1, hor = Math.abs(by - ay) < 10;
      const x = ax + (bx - ax) * t + (hor ? 0 : lado * 96), y = ay + (by - ay) * t + (hor ? lado * 80 : 0);
      if (!praca(x, y) && livre([x - 14, y - 10, 28, 20], 20)) poe('lampiao', x, y, { luz: true });
    }
  }
  poe('lampiao', 7900 - 175, 3350, { luz: true }); poe('lampiao', 7900 + 175, 3350, { luz: true });

  // os cantos da muralha: o passo das peças não fecha a conta no leste e no sul, então a última encosta no fim, por cima da anterior
  // (depois das casas, para não mudar o lugar de nada sorteado)
  for (const x of [7402, 8378]) poe('muro_barro', x, MUR.y0, { caixas: [[-224, -24, 448, 46]] });   // e os dois vãos ao lado do portal
  for (const y of [MUR.y0, MUR.y1]) poe('muro_barro', MUR.x1 - 224, y, { caixas: [[-224, -24, 448, 46]] });
  for (const x of [MUR.x0 - 26, MUR.x1 + 26]) poe('muro_lado', x, MUR.y1 + 10, { caixas: [[-26, -226, 52, 228]] });
  // lampiões ao longo das trilhas (acendem à noite)
  const LAMP0 = [[1530, 1440], [2560, 1160], [2990, 1110], [990, 730], [640, 660], [1760, 2430], [3460, 1360]];
  LAMP0.forEach(([x, y]) => poe('lampiao', x, y, { luz: true }));
  // montes de ferro velho
  const MONTES = [[700, 1100], [1900, 700], [3300, 800], [2300, 1800], [1100, 2050], [2600, 2400], [3400, 2200], [500, 2500],
    [3980, 1700], [4120, 1200], [2150, 2780], [3000, 520], [420, 320], [1600, 360], [5600, 2700], [7100, 3000], [9300, 5200], [6300, 4300]]
    .map(([x, y], i) => poe('sucata', x, y, { usa: 'sucata', alcance: 105, n: i, vazioDia: -1, brilho: sorte() * 3 }));
  // veios de minério e a salina
  const veios = VEIOS.map(([min, x, y], i) => poe(MINERIO[min].img, x, y, { usa: 'veio', min, n: i, carga: MINERIO[min].carga, alcance: 110 }));
  for (let k = 0; k < 14; k++) { const a = sorte() * 6.28, d = 60 + sorte() * 260; poe('sal', L.salina.x + Math.cos(a) * d, L.salina.y + Math.sin(a) * d * 0.5, { chao: true }); }
  // pedras, arbustos e sal, espalhados sem cair em cima dos lugares e das trilhas
  const longe = (x, y, d) => coisas.every(c => Math.hypot(c.x - x, c.y - y) > d + (c.raio || 40)) &&
    Object.values(L).every(l => Math.hypot(l.x - x, l.y - y) > 330) && !(x > 6600 && x < 10200 && y > 3150 && y < 5600) &&
    TRILHAS.every(t => t.every(([tx, ty]) => Math.hypot(tx - x, ty - y) > 130));
  for (const [x, y] of [[300, 1300], [2050, 980], [3600, 620], [1000, 2650], [4100, 2600], [2950, 1820], [620, 200], [3300, 2700], [4200, 400]])
    if (longe(x, y, 60)) poe('pedra_grande', x, y);
  const EXTRA = { sal: { chao: true }, arbusto: { usa: 'galho', alcance: 95 } };
  const espalha = (nome, n, d, x0 = 80, y0 = 220, x1 = VW0 - 80, y1 = VH0 - 40) => { for (let i = 0, t = 0; i < n && t < 3000; t++) { const x = entre(x0, x1), y = entre(y0, y1); if (longe(x, y, d)) { poe(nome, x, y, { ...(EXTRA[nome] || {}), galhoDia: -1 }); i++; } } };
  espalha('pedra_pequena', 34, 90); espalha('arbusto', 30, 110); espalha('sal', 18, 80);
  espalha('arbusto', 22, 110, 200, 300, 4600, 3000);   // mais galho seco perto do começo e da estrada
  espalha('arbusto', 12, 110, 5200, 3000, 6600, 6000);

  // da planta para o mapa de verdade: cada coisa vai junto com o seu lugar
  // v45: o bar e as lojas viram casas de verdade, com porta para entrar (feito depois de espalhar as casas, para o resto
  // da cidade sair igual). As barracas da frente e o bar aberto saem; quem atendia vai lá para dentro.
  const sai = n => { for (let i = coisas.length - 1; i >= 0; i--) if (coisas[i].nome === n) coisas.splice(i, 1); };
  for (const t of ['armas', 'utilidades', 'roupas']) { sai('barraca_' + t + '_fundo'); sai('barraca_' + t + '_frente'); }
  sai('bar_fundo'); sai('bar_frente');
  for (const c of coisas) if ((c.nome === 'barril' || c.nome === 'caixote') && Math.abs(c.x - bar.x) < 300 && c.y < bar.y + 10 && c.y > bar.y - 80) { c.x += c.x > bar.x ? 140 : -150; c.y += 60; }
  const pzBar = [-292, -152, 528, 304], frenteBar = bar.y - 30;
  poe('casa_sobrado', bar.x, frenteBar - (pzBar[1] + pzBar[3]), { caixas: [pzBar] });
  const portas = [];
  // a porta de madeira tampa o vão de porta que o desenho da casa já tem (medido na imagem: o meio do vão e o pé da parede)
  const VAO = { galpao: -65, casa_chapa: 67, casa_sobrado: 80, casa_barro: -97 };
  const porta = (id, casa, hx, hy) => {
    const x = hx + VAO[casa], y = hy + 76;
    poe('porta_loja', x, y, { ordem: y - 2 }); portas.push(coisas[coisas.length - 1]);
    const pt = { tipo: 'ponto', x, y: hy + 170, usa: 'entrar', casa: id, alcance: 140 }; coisas.push(pt); portas.push(pt);
  };
  const hyBar = frenteBar - (pzBar[1] + pzBar[3]);
  porta('bar', 'casa_sobrado', bar.x, hyBar);
  poe('placa_bar', bar.x + 170, frenteBar + 40, { caixas: [[-8, -6, 16, 12]] });
  for (const b of barracas) porta(b.t, b.casa, b.x, b.hy);
  const muda = o => { const [x, y] = estica(o.x, o.y); if (o.ordem !== undefined) o.ordem += y - o.y; o.x = x; o.y = y; };
  coisas.forEach(muda); muda(bar); barracas.forEach(muda);
  // v46: um lampião no meio de cada trilha do começo, e nada de pedra, arbusto ou sal em cima das trilhas novas
  for (const t of TRILHAS_E().slice(0, 5)) { const [x, y] = t[t.length >> 1]; poe('lampiao', x + 70, y - 20, { luz: true }); }
  { const TR = TRILHAS_E().slice(0, 6);
    for (let i = coisas.length - 1; i >= 0; i--) { const c = coisas[i]; if (['pedra_pequena', 'arbusto', 'sal', 'pedra_grande'].includes(c.nome) && TR.some(t => t.some((p, j) => j && distSeg(c.x, c.y, t[j - 1], p) < 150))) coisas.splice(i, 1); } }
  for (const pt of portas) if (pt.usa === 'entrar') CASAS.find(c => c.id === pt.casa).porta = { x: pt.x, y: pt.y };
  CASAS.find(c => c.id === 'casa').porta = { x: placaCasa.x - 50, y: placaCasa.y + 10 };   // v47: sair da sua casa dá na placa da porta azul
  // o lado de dentro: balcão, estante, lampiões, a saída, e no bar mesas e barris
  for (const C of CASAS) {
    if (C.fundo) continue;   // v65: mobiliadas depois de tingir as peças (a laje rosa nasce lá)
    const [x, y, w, h] = C.sala, mx = x + w / 2, bar_ = C.id === 'bar';
    coisas.push({ tipo: 'ponto', x: mx, y: y + h + 20, usa: 'sair', casa: C.id, alcance: 120 });
    if (C.velha) { mobiliaCobre(C, poe, coisas); continue; }   // a cidade velha (cobre.js)
    if (C.vila) { mobiliaVila(C, poe, (a, b) => luzDeParede(coisas, a, b), (a, b, m) => (m ? velaNaMesa(coisas, a, b) : velaNaMesa(coisas, a, b, 72, 320)), coisas); continue; }
    if (C.id === 'casa' || C.id === 'base') {   // v47: a sua casa por dentro (v63: e a que você constrói)
      const B = C.id === 'base';
      poe('tapete', mx, y + 300, { chao: true });
      poe('cama', x + 150, y + 140, { caixas: [[-135, -112, 270, 116]], usa: B ? 'camaB' : 'cama', alcance: 170 });
      poe('bau_casa', x + 350, y + 70, { caixas: [[-55, -40, 110, 44]], usa: B ? 'bauB' : 'bauCasa', alcance: 120 });
      poe('prateleira', x + 500, y + 16, { caixas: [[-76, -20, 152, 24]] });
      if (!B) poe('bancada', x + w - 130, y + 120, { caixas: [[-110, -50, 220, 54]], usa: 'bancadaCasa', alcance: 150 });
      poe('mesa_casa', x + w - 110, y + h - 80, { caixas: [[-65, -40, 130, 44]] });
      poe('barril', x + 40, y + h - 40); poe('caixote', x + 90, y + h - 20);
      luzDeParede(coisas, x + 34, y); luzDeParede(coisas, x + w - 34, y);
      continue;
    }
    if (C.branca) {   // v60: a Galeria, a casa de cura e a casa de banhos
      if (C.id === 'galeria') {
        poe('balcao', mx, y + 170, { caixas: [[-210, -40, 420, 44]] }); velaNaMesa(coisas, mx - 150, y + 170, 72, 320); poe('estante_vazia', mx - 180, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja: 'perolino', n: 0, de: 2 } }); poe('estante_vazia', mx + 180, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja: 'perolino', n: 1, de: 2 } });
        poe('vitrine', x + 150, y + 370, { caixas: [[-122, -70, 244, 78]] }); poe('vitrine', x + w - 150, y + 370, { caixas: [[-122, -70, 244, 78]] });
      } else if (C.id === 'cura') {
        for (const dx of [130, w - 130]) { poe('leito', x + dx, y + 150, { caixas: [[-96, -70, 180, 84]] }); poe('leito', x + dx, y + 350, { caixas: [[-96, -70, 180, 84]] }); }
        poe('estante_vazia', mx, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja: 'alva', n: 0, de: 1 } });
      } else {
        poe('tanque', x + 260, y + 200, { caixas: [[-172, -126, 344, 160]], usa: 'banho', alcance: 230 }); poe('vitrine', x + w - 150, y + 150, { caixas: [[-122, -70, 244, 78]] });
      }
      poe('palmeira_vaso', x + 34, y + h - 24, { caixas: [[-34, -24, 68, 32]] }); poe('palmeira_vaso', x + w - 34, y + h - 24, { caixas: [[-34, -24, 68, 32]] });
      luzDeParede(coisas, x + 34, y); luzDeParede(coisas, mx, y); luzDeParede(coisas, x + w - 34, y);
      continue;
    }
    if (C.id === 'quartel') {   // v59: a Intendência de um lado, os beliches do outro, e no fundo uma cadeira que ninguém ocupa
      poe('balcao', x + 260, y + 170, { caixas: [[-210, -40, 420, 44]] }); velaNaMesa(coisas, x + 390, y + 170, 72, 320);
      poe('estante_vazia', x + 150, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja: 'quartel', n: 0, de: 2 } }); poe('estante_vazia', x + 390, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja: 'quartel', n: 1, de: 2 } });
      poe('cadeira_ferro', x + 690, y + 150, { usa: 'cadeiraF', alcance: 150 });
      for (const [dx, dy] of [[930, 140], [1130, 140], [930, 400], [1130, 400]]) poe('beliche', x + dx, y + dy);
      poe('mesa_bar', x + 300, y + 440); velaNaMesa(coisas, x + 302, y + 440); poe('barril', x + 40, y + h - 30); poe('caixote', x + 90, y + h - 12);
      luzDeParede(coisas, x + 34, y); luzDeParede(coisas, x + 540, y); luzDeParede(coisas, x + w - 34, y);
      continue;
    }
    if (C.mata) {   // v62: a farmácia, o hotel e a copa
      const ponto = (usa, dx, dy, alcance = 110) => coisas.push({ tipo: 'ponto', x: x + dx, y: y + dy, usa, alcance });
      if (C.id === 'farmacia') {
        poe('estante_frascos', x + 210, y + 8, { caixas: [[-130, -20, 260, 26]], usa: 'frascosV', alcance: 130 }); poe('estante_frascos', x + w - 190, y + 8, { caixas: [[-130, -20, 260, 26]] });
        ponto('paredeV', w / 2, 20, 100); poe('balcao', mx + 60, y + 230, { caixas: [[-210, -40, 420, 44]], usa: 'cartasV', alcance: 150 }); velaNaMesa(coisas, mx + 200, y + 230, 72, 320);
        poe('moita', x + 60, y + h - 30, { raio: 0 }); poe('moita', x + w - 40, y + h - 60, { raio: 0 });
      } else if (C.id === 'hotel') {
        poe('quadro_chaves', mx, y + 6, { caixas: [[-100, -20, 200, 24]] }); poe('balcao', mx, y + 170, { caixas: [[-210, -40, 420, 44]] }); velaNaMesa(coisas, mx + 150, y + 170, 72, 320); ponto('livroV', w / 2 - 170, 196, 80);
        poe('cama', x + w - 140, y + 330, { caixas: [[-135, -112, 270, 116]], usa: 'camaV', alcance: 170 }); poe('tapete', mx - 60, y + 310, { chao: true });
        poe('palmeira_vaso', x + 36, y + 60, { caixas: [[-34, -24, 68, 32]] }); poe('palmeira_vaso', x + 36, y + h - 24, { caixas: [[-34, -24, 68, 32]] }); poe('moita', x + w - 50, y + 60, { raio: 0 });
      } else {
        poe('rede', x + 140, y + 130); poe('rede', x + w - 140, y + 130); poe('tapete', mx, y + 290, { chao: true }); poe('jarro', x + 50, y + h - 30); poe('mesa_casa', x + w - 100, y + h - 40, { caixas: [[-65, -40, 130, 44]] });
      }
      luzDeParede(coisas, x + 34, y); luzDeParede(coisas, x + w - 34, y); if (C.id === 'copa') luzDeParede(coisas, mx, y);
      continue;
    }
    if (C.id === 'postoD') {   // v64: o posto que a areia tenta engolir. Alguém deixa um lampião aceso
      poe('balcao', mx + 40, y + 160, { caixas: [[-210, -40, 420, 44]], usa: 'livroD', alcance: 150 }); poe('prateleira', x + 90, y + 16, { caixas: [[-76, -20, 152, 24]], usa: 'latasD', alcance: 120 });
      poe('cama', x + w - 145, y + 330, { caixas: [[-135, -112, 270, 116]], usa: 'camaD', alcance: 170 }); poe('barril', x + 44, y + h - 40); poe('caixote', x + 100, y + h - 24);
      luzDeParede(coisas, x + w - 40, y); continue;
    }
    if (C.rocha) { dentroDaRocha(C, poe, coisas); continue; }
    poe(bar_ ? 'balcao_bar' : 'balcao', bar_ ? x + 330 : mx, y + 170, { caixas: [[bar_ ? -320 : -210, -40, bar_ ? 640 : 420, 44]] });
    velaNaMesa(coisas, bar_ ? x + 560 : mx - 150, y + 170, 72, 320); velaNaMesa(coisas, bar_ ? x + 110 : mx + 150, y + 170, 72, 320);
    const loja = { armas: 'bento', utilidades: 'lauro', roupas: 'iris', bar: 'tonha' }[C.id];   // o que está na tábua é o que a loja tem (vitrine.js)
    poe('estante_vazia', bar_ ? x + 200 : mx - 180, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja: loja, n: 0, de: 2 } }); poe('estante_vazia', bar_ ? x + 460 : mx + 180, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja: loja, n: 1, de: 2 } });
    luzDeParede(coisas, x + 34, y); luzDeParede(coisas, x + w - 34, y);
    if (bar_) {
      for (const [dx, dy] of [[w - 150, 150], [w - 170, 430], [180, 420], [480, 470]]) { poe('mesa_bar', x + dx, y + dy); velaNaMesa(coisas, x + dx + 2, y + dy); }
      poe('barril', x + w - 40, y + 200); poe('barril', x + w - 40, y + 250); poe('caixote', x + 40, y + 560);
    } else poe(C.id === 'armas' ? 'barril' : 'caixote', x + 40, y + h - 40);
  }
  // ---------- v42: a Vila do Trilho, o oásis, a Estação Velha e os túneis (já no mapa de verdade) ----------
  const fora = c => ['pedra_pequena', 'arbusto', 'sal', 'pedra_grande'].includes(c.nome) && (dentroTunel(c.x, c.y, 300) || pertoFerro(c.x, c.y, 160) ||
    ['vila', 'oasis', 'estacao', 'guilda'].some(k => Math.hypot(c.x - LUGAR[k].x, c.y - LUGAR[k].y) < 900) || Math.hypot(c.x - LUGAR.naves.x, c.y - LUGAR.naves.y) < 1900);
  for (let i = coisas.length - 1; i >= 0; i--) if (fora(coisas[i])) coisas.splice(i, 1);
  const casa = (tipo, x, y) => poe(tipo, x, y, { caixas: [PEGADA2[tipo]] });
  const V = LUGAR.vila;   // a vila: a estaçãozinha do trilho, casas de barro em volta do poço
  casa('galpao', V.x, V.y - 440); casa('casa_barro', V.x - 700, V.y - 260); casa('casa_cupula', V.x + 600, V.y - 280);
  casa('casa_chapa', V.x - 1050, V.y + 650); casa('casa_barro', V.x + 600, V.y + 650);
  poe('poco', V.x, V.y + 20, { usa: 'poco', alcance: 120 });
  for (const [x, y] of [[V.x - 250, V.y - 60], [V.x + 280, V.y - 60], [V.x + 20, V.y + 420], [V.x - 1100, V.y + 40]]) poe('lampiao', x, y, { luz: true });
  const fogoVila = poe('fogueira', V.x - 150, V.y + 480, { fogo: true });
  for (const [x, y] of [[V.x - 1450, V.y - 350], [V.x + 1100, V.y + 50], [V.x + 1000, V.y - 300]]) poe('palmeira', x, y);
  poe('barril', V.x + 360, V.y - 180); poe('caixote', V.x - 350, V.y - 200); poe('caixote', V.x - 400, V.y - 160);
  const O = OASIS;   // o oásis: água de verdade, palmeiras com tâmara e o esqueleto do chefe da estação
  coisas.push({ tipo: 'peca', nome: 'lago', x: O.x, y: O.y, oculto: true, raio: O.rx });
  coisas.push({ tipo: 'ponto', x: O.x, y: O.y + O.ry + 40, usa: 'lago', alcance: 140 });
  for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 + 0.3; poe('palmeira', O.x + Math.cos(a) * (O.rx + 190), O.y + Math.sin(a) * (O.ry + 140), i % 2 ? {} : { usa: 'tamareira', alcance: 110, colheuDia: -1 }); }
  poe('esqueleto', O.x + 620, O.y + 330, { usa: 'esqueleto', alcance: 110, chao: true });
  poe('pedra_grande', O.x - 720, O.y - 200); poe('pedra_grande', O.x + 760, O.y - 140);
  for (const [x, y] of [[O.x - 520, O.y + 330], [O.x + 380, O.y - 380], [O.x - 300, O.y - 420]]) poe('arbusto', x, y, { usa: 'galho', alcance: 95, galhoDia: -1 });
  const E = LUGAR.estacao;   // a estação: o prédio, vagões tombados fora do trilho e a boca do túnel
  casa('galpao', E.x - 100, E.y - 420);
  const vagao = { caixas: [[-236, -38, 472, 70], [-92, 34, 160, 34]] };
  poe('onibus', E.x - 1400, E.y - 400, vagao); poe('onibus', E.x - 500, E.y + 400, vagao);
  const boca = poe('boca', TUNEL.boca.x, TUNEL.boca.y, { usa: 'tunel', alcance: 140, caixas: [[-114, -170, 30, 170], [84, -170, 30, 170]] });
  for (const [x, y] of [[E.x + 160, E.y + 60], [E.x - 400, E.y - 120]]) poe('lampiao', x, y, { luz: true });
  poe('caixote', E.x + 520, E.y - 120); poe('barril', E.x + 560, E.y - 60);
  [[E.x - 700, E.y], [E.x + 700, E.y - 100], [E.x + 100, E.y + 700]].forEach(([x, y]) => MONTES.push(poe('sucata', x, y, { usa: 'sucata', alcance: 105, n: MONTES.length, vazioDia: -1, brilho: sorte() * 3 })));
  // v49: o Posto da Guilda das Caravanas: armazém, estábulo com cocho, a bandeira, o poço e a tenda da guarda
  const GU = LUGAR.guilda;
  casa('galpao', GU.x - 250, GU.y - 460);
  const estabulo = poe('estabulo', GU.x + 520, GU.y - 120, { caixas: [[-282, -150, 30, 50], [252, -150, 30, 50], [-282, -10, 30, 20], [252, -10, 30, 20]] });
  poe('bandeira_guilda', GU.x - 40, GU.y - 120); poe('bandeira_guilda', GU.x + 860, GU.y + 190);
  const pocoGuilda = poe('poco', GU.x - 500, GU.y + 150, { usa: 'poco', alcance: 120 });
  poe('tenda', GU.x + 30, GU.y + 420, { caixas: [[-120, -40, 240, 50]] });
  const fogoGuilda = poe('fogueira', GU.x - 120, GU.y + 230, { fogo: true });
  for (const [x, y] of [[GU.x + 200, GU.y - 60], [GU.x - 380, GU.y - 60], [GU.x + 900, GU.y - 300]]) poe('lampiao', x, y, { luz: true });
  for (const [x, y, t] of [[GU.x + 40, GU.y - 300, 'caixote'], [GU.x + 90, GU.y - 270, 'caixote'], [GU.x - 520, GU.y - 280, 'barril'], [GU.x - 470, GU.y - 250, 'barril'], [GU.x + 280, GU.y + 300, 'caixote']]) poe(t, x, y);
  // v49: o Cemitério de Naves: cascos de navio de antes da Secagem meio enterrados, âncoras, mastros e ossada de ferro
  const NV = LUGAR.naves;
  const naves = NAVES.map(([x, y], i) => poe('nave', x, y, { usa: 'nave', n: i, alcance: 190, caixas: [[-260, -70, 520, 96]] }));
  for (const [x, y] of [[15900, 23300], [17300, 23500], [18900, 24600], [16000, 25700], [17500, 25900]]) poe('ancora', x, y);
  for (const [x, y] of [[16800, 23200], [18700, 23800], [15200, 25300], [17200, 24700]]) poe('mastro', x, y);
  for (const [x, y] of [[NV.x - 900, NV.y - 300], [NV.x + 700, NV.y + 400], [NV.x - 400, NV.y + 1300], [NV.x + 1500, NV.y - 200]]) poe('pedra_grande', x, y);
  // os túneis: escada de volta, o salão das Correntes com duas jaulas, a descida, o pátio do Capataz e o cofre
  poe('escada', 31130, 131064, { usa: 'subir', alcance: 130, ordem: 131000 });
  for (const [x, y] of [[31800, 131064], [33620, 130866], [35100, 130866], [34240, 132600], [33420, 133366], [35360, 133366], [36200, 133866]]) poe('lampiao', x, y, { luz: true });
  const fogoTunel = poe('fogueira', 34300, 131420, { fogo: true });
  poe('caixote', 33640, 131940); poe('caixote', 33700, 131900); poe('barril', 35120, 131930); poe('barril', 35060, 131960);
  const jaulasT = [[34800, 131040], [35000, 131520]].map(([x, y], i) => poe('jaula', x, y, { usa: 'jaulaT', n: i, alcance: 115, caixas: [[-54, -40, 108, 46]] }));
  poe('pedra_grande', 33900, 133900); poe('pedra_grande', 34950, 134350);
  const cofre = poe('cofre', 35980, 133960, { usa: 'cofre', alcance: 130, caixas: [[-56, -30, 112, 34]] });
  // o deserto entre os lugares ficou maior: mais pedra, arbusto e sal para ele não ficar vazio (com o mapa de verdade)
  const LUG = Object.values(LUGAR).filter(l => l !== LUGAR.fendas && l !== LUGAR.raspagem), TR = TRILHAS_E().filter(t => t !== TRILHA_SAL), CC = [...estica(CID[0] + 1, CID[1] + 1), ...estica(CID[2] - 1, CID[3] - 1)];
  const longe2 = (x, y, d) => coisas.every(c => Math.abs(c.x - x) > d + 200 || Math.abs(c.y - y) > d + 200 || Math.hypot(c.x - x, c.y - y) > d + (c.raio || 40)) &&
    LUG.every(l => Math.hypot(l.x - x, l.y - y) > 900) && !(x > CC[0] - 100 && x < CC[2] + 100 && y > CC[1] - 100 && y < CC[3] + 100) && !(x > 30100 && x < 39900 && y > 20100 && y < 27900) && !pertoFerro(x, y, 160) &&
    TR.every(t => t.every(([tx, ty]) => Math.hypot(tx - x, ty - y) > 160));
  const espalha2 = (nome, n, d, x0 = 80, y0 = 260, x1 = VW0 - 80, y1 = VH0 - 40) => { for (let i = 0, t = 0; i < n && t < 6000; t++) { const x = entre(x0, x1), y = entre(y0, y1); if (longe2(x, y, d)) { poe(nome, x, y, { ...(EXTRA[nome] || {}), galhoDia: -1 }); i++; } } };
  espalha2('pedra_pequena', 100, 90); espalha2('arbusto', 80, 110); espalha2('sal', 50, 80); espalha2('pedra_grande', 26, 140);
  espalha2('arbusto', 50, 110, 300, 400, 9400, 6200);   // galho seco perto do começo e da estrada

  // v46: montes de ferro velho soltos no deserto grande (no fim da lista: o save guarda os montes pela ordem) e a crosta das salinas novas
  for (const [x, y] of [[9000, 13000], [17000, 19000], [26000, 15000], [5000, 21000], [21000, 25000], [36000, 6000], [12500, 3500], [30000, 9000]])
    if (longe2(x, y, 60)) MONTES.push(poe('sucata', x, y, { usa: 'sucata', alcance: 105, n: MONTES.length, vazioDia: -1, brilho: sorte() * 3 }));
    else MONTES.push(poe('sucata', x + 400, y + 300, { usa: 'sucata', alcance: 105, n: MONTES.length, vazioDia: -1, brilho: sorte() * 3 }));
  // v49 (no fim da lista: o save guarda os montes pela ordem): sucata boa nos porões do Cemitério de Naves
  const montesNaves = [[16650, 23620], [18250, 24120], [16350, 25120], [18650, 25420], [15800, 24750], [17200, 24250]].map(([x, y]) => {
    const m = poe('sucata', x, y, { usa: 'sucata', alcance: 105, n: MONTES.length, vazioDia: -1, brilho: sorte() * 3, boa: true }); MONTES.push(m); return m; });
  for (const S of SALINAS.slice(1)) for (let k = 0; k < 12; k++) { const a = sorte() * 6.28, d = 80 + sorte() * S.rx * 0.6; poe('sal', S.x + Math.cos(a) * d, S.y + Math.sin(a) * d * 0.5, { chao: true }); }
  const branco = montaBranco(coisas, poe, veios);   // v53
  montaEstradas(coisas, poe);   // v54
  const donos = montaDonos(coisas, poe);   // v55
  // v56: as terras novas; e o que estava solto em cima de uma estrada nova sai do caminho
  for (const c of coisas) if (['pedra_pequena', 'arbusto', 'pedra_grande', 'sal'].includes(c.nome) && c.y < MH && pertoDaEstrada(c.x, c.y, 110 + (c.raio || 0))) c.oculto = true;
  tingePecas(cen, IMG);
  for (const C of CASAS_FUNDO) mobiliaFundo(C, poe, coisas);   // v65: o farol e a mina por dentro
  // v68: marcas no cenário (segredo.js): os pregos do pai da Celeste no tanque, o rádio do ônibus, a caderneta do trem
  for (const [sinal, x, y, alcance, dica, quem] of sinaisDaqui(LUGAR)) coisas.push({ tipo: 'ponto', x, y, usa: 'sinal', sinal, alcance, dica, quem });
  coisas.push({ tipo: 'peca', nome: 'pregos', raio: 0, img: pinta(5, 54, Array.from({ length: 11 }, (_, i) => [['#2a1c14', 1, i * 5, 3, 3], ['#d8c8a8', 1, i * 5, 2, 1]]).flat()), x: LUGAR.cisterna.x - 74, y: LUGAR.cisterna.y + 1, ox: 2, oy: 126 });
  coisas.push({ tipo: 'peca', nome: 'caderneta', raio: 0, chao: true, img: pinta(18, 13, [['#1c130b', 0, 2, 18, 11], ['#7a3a26', 1, 3, 16, 9], ['#e8dcc0', 2, 10, 14, 1], ['#c8a060', 8, 3, 1, 8]]), x: LUGAR.estacao.x - 650, y: LUGAR.estacao.y + 462, ox: 9, oy: 7 });
  const terras = montaTerras({ cen, IMG, MONTES, veios, MINERIO, W0: VW0, H0: VH0, noBranco });
  const chao = criaChao(coisas.filter(c => c.nome === 'sal'), AREIA, SAL);
  // v61: a jaula que sobra para você nos túneis, a que já havia na Raspagem, e o baú dos guardas perto de cada uma
  const W61 = LUGAR.raspagem, bauDe = (x, y, onde) => poe('bau_casa', x, y, { caixas: [[-55, -40, 110, 44]], usa: 'bauPreso', alcance: 125, onde });
  const jaulasEu = { tuneis: poe('jaula', 34420, 131010, { caixas: [[-54, -40, 108, 46]] }), raspagem: coisas.find(c => c.nome === 'jaula' && c.x === W61.x + 520 && c.y === W61.y - 160) };
  poe('lampiao', 34560, 131000, { luz: true });   // a luz dos guardas, em cima da jaula
  const bausEu = { tuneis: bauDe(34190, 130985, 'tuneis'), raspagem: bauDe(W61.x + 700, W61.y - 150, 'raspagem') };
  return { jaulasEu, bausEu, coisas, MONTES, terras, lampioes: coisas.filter(c => c.nome === 'lampiao').concat(terras.lampioes), fogueira, caixaF, chao, get mapa() { return chao.mapa; }, get mapaSub() { return chao.mapaSub; }, veios, jaula, bar, barracas, mesas, fogueiraCidade, fogoVila, fogoTunel, boca, jaulasT, cofre, minhaCasa, placaCasa, donos, estabulo, pocoGuilda, fogoGuilda, naves, montesNaves, ...branco };
}

// v55: o mundo que muda. As peças de cada dono ficam no lugar desde o começo, escondidas; donos.js mostra só as de quem manda.
export const ENCRUZILHADA = { x: 10640, y: 3500 };   // entre o acampamento e o Posto da Ferrugem: quem está forte põe um piquete ali
// as ruínas do vazio: ninguém explica, ninguém comenta, não estão no mapa
export const RUINAS = [['ruina_porta', 6200, 13400], ['ruina_mao', 24600, 20600], ['ruina_cadeira', 12300, 20700], ['ruina_escada', 25600, 3500], ['ruina_sino', 4300, 18400]];
function montaDonos(coisas, poe) {
  const A = LUGAR.acampamento, B = TUNEL.boca, E = ENCRUZILHADA, l = [];
  // caixas das barricadas e do varal; o resto usa o raio da peça
  const CX = { barricada: [[-92, -26, 176, 40]], varal: [[-76, -6, 12, 12], [64, -6, 12, 12]] };
  const p = (lugar, de, nome, x, y, extra = {}) => { const c = poe(nome, Math.round(x), Math.round(y), { ...(CX[nome] ? { caixas: CX[nome] } : {}), ...extra, lugar, de }); l.push(c); return c; };
  const bando = ['brasa', 'bando'], F = ['ferrugem'], Mo = ['moradores'];
  p('acampamento', bando, 'bandeira_bando', A.x - 130, A.y - 60);
  p('acampamento', bando, 'barricada', A.x - 400, A.y - 60);
  p('acampamento', F, 'bandeira_ferrugem', A.x - 130, A.y - 60); p('acampamento', F, 'barricada', A.x - 400, A.y - 60);
  p('acampamento', F, 'tenda', A.x + 330, A.y - 150); p('acampamento', F, 'caixote', A.x + 270, A.y + 40); p('acampamento', F, 'caixote', A.x + 305, A.y + 62);
  p('acampamento', Mo, 'bandeira_moradores', A.x - 130, A.y - 60); p('acampamento', Mo, 'varal', A.x + 230, A.y - 190);
  p('acampamento', Mo, 'poco', A.x + 330, A.y + 190, { usa: 'poco', alcance: 120 }); p('acampamento', Mo, 'tenda', A.x - 330, A.y - 150);
  p('tuneis', ['correntes2'], 'barricada', B.x - 230, B.y + 90);
  p('tuneis', Mo, 'bandeira_moradores', B.x + 190, B.y + 20); p('tuneis', Mo, 'varal', B.x + 330, B.y - 40);
  const fogo = poe('fogueira', E.x, E.y + 70, { fogo: true }); fogo.lugar = 'encruzilhada'; fogo.de = ['bando', 'ferrugem']; l.push(fogo);
  p('encruzilhada', ['bando'], 'bandeira_bando', E.x - 90, E.y - 40); p('encruzilhada', F, 'bandeira_ferrugem', E.x - 90, E.y - 40);
  p('encruzilhada', ['bando', 'ferrugem'], 'barricada', E.x - 270, E.y + 20); p('encruzilhada', ['bando', 'ferrugem'], 'barricada', E.x + 260, E.y + 40);
  p('raspagem', ['fendas'], 'varal', LUGAR.raspagem.x - 420, LUGAR.raspagem.y - 60);
  // as ruínas: afasta de lado se já houver pedra ou arbusto no ponto
  const livre = (x, y, d) => coisas.every(c => c.tipo !== 'peca' || Math.abs(c.x - x) > d + (c.raio || 40) || Math.abs(c.y - y) > d + (c.raio || 40));
  const CR = { ruina_porta: [[-68, -20, 40, 34], [28, -20, 40, 34]], ruina_mao: [[-62, -26, 124, 44]], ruina_escada: [[-122, -14, 238, 28]], ruina_sino: [[-94, -20, 40, 34], [54, -20, 40, 34], [-40, -18, 80, 28]] };
  const ruinas = RUINAS.map(([nome, x0, y0], k) => {
    let x = x0, y = y0;
    for (let t = 0; t < 80 && !livre(x, y, nome === 'ruina_cadeira' ? 420 : 240); t++) { const a = t * 2.4, d = 90 + t * 22; x = Math.round(x0 + Math.cos(a) * d); y = Math.round(y0 + Math.sin(a) * d * 0.7); }
    if (nome !== 'ruina_cadeira') poe(nome, x, y, CR[nome] ? { caixas: CR[nome] } : {});
    else for (let i = 0; i < 9; i++) if (i !== 6) { const a = i / 9 * 6.283 + 0.35; poe(nome, Math.round(x + Math.cos(a) * 250), Math.round(y + Math.sin(a) * 150)); }   // uma roda de cadeiras. Falta uma.
    return { nome, x, y, k };
  });
  return { pecas: l, fogo, ruinas };
}

// v54: a beira da estrada: estacas com o pano azul da Guilda e ossada de bicho de carga que não chegou.
// Não usa sorte(): o resto do mapa continua no lugar de sempre.
function montaEstradas(coisas, poe) {
  const livre = (x, y, d) => coisas.every(c => c.tipo !== 'peca' || Math.abs(c.x - x) > 420 || Math.abs(c.y - y) > 320 || (c.caixas ? c.caixas.every(([a, b, w, h]) => x < c.x + a - d || x > c.x + a + w + d || y < c.y + b - d || y > c.y + b + h + d) : Math.hypot(c.x - x, c.y - y) > (c.raio || 20) + d)) &&
    !(x > MURALHA_R[0] && x < MURALHA_R[2] && y > MURALHA_R[1] && y < MURALHA_R[3]) && !naFenda(x, y, 60) && Object.values(LUGAR).every(l => Math.hypot(l.x - x, l.y - y) > 520);
  const feitas = [];
  for (const r of ROTAS) {
    const fim = r.L[r.L.length - 1];
    for (let s = 500, k = 0; s < fim - 300; s += 880, k++) {
      const p = pontoDaRota(r, s), l = k % 2 ? 1 : -1, x = Math.round(p.x - p.uy * 84 * l), y = Math.round(p.y + p.ux * 84 * l);
      if (feitas.some(([a, b]) => Math.hypot(a - x, b - y) < 500)) continue;   // as rotas dividem um pedaço da estrada
      feitas.push([x, y]);
      if (!noBranco0(x, y, 1.02) && livre(x, y, 40)) poe('estaca_guilda', x, y);
      const o = pontoDaRota(r, s + 380), ox = Math.round(o.x + o.uy * (120 + hash(k, 5) * 90) * l), oy = Math.round(o.y - o.ux * (120 + hash(k, 5) * 90) * l);
      if (hash(k * 7 + 3, Math.round(r.L[1])) < 0.4 && livre(ox, oy, 60)) poe('ossos_bicho', ox, oy, { chao: true });
    }
  }
}

// ---------- o chão em pedaços: cada pedaço de 512×512 é pintado pixel a pixel só quando a câmera chega perto ----------
// ---------- v42: o chão dos lugares novos, pintado por cima da areia ----------
function pintaOasis(g, x0, y0, O = OASIS) {
  g.save(); g.translate(-x0, -y0);
  for (let k = 0; k < 700; k++) {   // capim em volta da água
    const a = hash(k, 7) * 6.283, r = 1.05 + hash(k, 11) * 1.1, x = Math.round(O.x + Math.cos(a) * O.rx * r), y = Math.round(O.y + Math.sin(a) * O.ry * r * 1.15);
    if (x < x0 - 6 || x > x0 + CH || y < y0 - 6 || y > y0 + CH) continue;
    g.fillStyle = ['#6e7a3e', '#8a9450', '#5a6434'][k % 3]; g.fillRect(x, y, 2, 4 + (k % 3)); g.fillRect(x + 2, y + 1, 2, 3);
  }
  const elipse = (k, cor) => { g.fillStyle = cor; g.beginPath(); g.ellipse(O.x, O.y, O.rx * k, O.ry * k, 0, 0, 6.283); g.fill(); };
  elipse(1.16, '#a88a5c'); elipse(1.06, '#8a6e48'); elipse(1, '#2f6a78'); elipse(0.78, '#3a7a88'); elipse(0.45, '#2a5e6c');
  g.fillStyle = '#8ac0c8';
  for (let k = 0; k < 14; k++) { const x = Math.round(O.x + (hash(k, 3) - 0.5) * O.rx * 1.2), y = Math.round(O.y + (hash(3, k) - 0.5) * O.ry * 1.1); g.fillRect(x, y, 10 + (k % 4) * 6, 2); }
  g.restore();
}
function pintaFerro(g, x0, y0) {   // dormentes de madeira e dois trilhos, com pedaços faltando
  g.save(); g.translate(-x0, -y0);
  for (let i = 1; i < FERRO.length; i++) {
    const [ax, ay] = FERRO[i - 1], [bx, by] = FERRO[i], L = Math.hypot(bx - ax, by - ay), ux = (bx - ax) / L, uy = (by - ay) / L, nx = -uy, ny = ux;
    if (Math.min(ax, bx) > x0 + CH + 60 || Math.max(ax, bx) < x0 - 60 || Math.min(ay, by) > y0 + CH + 60 || Math.max(ay, by) < y0 - 60) continue;
    for (let t = 0; t < L; t += 34) {
      if (hash(i * 977 + (t | 0), 5) < 0.12) continue;   // dormente que o vento levou
      const x = ax + ux * t, y = ay + uy * t;
      if (x < x0 - 40 || x > x0 + CH + 40 || y < y0 - 40 || y > y0 + CH + 40) continue;
      g.fillStyle = '#5a4430'; g.beginPath(); g.moveTo(x + nx * 22 - ux * 4, y + ny * 22 - uy * 4); g.lineTo(x + nx * 22 + ux * 4, y + ny * 22 + uy * 4); g.lineTo(x - nx * 22 + ux * 4, y - ny * 22 + uy * 4); g.lineTo(x - nx * 22 - ux * 4, y - ny * 22 - uy * 4); g.fill();
    }
    for (const lado of [-13, 13]) for (let t = 0; t < L; t += 120) {
      if (hash(i * 131 + (t | 0), lado + 50) < 0.1) continue;   // trilho arrancado
      const e = Math.min(L, t + 120);
      g.strokeStyle = '#4a4038'; g.lineWidth = 4; g.beginPath(); g.moveTo(ax + ux * t + nx * lado, ay + uy * t + ny * lado); g.lineTo(ax + ux * e + nx * lado, ay + uy * e + ny * lado); g.stroke();
      g.strokeStyle = '#8a7a68'; g.lineWidth = 1; g.beginPath(); g.moveTo(ax + ux * t + nx * lado, ay + uy * t + ny * lado - 1); g.lineTo(ax + ux * e + nx * lado, ay + uy * e + ny * lado - 1); g.stroke();
    }
  }
  g.restore();
}
function pintaBranca(g, C) {   // v60: as casas da Arca: reboco branco, faixa azul com fio de ouro, mármore em xadrez
  const [x, y, w, h] = C.sala, X = x - 40, W = w + 80, Y = y - 170, px = x + w / 2;
  g.fillStyle = '#0c0a0c'; g.fillRect(X - 14, Y - 14, W + 28, h + 258);
  g.fillStyle = '#e9e3d4'; g.fillRect(X, Y, W, 170); g.fillStyle = '#f7f2e6'; for (let i = 0; i < 40; i++) g.fillRect(X + 10 + hash(i, x) * (W - 40), Y + 50 + hash(y, i) * 80, 12 + (i % 4) * 7, 3);
  g.fillStyle = '#c9c0ae'; for (let vx = X; vx < X + W; vx += 150) { g.fillRect(vx, Y, 10, 170); g.fillStyle = '#fffaf0'; g.fillRect(vx, Y, 3, 170); g.fillStyle = '#c9c0ae'; }
  g.fillStyle = '#38648c'; g.fillRect(X, Y + 14, W, 22); g.fillStyle = '#d2a240'; g.fillRect(X, Y + 36, W, 4); g.fillRect(X, Y + 10, W, 4); g.fillRect(X, Y + 150, W, 4);
  g.fillStyle = '#8c8478'; g.fillRect(X, Y + 154, W, 16);
  for (let ty = y, j = 0; ty < y + h + 60; ty += 34, j++) for (let tx = X, i = 0; tx < X + W; tx += 52, i++) { const c = (i + j) % 2; g.fillStyle = c ? '#dcd5c6' : '#b9c3c8'; g.fillRect(tx, ty, Math.min(52, X + W - tx), Math.min(34, y + h + 60 - ty)); g.fillStyle = c ? '#eee8da' : '#c9d2d6'; g.fillRect(tx, ty, Math.min(50, X + W - tx), 3); if (hash(tx, ty) < 0.3) { g.fillStyle = 'rgba(90,96,104,.22)'; g.fillRect(tx + 8, ty + 12, 18, 2); g.fillRect(tx + 24, ty + 14, 12, 2); } }
  g.fillStyle = 'rgba(40,40,60,.2)'; g.fillRect(X, y, W, 24); g.fillStyle = '#a59c8c'; g.fillRect(X - 14, y + h + 60, W + 28, 14);
  g.fillStyle = '#e8c890'; g.fillRect(px - 50, y + h + 54, 100, 22); g.fillStyle = '#f8e4b4'; g.fillRect(px - 42, y + h + 58, 84, 14);
  g.fillStyle = '#d2a240'; g.fillRect(px - 60, y + h + 20, 120, 34); g.fillStyle = '#38648c'; g.fillRect(px - 56, y + h + 24, 112, 26);   // o capacho
}
// v60: o calçamento da Cidade Branca, dentro dos muros: lajes claras, a avenida com borda azul, o círculo da fonte e o gramado
const PRACA = { x0: LUGARES_NOVOS.arca.x - 1720, x1: LUGARES_NOVOS.arca.x + 1720, y0: LUGARES_NOVOS.arca.y - 2300, y1: LUGARES_NOVOS.arca.y };
function pintaPraca(g, x0, y0) {
  const { x: ax, y: ay } = LUGARES_NOVOS.arca, a = Math.max(PRACA.x0, x0), b = Math.min(PRACA.x1, x0 + CH), c = Math.max(PRACA.y0, y0), d = Math.min(PRACA.y1 + 20, y0 + CH), LW = 64, LH = 40;
  g.save(); g.beginPath(); g.rect(a - x0, c - y0, b - a, d - c); g.clip(); g.translate(-x0, -y0);
  g.fillStyle = '#c2b9a6'; g.fillRect(a, c, b - a, d - c);
  for (let j = Math.floor(c / LH); j * LH < d; j++) for (let i = Math.floor(a / LW) - 1; i * LW < b; i++) {
    const X = i * LW + (j % 2) * 32, Y = j * LH, h = hash(i, j), t = h < 0.16 ? '#cfc7b6' : h < 0.55 ? '#dcd5c5' : h < 0.9 ? '#e4dece' : '#d4d2ca';
    g.fillStyle = t; g.fillRect(X, Y, LW - 2, LH - 2); g.fillStyle = 'rgba(255,253,244,.55)'; g.fillRect(X, Y, LW - 2, 2);
    if (h > 0.8) { g.fillStyle = 'rgba(120,112,108,.28)'; g.fillRect(X + 10 + h * 20, Y + 10, 14, 2); g.fillRect(X + 24 + h * 20, Y + 12, 10, 2); g.fillRect(X + 32 + h * 20, Y + 14, 4, 6); }
  }
  g.fillStyle = '#7fa04e'; const gr = [ax - 1560, ay - 1330, 1000, 560];   // o gramado do jardim
  g.fillStyle = '#b8ae98'; g.fillRect(gr[0] - 10, gr[1] - 8, gr[2] + 20, gr[3] + 16); g.fillStyle = '#6f9448'; g.fillRect(...gr);
  for (let k = 0; k < 900; k++) { const X = gr[0] + hash(k, 3) * (gr[2] - 6), Y = gr[1] + hash(5, k) * (gr[3] - 5); if (X < a - 8 || X > b || Y < c - 8 || Y > d) continue; g.fillStyle = k % 9 === 0 ? '#e8d8e0' : k % 3 ? '#83aa56' : '#5b7e3c'; g.fillRect(Math.round(X), Math.round(Y), 2 + (k % 3), k % 3 ? 3 : 2); }
  g.fillStyle = '#d9d1bf'; g.fillRect(gr[0], gr[1] + 250, gr[2], 70); g.fillRect(gr[0] + 465, gr[1], 74, gr[3]);
  for (const s of [-1, 1]) { g.fillStyle = '#38648c'; g.fillRect(ax + s * 170 - 6, ay - 1610, 12, 1610); g.fillStyle = '#d2a240'; g.fillRect(ax + s * 182 - 2, ay - 1610, 4, 1610); }   // a avenida
  g.fillStyle = '#e8e2d2'; g.beginPath(); g.ellipse(ax, ay - 800, 400, 240, 0, 0, 6.283); g.fill();
  for (const [rx, ry, cor, lar] of [[400, 240, '#38648c', 10], [384, 229, '#d2a240', 4], [300, 176, '#c3baa7', 3]]) { g.strokeStyle = cor; g.lineWidth = lar; g.beginPath(); g.ellipse(ax, ay - 800, rx, ry, 0, 0, 6.283); g.stroke(); }
  g.strokeStyle = 'rgba(150,140,124,.6)'; g.lineWidth = 2; for (let k = 0; k < 24; k++) { const t = k / 24 * 6.283; g.beginPath(); g.moveTo(ax + Math.cos(t) * 300, ay - 800 + Math.sin(t) * 176); g.lineTo(ax + Math.cos(t) * 384, ay - 800 + Math.sin(t) * 229); g.stroke(); }
  g.fillStyle = 'rgba(70,60,80,.2)'; g.fillRect(PRACA.x0, PRACA.y0, 3440, 110); g.fillRect(PRACA.x0, PRACA.y0, 56, 2300);   // a sombra dos muros
  g.restore();
}
function pintaCasas(g, vilas = false, q0 = -1e9, q1 = -1e9, q2 = 2e9) {   // parede de reboco com viga, rodapé, chão de tábua e a porta aberta embaixo
  for (const C of CASAS) {
    if (C.fundo || !!C.vila !== vilas) continue;
    if (C.velha) continue;   // pintada em cobre.js
    if (C.estilo) { pintaSala(g, C, q0, q1, q2); continue; }   // as regiões vivas (salas.js)
    if (C.rocha) { pintaRocha(g, C); continue; }
    if (C.branca) { pintaBranca(g, C); continue; }
    if (C.mata) { pintaMata(g, C); continue; }
    const [x, y, w, h] = C.sala, bar = C.id === 'bar', X = x - 40, W = w + 80, Y = y - 170, Hh = h + 230;
    g.fillStyle = '#0c0806'; g.fillRect(X - 14, Y - 14, W + 28, Hh + 28);
    g.fillStyle = bar ? '#5a3c28' : '#8a6a4c'; g.fillRect(X, Y, W, 170);                     // a parede
    g.fillStyle = bar ? '#6a4a32' : '#a07e5c'; for (let i = 0; i < 60; i++) { const hx = hash(i, x) * (W - 20), hy = hash(y, i) * 150; g.fillRect(X + 10 + hx, Y + 6 + hy, 10 + (i % 4) * 6, 4); }
    g.fillStyle = '#3a2414'; for (let vx = X; vx < X + W; vx += 160) g.fillRect(vx, Y, 12, 170);   // vigas
    g.fillStyle = '#2a1a0e'; g.fillRect(X, Y, W, 10); g.fillRect(X, Y + 150, W, 20);            // forro e rodapé
    g.fillStyle = '#4a3020'; g.fillRect(X, Y + 152, W, 6);
    g.fillStyle = bar ? '#4a3220' : '#6a4a30'; g.fillRect(X, y, W, h + 60);                     // o chão de tábuas
    for (let ty = y; ty < y + h + 60; ty += 20) {
      g.fillStyle = bar ? '#3a2616' : '#5a3e26'; g.fillRect(X, ty, W, 2);
      for (let tx = X + ((ty / 20) % 3) * 70; tx < X + W; tx += 210) g.fillRect(tx, ty, 2, 20);
    }
    g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(X, y, W, 26);                                   // a sombra da parede no chão
    g.fillStyle = '#2a1a0e'; g.fillRect(X - 14, y + h + 60, W + 28, 14);                        // a parede da frente (só o topo)
    const px = x + w / 2;
    g.fillStyle = '#e8c890'; g.fillRect(px - 50, y + h + 54, 100, 22);                          // a porta aberta: luz de fora
    g.fillStyle = '#f8e4b4'; g.fillRect(px - 42, y + h + 58, 84, 14);
    g.fillStyle = '#7a4a2e'; g.fillRect(px - 60, y + h + 20, 120, 34); g.fillStyle = '#9a5e3a'; g.fillRect(px - 56, y + h + 24, 112, 26);   // o capacho
    if (C.id === 'postoD') {   // a areia que entrou por baixo da porta e pelas frestas, em montes de canto
      for (const [mx, my, mw, mh] of [[px, y + h + 50, 250, 78], [x - 30, y + 150, 130, 74], [x + w + 30, y + 90, 150, 60], [x + 250, y + 6, 120, 24]]) for (let q = -mh; q <= mh; q += 4) { const L = Math.round(mw * Math.sqrt(1 - (q / mh) ** 2) * (0.94 + 0.1 * hash(q, mx))), a = Math.max(X, mx - L), b = Math.min(X + W, mx + L), yy = my + q; if (yy < Y + 120 || yy > y + h + 56 || b <= a) continue; g.fillStyle = q < -mh * 0.3 ? '#deaa66' : q < mh * 0.4 ? '#d29a58' : '#c08448'; g.fillRect(a, yy, b - a, 4); }
      g.fillStyle = '#f4cd90'; for (let i = 0; i < 70; i++) g.fillRect(Math.round(X + 10 + hash(i, 5) * (W - 20)), Math.round(y + 40 + hash(5, i) * (h + 8)), 3, 1);
    }
    if (C.id === 'casa') {   // o buraco do telhado: um quadrado de sol no chão, com poeira
      g.fillStyle = 'rgba(255,226,160,.16)'; g.fillRect(x + 250, y + 150, 150, 100); g.fillStyle = 'rgba(255,236,190,.14)'; g.fillRect(x + 268, y + 164, 114, 72);
    }
  }
}
function pintaMata(g, C) {   // v62: reboco velho com hera e lajota quebrada (farmácia, hotel); na copa, tábua, corda e folha para todo lado
  const [x, y, w, h] = C.sala, copa = C.id === 'copa', X = x - 40, W = w + 80, Y = y - 170, px = x + w / 2;
  g.fillStyle = '#0a0e08'; g.fillRect(X - 14, Y - 14, W + 28, h + 258);
  if (copa) { g.fillStyle = '#22361e'; g.fillRect(X, Y, W, 170); for (let i = 0; i < 260; i++) { g.fillStyle = ['#2e4a28', '#3c5e30', '#4e7438', '#1a2a18'][i % 4]; g.fillRect(Math.round(X + hash(i, x) * (W - 22)), Math.round(Y + hash(y, i) * 150), 10 + (i % 4) * 4, 6 + (i % 3) * 3); }
    g.fillStyle = '#5e4230'; for (let vx = X + 20; vx < X + W; vx += 130) g.fillRect(vx, Y + 70, 8, 100); g.fillStyle = '#b09a66'; for (const vy of [84, 122]) g.fillRect(X, Y + vy, W, 4);
  } else { g.fillStyle = C.id === 'hotel' ? '#6e5a52' : '#7c8474'; g.fillRect(X, Y, W, 170); g.fillStyle = C.id === 'hotel' ? '#7e6a60' : '#8e9686'; for (let i = 0; i < 70; i++) g.fillRect(Math.round(X + 6 + hash(i, x) * (W - 40)), Math.round(Y + 6 + hash(y, i) * 134), 12 + (i % 4) * 8, 4);
    g.fillStyle = C.id === 'hotel' ? '#4a2e2c' : '#4e5a50'; g.fillRect(X, Y + 112, W, 58); g.fillStyle = 'rgba(255,255,255,.1)'; g.fillRect(X, Y + 112, W, 3); }
  g.fillStyle = copa ? '#7a5c3c' : '#8a8472'; g.fillRect(X, y, W, h + 60);
  if (copa) for (let ty = y; ty < y + h + 60; ty += 22) { g.fillStyle = '#5a4028'; g.fillRect(X, ty, W, 3); g.fillStyle = '#8e6c48'; g.fillRect(X, ty + 3, W, 2); for (let tx = X + ((ty - y) / 22 % 3) * 80; tx < X + W; tx += 240) { g.fillStyle = '#4a3420'; g.fillRect(tx, ty, 3, 22); } }
  else for (let ty = y, j = 0; ty < y + h + 60; ty += 32, j++) for (let tx = X, i = 0; tx < X + W; tx += 48, i++) { const r = hash(tx, ty); g.fillStyle = r < 0.12 ? '#4e4a3c' : (i + j) % 2 ? '#9a947e' : '#7a7666'; g.fillRect(tx, ty, Math.min(46, X + W - tx), Math.min(30, y + h + 60 - ty)); if (r > 0.86) { g.fillStyle = '#5c7e42'; g.fillRect(tx + 6, ty + 22, 22, 6); g.fillRect(tx + 12, ty + 16, 8, 8); } }
  for (let i = 0; i < (copa ? 26 : 16); i++) {   // a hera que desce pela parede e entra pelo chão
    const vx = X + 14 + hash(i, y) * (W - 40), c = 40 + hash(x, i) * (copa ? 80 : 190); if (!copa && C.id === 'farmacia' && Math.abs(vx - px) < 70) continue;
    for (let q = 0; q < c; q += 7) { g.fillStyle = ['#3c5e30', '#4e7438', '#2e4a28'][(q / 7 + i) % 3]; g.fillRect(Math.round(vx + Math.sin(q * 0.06 + i) * 9), Math.round(Y + q), 11, 7); }
  }
  for (let i = 0; i < 60; i++) { g.fillStyle = ['#5c7e42', '#7a9a50', '#8a6a3a'][i % 3]; g.fillRect(Math.round(X + 6 + hash(i, x + 9) * (W - 20)), Math.round(y + 20 + hash(y + 9, i) * (h + 20)), 5, 3); }   // folha caída
  if (C.id === 'farmacia') { g.fillStyle = '#3e463c'; for (let i = 0; i < 20; i++) { const bx = px - 44 + (i % 5) * 18, by = Y + 40 + Math.floor(i / 5) * 24; for (let k = 0; k < 4; k++) g.fillRect(bx + k * 3, by, 1, 16); g.fillRect(bx - 2, by + 6, 14, 2); } }   // os riscos na parede
  g.fillStyle = 'rgba(0,0,0,.28)'; g.fillRect(X, y, W, 26); g.fillStyle = copa ? '#4a3420' : '#3e3a30'; g.fillRect(X - 14, y + h + 60, W + 28, 14);
  g.fillStyle = '#b8cc88'; g.fillRect(px - 50, y + h + 54, 100, 22); g.fillStyle = '#dcecb0'; g.fillRect(px - 42, y + h + 58, 84, 14);
}
function pintaTunel(g, x0, y0) {   // rocha escura, chão de laje, a parede de tijolo no alto de cada sala e trilho nos corredores
  const B = TUNEL.box;
  g.save(); g.translate(-x0, -y0);
  g.fillStyle = '#15100c'; g.fillRect(B[0], B[1], B[2] - B[0], B[3] - B[1]);
  for (let k = 0; k < 220; k++) { const x = x0 + hash(k, x0 + 3) * CH, y = y0 + hash(y0 + 5, k) * CH; g.fillStyle = k % 2 ? '#211812' : '#0e0a08'; g.fillRect(Math.round(x), Math.round(y), 3 + (k % 4), 2); }
  const salas = SALAS.map(chaoSala);
  for (const [x, y, w] of salas) {   // a parede: faixa de tijolo
    g.fillStyle = '#2e241c'; g.fillRect(x, y, w, 52);
    g.fillStyle = '#3c3026'; for (let yy = y + 2; yy < y + 50; yy += 12) for (let xx = x + ((yy / 12 | 0) % 2) * 14; xx < x + w; xx += 28) g.fillRect(xx, yy, 24, 9);
    g.fillStyle = '#1a140f'; g.fillRect(x, y + 50, w, 3);
  }
  for (const [x, y, w, h] of salas) {   // o chão de laje
    g.fillStyle = '#4a3e32'; g.fillRect(x, y + 53, w, h - 53);
    const ax = Math.max(x, x0 - 40), bx = Math.min(x + w, x0 + CH + 40), ay = Math.max(y + 53, y0 - 30), by = Math.min(y + h, y0 + CH + 30);
    for (let yy = ay - (ay - y) % 22; yy < by; yy += 22) for (let xx = ax - (ax - x) % 34; xx < bx; xx += 34) {
      const r = hash(xx, yy); g.fillStyle = r < 0.33 ? '#54463a' : r < 0.66 ? '#43372c' : '#4e4236';
      g.fillRect(xx + 1, Math.max(yy + 1, y + 53), 32, 20);
    }
  }
  g.fillStyle = '#5e5650';   // trilhos: o corredor de cima (deitado) e a descida (em pé)
  const [c1, , c3] = [SALAS[1], 0, SALAS[3]];
  for (let x = c1[0]; x < c1[0] + c1[2]; x += 30) { g.fillStyle = '#3a2a1e'; g.fillRect(x, c1[1] + 40, 8, 54); }
  g.fillStyle = '#6a625a'; g.fillRect(c1[0], c1[1] + 50, c1[2], 4); g.fillRect(c1[0], c1[1] + 82, c1[2], 4);
  for (let y = c3[1]; y < c3[1] + c3[3]; y += 30) { g.fillStyle = '#3a2a1e'; g.fillRect(c3[0] + 80, y, 60, 8); }
  g.fillStyle = '#6a625a'; g.fillRect(c3[0] + 92, c3[1], 4, c3[3]); g.fillRect(c3[0] + 124, c3[1], 4, c3[3]);
  pintaCasas(g);
  g.restore();
}
function criaChao(sais, AREIA, SAL) {
  const G = 64, gw = Math.ceil(VW0 / G) + 2, gh = Math.ceil(VH0 / G) + 2;   // a grade dá a volta: serve para o mapa todo
  const grade = () => { const a = new Float32Array(gw * gh); for (let i = 0; i < a.length; i++) a[i] = sorte(); return a; };
  const g1 = grade(), g2 = grade();
  const mist = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  const T = [mist(AREIA[1], AREIA[2], 0.35), mist(AREIA[1], AREIA[2], 0.72), mist(AREIA[1], AREIA[2], 0.86), AREIA[2], mist(AREIA[2], AREIA[3], 0.4), mist(AREIA[2], AREIA[3], 0.7)];
  // as contas da areia ficam em chao.js; o ajudante recebe os mesmos números e pinta igual
  const DADOS = { gw, gh, g1, g2, T, SAL, SALINAS, B1: BRANCO, B2: BRANCO2, REGIOES, MW, MH, VZ: VAZIO }, P = criaPintor(DADOS), { linha, ruido } = P;
  const SEG = [];   // trechos das trilhas, com a caixa de cada um (para achar só os que passam perto de um pedaço)
  for (const Tr of [...TRILHAS, ...ESTRADAS_NOVAS.map(e => e.pts), COMBOIO]) for (let i = 0; i < Tr.length - 1; i++) { const [ax, ay] = Tr[i], [bx, by] = Tr[i + 1]; SEG.push({ ax, ay, bx, by, x0: Math.min(ax, bx) - 140, x1: Math.max(ax, bx) + 140, y0: Math.min(ay, by) - 140, y1: Math.max(ay, by) + 140 }); }
  const ESEG = [];   // v54: os trechos com marca de roda
  for (const r of ROTAS) for (let i = 1; i < r.pts.length; i++) { const [ax, ay] = r.pts[i - 1], [bx, by] = r.pts[i]; if (!ESEG.some(q => q.ax === bx && q.ay === by && q.bx === ax && q.by === ay)) ESEG.push({ ax, ay, bx, by }); }
  // duas valas rasas, com falhas onde o vento cobriu; no sal, riscos cinzentos
  function pintaRodas(g, x0, y0) {
    for (const q of ESEG) {
      if (Math.max(q.ax, q.bx) < x0 - 40 || Math.min(q.ax, q.bx) > x0 + CH + 40 || Math.max(q.ay, q.by) < y0 - 40 || Math.min(q.ay, q.by) > y0 + CH + 40) continue;
      const L = Math.hypot(q.bx - q.ax, q.by - q.ay), ux = (q.bx - q.ax) / L, uy = (q.by - q.ay) / L, n = Math.floor(L / 3);
      for (const l of [-1, 1]) for (let k = 0; k < n; k++) {
        if (ruido(g1, q.ax + k * 3, q.ay + l * 900, 90) > 0.68 || hash(k, l * 7 + 11) < 0.06) continue;
        const w = Math.sin(k * 0.021 + q.ax) * 7 + Math.sin(k * 0.006) * 9, x = Math.round(q.ax + ux * k * 3 - uy * (17 * l + w)), y = Math.round(q.ay + uy * k * 3 + ux * (13 * l + w * 0.7));
        if (x < x0 - 4 || x > x0 + CH + 1 || y < y0 - 4 || y > y0 + CH + 1) continue;
        const b = noBranco(x, y, 0.97);
        g.fillStyle = b ? '#b4ada2' : COR_RODA[0]; g.fillRect(x - x0, y - y0, 4, 3);
        g.fillStyle = b ? '#f6f3ea' : COR_RODA[1]; g.fillRect(x - x0, y - y0 + 3, 4, 1);
      }
    }
  }
  const COR_RODA = [`rgb(${mist(AREIA[1], AREIA[2], 0.12).join(',')})`, `rgb(${mist(AREIA[2], AREIA[3], 0.5).join(',')})`];
  // um trabalho de pintura: começa com as contas do pedaço; as linhas de pixel são pintadas aos poucos
  function comeca(ci, cj) {
    const x0 = ci * CH, y0 = cj * CH;
    const segs = SEG.filter(q => q.x1 > x0 && q.x0 < x0 + CH && q.y1 > y0 && q.y0 < y0 + CH);
    const TG = 8, tw = CH / TG + 2, dt = new Float32Array(tw * tw);
    for (let j = 0; j < tw; j++) for (let i = 0; i < tw; i++) {   // distância até a trilha, numa grade grossa
      const x = x0 + i * TG, y = y0 + j * TG; let m = 1e9;
      for (const q of segs) { const dx = q.bx - q.ax, dy = q.by - q.ay, t = Math.max(0, Math.min(1, ((x - q.ax) * dx + (y - q.ay) * dy) / (dx * dx + dy * dy))); m = Math.min(m, Math.hypot(x - q.ax - dx * t, y - q.ay - dy * t)); }
      dt[j * tw + i] = m;
    }
    const temSal = SALINAS.some(S => x0 < S.x + S.rx * 1.2 && x0 + CH > S.x - S.rx * 1.2 && y0 < S.y + S.ry * 1.2 && y0 + CH > S.y - S.ry * 1.2);
    const B = TUNEL.box, fun = x0 < FUNDO.box[2] && x0 + CH > FUNDO.box[0] && y0 + CH > FUNDO.box[1], vil = x0 < VILAS.box[2] && x0 + CH > VILAS.box[0] && y0 + CH > VILAS.box[1], tun = fun || vil || x0 < B[2] && x0 + CH > B[0] && y0 < B[3] && y0 + CH > B[1];
    const oas = x0 < OASIS.x + 700 && x0 + CH > OASIS.x - 700 && y0 < OASIS.y + 500 && y0 + CH > OASIS.y - 500;
    const lag = x0 < LAGO.x + LAGO.rx * 2.2 && x0 + CH > LAGO.x - LAGO.rx * 2.2 && y0 < LAGO.y + LAGO.ry * 2.5 && y0 + CH > LAGO.y - LAGO.ry * 2.5;
    const fer = FERRO.some((p, i) => i && x0 < Math.max(p[0], FERRO[i - 1][0]) + 60 && x0 + CH > Math.min(p[0], FERRO[i - 1][0]) - 60 && y0 < Math.max(p[1], FERRO[i - 1][1]) + 60 && y0 + CH > Math.min(p[1], FERRO[i - 1][1]) - 60);
    // v53: a planície branca. bv guarda o desenho das placas de sal (de dois em dois pixels, uma linha sim, outra não)
    const perto = P => noOval(P, Math.max(x0, Math.min(x0 + CH, P.x)), Math.max(y0, Math.min(y0 + CH, P.y)), P.id === 'verde' ? 1.56 : 1.1);
    const reg = y0 < MH ? REGIOES.map((r, i) => i).filter(i => perto(REGIOES[i])) : [], baia = reg.some(i => REGIOES[i].id === 'baia');
    const bra = perto(BRANCO) || perto(BRANCO2), fen = x0 < FENDA.x1 + 200 && x0 + CH > FENDA.x0 - 500 && y0 < 8960 && y0 + CH > 8040;
    return { ci, cj, x0, y0, d: null, segs: tun ? [] : segs, trilha: !tun && segs.length > 0, vaz: !tun && y0 < MH && perto(VAZIO), TG, tw, dt, temSal, tun, fun, vil, oas, lag, fer, bra, reg, bv: bra || baia ? new Uint8Array(CH / 2) : null, fen, py: 0 };
  }
  function termina(J) {
    const { x0, y0, segs } = J, c = document.createElement('canvas'); c.width = CH; c.height = CH; const g = c.getContext('2d');
    g.putImageData(new ImageData(J.d, CH, CH), 0, 0);
    g.fillStyle = `rgb(${mist(AREIA[1], AREIA[2], 0.45).join(',')})`;   // pegadas velhas nas trilhas
    for (const q of segs) {
      const n = Math.hypot(q.bx - q.ax, q.by - q.ay) / 26;
      for (let k = 0; k < n; k++) { const t = k / n, x = Math.round(q.ax + (q.bx - q.ax) * t), y = Math.round(q.ay + (q.by - q.ay) * t + (k % 2 ? 7 : -7)); if (x > x0 - 8 && x < x0 + CH && y > y0 - 8 && y < y0 + CH) g.fillRect(x - x0, y - y0, 5, 3); }
    }
    if (!J.tun) pintaRodas(g, x0, y0);
    g.fillStyle = `rgb(${SAL[1].join(',')})`;                       // crostas de sal em volta das pedras de sal
    for (const sl of sais) {
      if (sl.x < x0 - 80 || sl.x > x0 + CH + 80 || sl.y < y0 - 50 || sl.y > y0 + CH + 50) continue;
      for (let k = 0; k < 60; k++) {
        const a = hash(sl.x + k, sl.y) * 6.28, dd = hash(sl.y + k, sl.x) * 60;
        g.fillRect(Math.round(sl.x + Math.cos(a) * dd) - x0, Math.round(sl.y + Math.sin(a) * dd * 0.5) - y0, 2 + (hash(k, sl.x) * 3 | 0), 1 + (hash(sl.y, k) * 2 | 0));
      }
    }
    if (J.oas) pintaOasis(g, x0, y0);
    if (J.lag) { pintaOasis(g, x0, y0, LAGO); pintaPranchas(g, x0, y0, CH); }
    if (J.fer) pintaFerro(g, x0, y0);
    if (J.fun) { g.save(); g.translate(-x0, -y0); pintaFundo(g, x0, y0, CH); g.restore(); } else if (J.vil) { g.save(); g.translate(-x0, -y0); g.fillStyle = '#15100c'; g.fillRect(x0, y0, CH, CH); pintaVelha(g, x0, y0, CH); pintaCasas(g, true, x0, y0, CH); g.restore(); } else if (J.tun) pintaTunel(g, x0, y0);
    if (J.fen) pintaFenda(g, x0, y0);
    if (x0 < PRACA.x1 && x0 + CH > PRACA.x0 && y0 < PRACA.y1 + 20 && y0 + CH > PRACA.y0) pintaPraca(g, x0, y0);
    J.d = null;
    return c;
  }
  let job = null;
  const cache = new Map(), NX = Math.ceil(MW / CH), NY = Math.ceil(TUNEL.box[3] / CH);   // conta os túneis, que ficam abaixo do mapa
  let vivos = new Set();   // os que estão em volta agora: não saem para dar lugar a outro
  function guarda(k, c) { cache.set(k, c); if (cache.size > 56) for (const v of cache.keys()) if (!vivos.has(v) && v !== k) { cache.delete(v); break; } }
  function pedaco(ci, cj) {   // precisa agora: pinta de uma vez (raro, porque o chão é preparado antes)
    const k = cj * NX + ci;
    let c = cache.get(k);
    if (c) { cache.delete(k); cache.set(k, c); return c; }   // o mais usado vai para o fim (o mais antigo sai primeiro)
    const J = job && job.ci === ci && job.cj === cj ? job : comeca(ci, cj);
    pedaco.urgentes = (pedaco.urgentes || 0) + 1;
    if (J === job) job = null;
    J.d = J.d || new Uint8ClampedArray(CH * CH * 4); while (J.py < CH) linha(J);
    c = termina(J); guarda(k, c);
    return c;
  }
  // mapa de papel: a duna, as trilhas e a salina numa amostra grossa do mundo inteiro
  const PW = 2800, PH = 1680, SB = TUNEL.box, SE = 0.1;   // o mapa tem resolução para o zoom de perto
  const mapa = document.createElement('canvas'); mapa.width = PW; mapa.height = PH;
  const mapaSub = document.createElement('canvas'); mapaSub.width = (SB[2] - SB[0]) * SE; mapaSub.height = (SB[3] - SB[1]) * SE;
  let papelFeito = false;
  function fazPapel(d) {
    if (papelFeito) return; papelFeito = true;
    const mg = mapa.getContext('2d'), kx = MW / PW, ky = MH / PH;
    mg.putImageData(new ImageData(d || P.papel(PW, PH), PW, PH), 0, 0);
    mg.strokeStyle = `rgb(${T[1].join(',')})`; mg.lineWidth = 3;
    for (const q of SEG) { mg.beginPath(); mg.moveTo(q.ax / kx, q.ay / ky); mg.lineTo(q.bx / kx, q.by / ky); mg.stroke(); }
    mg.strokeStyle = '#6e5a4a'; mg.lineWidth = 6; mg.beginPath(); mg.moveTo(FENDA.x0 / kx, 8560 / ky); mg.lineTo(FENDA.x1 / kx, 8560 / ky); mg.stroke();   // v53: a fenda
    mg.strokeStyle = '#4a3a2e'; mg.lineWidth = 2; mg.setLineDash([3, 2]);   // o trilho do trem
    mg.beginPath(); FERRO.forEach(([x, y], i) => i ? mg.lineTo(x / kx, y / ky) : mg.moveTo(x / kx, y / ky)); mg.stroke(); mg.setLineDash([]);
    mg.fillStyle = '#4a8a98'; mg.beginPath(); mg.ellipse(OASIS.x / kx, OASIS.y / ky, OASIS.rx / kx * 1.4, OASIS.ry / ky * 1.4, 0, 0, 6.283); mg.fill();
    { const U = MURALHA, P = 330, pt = (x, y) => { const [a, b] = estica(x, y); return [a / kx, b / ky]; };   // a muralha do Ponto Final, com o vão do portal
      mg.strokeStyle = '#3e2e20'; mg.lineWidth = 3; mg.lineJoin = 'miter'; mg.beginPath();
      [[U.portal - P, U.y0], [U.x0, U.y0], [U.x0, U.y1], [U.x1, U.y1], [U.x1, U.y0], [U.portal + P, U.y0]].forEach(([x, y], i) => mg[i ? 'lineTo' : 'moveTo'](...pt(x, y))); mg.stroke(); }
    // embaixo da terra: outra folha, com os túneis por cima da duna (a de cima não mostra nada deles)
    const sg = mapaSub.getContext('2d'); sg.fillStyle = '#3a2e24'; sg.fillRect(0, 0, mapaSub.width, mapaSub.height);
    sg.fillStyle = '#a08a6a'; for (const r of SALAS) { const [x, y, w, h] = chaoSala(r); sg.fillRect((x - SB[0]) * SE, (y - SB[1]) * SE, Math.max(2, w * SE), Math.max(2, h * SE)); }
    for (const g of [mg, sg]) { g.globalCompositeOperation = 'multiply'; g.fillStyle = '#e8d8b0'; g.fillRect(0, 0, PW, PH); g.globalCompositeOperation = 'source-over'; }
  }
  // ---------- o ajudante: outra linha de trabalho do navegador, que pinta o que vem pela frente sem o jogo esperar ----------
  let aj = null; const pedidos = new Map(), chegou = [];
  try {
    aj = new Worker(new URL('./chao_ajudante.js?v=94', import.meta.url), { type: 'module' });
    aj.onmessage = ({ data: m }) => { if (m.papel) fazPapel(m.papel); else { const J = pedidos.get(m.k); J.d = m.d; chegou.push(J); } };
    aj.onerror = () => { aj = null; pedidos.clear(); fazPapel(); };   // sem ajudante, o jogo pinta sozinho, aos poucos
    aj.postMessage({ dados: DADOS }); aj.postMessage({ papel: [PW, PH] });
  } catch (e) { aj = null; fazPapel(); }
  return {
    fofa: P.fofa,   // v74: o quanto a areia do Vazio está fofa ali
    get mapa() { fazPapel(); return mapa; },   // se alguém precisar antes de o ajudante terminar, faz na hora
    get mapaSub() { fazPapel(); return mapaSub; },
    // um pouco por quadro: guarda um pedaço que ficou pronto e pede os que faltam. alvos: [x, y, raio], do mais importante para o menos
    segue(alvos) {
      if (!aj) return this.prepara(alvos[0][0], alvos[0][1], alvos[0][2]);
      if (chegou.length) { const J = chegou.shift(), k = J.cj * NX + J.ci; pedidos.delete(k); if (!cache.has(k)) guarda(k, termina(J)); }
      const agora = new Set();
      for (const [x, y, raio] of alvos) {
        const ci0 = Math.floor(x / CH), cj0 = Math.floor(y / CH);
        for (let r = 0; r <= raio; r++) for (let cj = Math.max(0, cj0 - r); cj <= Math.min(NY - 1, cj0 + r); cj++) for (let ci = Math.max(0, ci0 - r); ci <= Math.min(NX - 1, ci0 + r); ci++) {
          const k = cj * NX + ci; if (agora.has(k)) continue; agora.add(k);
          if (cache.has(k) || pedidos.has(k) || pedidos.size >= 3) continue;
          const J = comeca(ci, cj); pedidos.set(k, J);
          aj.postMessage({ k, J: { x0: J.x0, y0: J.y0, trilha: J.trilha, TG: J.TG, tw: J.tw, dt: J.dt, temSal: J.temSal, vaz: J.vaz, bra: J.bra, reg: J.reg, bv: J.bv, py: 0 } });
        }
      }
      vivos = agora;
    },
    calmo: false,   // com a tela escura não há pressa: o que ainda não foi pintado espera o ajudante, sem travar o quadro
    inteiro(sx, sy, w, h) {   // esse retângulo já está todo pintado?
      for (let cj = Math.max(0, Math.floor(sy / CH)); cj <= Math.min(NY - 1, Math.floor((sy + h - 1) / CH)); cj++) for (let ci = Math.max(0, Math.floor(sx / CH)); ci <= Math.min(NX - 1, Math.floor((sx + w - 1) / CH)); ci++) if (!cache.has(cj * NX + ci)) return false;
      return true;
    },
    // desenha um retângulo do mundo no contexto, juntando os pedaços que ele cruza
    desenha(g, sx, sy, w, h, dx, dy) {
      for (let cj = Math.max(0, Math.floor(sy / CH)); cj <= Math.min(NY - 1, Math.floor((sy + h - 1) / CH)); cj++)
        for (let ci = Math.max(0, Math.floor(sx / CH)); ci <= Math.min(NX - 1, Math.floor((sx + w - 1) / CH)); ci++) {
          const ax = Math.max(sx, ci * CH), ay = Math.max(sy, cj * CH), bx = Math.min(sx + w, (ci + 1) * CH), by = Math.min(sy + h, (cj + 1) * CH);
          const c = bx > ax && by > ay && (this.calmo ? cache.get(cj * NX + ci) : pedaco(ci, cj)); if (c) g.drawImage(c, ax - ci * CH, ay - cj * CH, bx - ax, by - ay, dx + ax - sx, dy + ay - sy, bx - ax, by - ay);
        }
    },
    // nas horas livres, pinta um pedaço que ainda falta perto de (x, y): andando, o chão já está pronto quando chega
    prepara(x, y, raio = 2, ms = 4) {
      const t0 = performance.now();
      while (performance.now() - t0 < ms) {
        if (!job) {
          const ci0 = Math.floor(x / CH), cj0 = Math.floor(y / CH);
          busca: for (let r = 0; r <= raio; r++) for (let cj = cj0 - r; cj <= cj0 + r; cj++) for (let ci = ci0 - r; ci <= ci0 + r; ci++) {
            if (ci < 0 || cj < 0 || ci >= NX || cj >= NY || cache.has(cj * NX + ci)) continue;
            job = comeca(ci, cj); job.d = new Uint8ClampedArray(CH * CH * 4); break busca;
          }
          if (!job) return false;
        }
        for (let n = 0; n < 4 && job.py < CH; n++) linha(job);
        if (job.py >= CH) { guarda(job.cj * NX + job.ci, termina(job)); job = null; }
      }
      return true;
    },
    pronto: (x, y) => cache.has(Math.floor(y / CH) * NX + Math.floor(x / CH)),
    urgentes: () => pedaco.urgentes || 0,
  };
}

// ---------- v53: o Sal Branco ----------
function pecasDoSal(cen, IMG) {
  const tela = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; return [c, g]; };
  const R = (g, cor, x, y, w, h) => { g.fillStyle = cor; g.fillRect(x, y, w, h); };
  const peca = (nome, w, h, pe, desenho, raio = 0) => { if (cen.pecas[nome]) return; const [c, g] = tela(w, h); desenho(g); IMG[nome] = c; cen.pecas[nome] = { tam: [w, h], pe, raio }; };
  // um bloco de sal: contorno, corpo, lado da sombra e lascas; feito por fileiras de 4 em 4 pixels
  const bloco = (g, cx, base, alt, larg, sem) => {
    for (let y = 0; y < alt; y += 4) {
      const t = y / alt, w = Math.round(larg(t) * (0.92 + hash(y, sem) * 0.16) / 4) * 4, x = Math.round((cx - w / 2 + (hash(sem, y) - 0.5) * 6) / 4) * 4, yy = base - y - 4;
      R(g, '#8e8478', x - 4, yy, w + 8, 4); R(g, '#e6e0d4', x, yy, w, 4); R(g, '#b4aa9e', x + Math.round(w * 0.62 / 4) * 4, yy, w - Math.round(w * 0.62 / 4) * 4, 4); R(g, '#fbf9f2', x + 4, yy, Math.max(4, Math.round(w * 0.2 / 4) * 4), 4);
      if (hash(y + 3, sem) < 0.3) R(g, '#c8beb0', x + Math.round(hash(sem + 7, y) * w * 0.7 / 4) * 4, yy, 12, 4);
    }
    R(g, '#8e8478', cx - larg(1) / 2, base - alt - 4, larg(1), 4);
  };
  peca('pilar_sal', 96, 220, [48, 206], g => { R(g, '#a89e90', 8, 198, 80, 12); bloco(g, 48, 206, 192, t => 64 - 44 * t + 10 * Math.sin(t * 9), 3); }, 30);
  peca('pilar_sal2', 150, 170, [72, 156], g => { R(g, '#a89e90', 8, 148, 132, 12); bloco(g, 98, 152, 88, t => 62 - 40 * t, 11); bloco(g, 50, 156, 140, t => 66 - 46 * t + 6 * Math.sin(t * 12), 5); }, 44);
  peca('monte_sal', 120, 76, [60, 66], g => { R(g, '#b0a698', 6, 60, 108, 10); bloco(g, 60, 66, 52, t => 100 * (1 - t) + 8, 21); }, 34);
  peca('marco', 40, 132, [18, 126], g => {   // estaca com pano vermelho: marca o caminho no branco
    R(g, '#c8beb0', 6, 120, 26, 8); R(g, '#2a1a0e', 14, 6, 10, 118); R(g, '#7a5434', 16, 8, 5, 114); R(g, '#9a6e44', 16, 8, 2, 114);
    R(g, '#6a1e16', 20, 12, 18, 30); R(g, '#b03a28', 20, 12, 16, 24); R(g, '#d25a3a', 20, 12, 16, 5); R(g, '#b03a28', 28, 36, 6, 10); R(g, '#8a2a1e', 12, 14, 12, 6);
  });
  peca('estaca_guilda', 44, 118, [16, 112], g => {   // v54: a estaca da estrada, com o pano azul e a roda da Guilda
    R(g, 'rgba(40,24,14,.28)', 6, 106, 26, 8); R(g, '#2a1a0e', 11, 4, 10, 106); R(g, '#7a5434', 13, 6, 6, 102); R(g, '#9a6e44', 13, 6, 2, 102);
    R(g, '#16243a', 18, 10, 24, 28); R(g, '#2e4a6e', 18, 12, 22, 22); R(g, '#466a94', 18, 12, 22, 4); R(g, '#2e4a6e', 30, 34, 8, 8); R(g, '#16243a', 24, 34, 4, 4);
    R(g, '#d8b45a', 24, 18, 10, 2); R(g, '#d8b45a', 24, 28, 10, 2); R(g, '#d8b45a', 22, 20, 2, 8); R(g, '#d8b45a', 34, 20, 2, 8); R(g, '#d8b45a', 28, 20, 2, 8); R(g, '#d8b45a', 24, 23, 10, 2);
    R(g, '#c8b088', 10, 40, 12, 4); R(g, '#8a7452', 10, 44, 12, 2);
  });
  peca('ossos_bicho', 150, 60, [75, 40], g => {   // v54: a ossada de um bicho de carga, meio coberta
    const o = '#e4d8bc', s = '#a4926e', e = '#3a2a1e';
    for (const [x, y, w, h] of [[34, 32, 84, 2], [20, 34, 112, 3], [12, 37, 126, 5], [18, 42, 114, 3], [32, 45, 82, 2]]) R(g, 'rgba(60,36,18,.22)', x, y, w, h);
    R(g, s, 34, 24, 72, 6); R(g, o, 34, 22, 72, 5);
    for (let i = 0; i < 7; i++) { const h = 20 - Math.abs(i - 3) * 2; R(g, s, 44 + i * 9, 24 - h, 4, h + 14); R(g, o, 43 + i * 9, 22 - h, 4, h + 12); R(g, o, 45 + i * 9, 20 - h, 4, 3); }
    R(g, s, 108, 14, 28, 18); R(g, o, 106, 12, 26, 16); R(g, o, 130, 18, 14, 9); R(g, e, 112, 16, 5, 5); R(g, e, 136, 21, 3, 3); R(g, s, 118, 28, 22, 4);
    R(g, o, 20, 26, 16, 4); R(g, o, 14, 30, 8, 4); R(g, s, 24, 40, 26, 4); R(g, o, 24, 38, 26, 3); R(g, o, 86, 40, 22, 3); R(g, s, 86, 43, 22, 2);
    R(g, '#6a4a2e', 58, 36, 22, 5); R(g, '#4a3220', 58, 41, 22, 2);
  });
  peca('destroco', 190, 96, [95, 80], g => {   // v54: caixa quebrada, lona azul rasgada e corda: o que sobrou de uma caravana
    for (const [x, y, w, h] of [[22, 71, 142, 3], [12, 74, 164, 6], [18, 80, 150, 3], [34, 83, 112, 2]]) R(g, 'rgba(40,24,14,.28)', x, y, w, h);
    const cx = (x, y, w, h) => { R(g, '#2a1a0e', x - 2, y - 2, w + 4, h + 4); R(g, '#7a5634', x, y, w, h); for (let i = 0; i < w; i += 10) { R(g, '#5a3c22', x + i, y, 2, h); R(g, '#9a7048', x + i + 2, y, 2, h); } R(g, '#4a3020', x, y + 6, w, 4); };
    cx(18, 34, 50, 42); R(g, '#1e120a', 24, 30, 36, 14); R(g, '#8a6440', 16, 24, 8, 16); R(g, '#8a6440', 58, 20, 6, 18);
    R(g, '#16243a', 72, 48, 78, 28); R(g, '#2e4a6e', 74, 50, 74, 22); R(g, '#466a94', 78, 50, 40, 5); R(g, '#3a5a82', 96, 58, 46, 5); R(g, '#20344e', 84, 66, 58, 5); R(g, '#2e4a6e', 146, 60, 20, 10); R(g, '#16243a', 110, 72, 12, 8);
    R(g, '#d8b45a', 104, 55, 10, 2); R(g, '#d8b45a', 102, 57, 2, 7); R(g, '#d8b45a', 114, 57, 2, 7); R(g, '#d8b45a', 104, 64, 10, 2);
    R(g, '#c8b088', 140, 78, 34, 3); R(g, '#c8b088', 170, 74, 4, 6); R(g, '#8a7452', 140, 81, 30, 2); R(g, '#7a5634', 156, 44, 26, 5); R(g, '#5a3c22', 156, 49, 26, 2); R(g, '#7a5634', 6, 78, 24, 4);
  }, 40);
  peca('jarro', 92, 116, [46, 108], g => {   // o jarrão de todos, com concha de cabo comprido e desenho de gotas
    R(g, 'rgba(40,24,14,.3)', 10, 100, 74, 10);
    for (let y = 0; y < 92; y += 4) { const t = y / 92, w = Math.round((t < 0.12 ? 34 : 30 + 44 * Math.sin(Math.min(1, (t - 0.06) * 1.05) * 2.7)) / 4) * 4, x = 46 - w / 2; R(g, '#3e2012', x - 4, 14 + y, w + 8, 4); R(g, '#b0683e', x, 14 + y, w, 4); R(g, '#d08a58', x + 4, 14 + y, Math.max(4, w * 0.22 | 0), 4); R(g, '#8a4a2a', x + (w * 0.72 | 0), 14 + y, w - (w * 0.72 | 0), 4); }
    R(g, '#3e2012', 26, 8, 40, 8); R(g, '#2a4e5a', 30, 10, 32, 5);
    for (let i = 0; i < 5; i++) { R(g, '#e8dcc0', 22 + i * 11, 48, 4, 4); R(g, '#e8dcc0', 20 + i * 11, 52, 8, 6); }
    R(g, '#6e4a2a', 60, 0, 4, 16); R(g, '#8a6038', 60, 0, 2, 16);
  }, 30);
  peca('esteira_sal', 210, 110, [105, 104], g => {   // cama baixa: bloco de sal com pele e manta por cima
    R(g, '#8e8478', 0, 26, 210, 84); R(g, '#e6e0d4', 4, 30, 202, 62); R(g, '#b4aa9e', 4, 92, 202, 14); R(g, '#a08460', 10, 34, 190, 54); R(g, '#c4a67c', 10, 34, 190, 6);
    for (let i = 0; i < 6; i++) R(g, i % 2 ? '#2e6a74' : '#c8b894', 70 + i * 21, 34, 21, 54); R(g, '#f0ece2', 16, 40, 44, 40); R(g, '#c8beb0', 16, 74, 44, 6);
  });
  peca('bomba', 170, 190, [80, 180], g => {   // a bomba das Correntes: caldeira, roda e o cano que some no chão
    R(g, 'rgba(60,40,30,.3)', 6, 168, 160, 16);
    R(g, '#241c18', 20, 60, 74, 116); R(g, '#5a4c44', 24, 64, 66, 108); R(g, '#7a6a5e', 28, 64, 14, 108); R(g, '#3a302a', 76, 64, 14, 108);
    for (const y of [76, 112, 152]) { R(g, '#241c18', 22, y, 70, 6); for (let x = 28; x < 88; x += 12) R(g, '#a89888', x, y + 1, 4, 3); }
    R(g, '#241c18', 46, 14, 20, 48); R(g, '#5a4c44', 50, 16, 10, 46); R(g, '#8a4a2a', 48, 30, 14, 5);
    g.fillStyle = '#241c18'; g.beginPath(); g.arc(126, 112, 38, 0, 6.283); g.fill(); g.strokeStyle = '#8a4a2a'; g.lineWidth = 8; g.beginPath(); g.arc(126, 112, 30, 0, 6.283); g.stroke();
    g.lineWidth = 5; g.strokeStyle = '#a8603a'; for (let i = 0; i < 3; i++) { const a = i * 1.047 + 0.3; g.beginPath(); g.moveTo(126 - Math.cos(a) * 28, 112 - Math.sin(a) * 28); g.lineTo(126 + Math.cos(a) * 28, 112 + Math.sin(a) * 28); g.stroke(); }
    R(g, '#c8a46a', 122, 108, 8, 8); R(g, '#241c18', 0, 140, 26, 16); R(g, '#7a6a5e', 0, 143, 26, 7); R(g, '#241c18', 0, 140, 14, 40); R(g, '#5a4c44', 3, 146, 8, 34);
  });
  peca('estalagmite', 60, 90, [30, 82], g => bloco(g, 30, 82, 74, t => 40 - 34 * t, 31), 18);
}
function montaBranco(coisas, poe, veios) {
  const F = LUGAR.fendas, W = LUGAR.raspagem;
  // nada de pedra escura nem de mato no sal, nem dentro da fenda
  for (let i = coisas.length - 1; i >= 0; i--) { const c = coisas[i]; if (['pedra_pequena', 'arbusto', 'pedra_grande', 'sal'].includes(c.nome) && (c.nome === 'sal' ? naFenda(c.x, c.y, 120) : noBranco0(c.x, c.y, 0.97))) coisas.splice(i, 1); }
  for (const c of coisas) if (c.usa === 'sucata' && naFenda(c.x, c.y, 200)) c.y -= 900;
  // a parede norte, a beira sul e a ponta leste, em pedaços pequenos para a colisão acompanhar a curva
  const rocha = (x, y, w, h) => coisas.push({ tipo: 'peca', nome: 'rocha', x, y, oculto: true, caixas: [[-w / 2, -h / 2, w, h]] });
  for (let x = FENDA.x0 + 40; x < FENDA.x1; x += 80) { rocha(x, fendaN(x) - FENDA.alto / 2, 82, FENDA.alto - 6); if (Math.abs(x - PASSO_SUL) > 110) rocha(x, fendaS(x) + 24, 82, 30); }
  for (let y = 8300; y < 8900; y += 80) rocha(FENDA.x1 + 40, y, 90, 84);
  // portas que abrem, escadas de corda, o jarrão e lampiões
  for (const p of PORTAS_FENDA) if (p.id) {
    const y = fendaN(p.x) + 14; coisas.push({ tipo: 'ponto', x: p.x, y, usa: 'entrar', casa: p.id, alcance: 105 }); CASAS.find(c => c.id === p.id).porta = { x: p.x, y };
  }
  for (const c of CORDAS) {
    const dentro = [c.x, fendaN(c.x) + 16], fora = [c.x, fendaN(c.x) - FENDA.alto - 18];
    coisas.push({ tipo: 'ponto', x: dentro[0], y: dentro[1], usa: 'corda', sobe: true, para: fora, alcance: 80 }, { tipo: 'ponto', x: fora[0], y: fora[1], usa: 'corda', sobe: false, para: dentro, alcance: 80 });
  }
  const jarro = poe('jarro', 36410, 8640, { usa: 'jarro', alcance: 105 });
  const fogoFendas = poe('fogueira', 35800, 8680, { fogo: true });
  poe('lampiao', 36500, 8690, { luz: true });
  for (const x of [35130, 35460, 35800, 36110, 36420, 36720, 37020, 37330]) poe('lampiao', x, fendaN(x) + 16, { luz: true });
  poe('monte_sal', 35020, 8480); poe('monte_sal', 37360, 8560); poe('caixote', 35480, fendaN(35480) + 30); poe('barril', 35770, fendaN(35770) + 26); poe('barril', 36680, fendaS(36680) - 30); poe('caixote', 35330, fendaS(35330) - 26);
  // a Raspagem: tendas, montes de sal raspado e a bomba que puxa a água de baixo da planície
  poe('tenda', W.x - 260, W.y - 90); poe('tenda', W.x + 300, W.y - 150);
  const fogoRaspagem = poe('fogueira', W.x - 40, W.y + 70, { fogo: true });
  const bomba = poe('bomba', W.x + 60, W.y - 190, { usa: 'bomba', alcance: 130, caixas: [[-60, -50, 140, 54]] });
  for (const [dx, dy] of [[-420, 120], [-330, 190], [380, 80], [470, 20], [200, 230], [-120, -330]]) poe('monte_sal', W.x + dx, W.y + dy);
  poe('caixote', W.x - 140, W.y - 160); poe('barril', W.x - 90, W.y - 200); poe('barril', W.x + 170, W.y - 160); poe('jaula', W.x + 520, W.y - 160, { caixas: [[-54, -40, 108, 46]] });
  for (const [dx, dy] of [[-180, 60], [220, -60]]) poe('lampiao', W.x + dx, W.y + dy, { luz: true });
  // o caminho marcado com estacas de pano vermelho, desde a beira do sal
  let anda = 0;
  for (let i = 1; i < TRILHA_SAL.length; i++) {
    const [ax, ay] = TRILHA_SAL[i - 1], [bx, by] = TRILHA_SAL[i], L = Math.hypot(bx - ax, by - ay);
    for (; anda < L; anda += 420) { const x = ax + (bx - ax) * anda / L, y = ay + (by - ay) * anda / L, l = (Math.round(x) & 1) ? 1 : -1; if (noBranco0(x, y, 1.02) && x < 34800) poe('marco', x - (by - ay) / L * 78 * l, y + (bx - ax) / L * 78 * l); }
    anda -= L;
  }
  // pilares, montes, crostas e lajes de sal: longe um do outro, da vila, da Raspagem e do caminho
  const livre = (x, y, d) => noBranco0(x, y, 0.93) && x < VW0 - 300 && !naFenda(x, y, 260) && Math.hypot(x - W.x, y - W.y) > 760 && !TRILHA_SAL.some((p, i) => i && distSeg(x, y, TRILHA_SAL[i - 1], p) < 170) &&
    coisas.every(c => Math.abs(c.x - x) > d || Math.abs(c.y - y) > d);
  let sem = 0;
  const solta = (n, d, faz) => { for (let i = 0, t = 0; i < n && t < 900; t++) { sem++; const x = Math.round(BRANCO.x + (hash(sem, 71) * 2 - 1) * BRANCO.rx), y = Math.round(BRANCO.y + (hash(83, sem) * 2 - 1) * BRANCO.ry); if (livre(x, y, d)) { faz(x, y, i); i++; } } };
  solta(34, 420, (x, y, i) => poe(i % 3 ? 'pilar_sal' : 'pilar_sal2', x, y));
  solta(26, 300, (x, y) => poe('monte_sal', x, y));
  solta(18, 500, (x, y) => veios.push(poe(MINERIO.sal.img, x, y, { usa: 'veio', min: 'sal', n: veios.length, carga: MINERIO.sal.carga, alcance: 110 })));   // no fim da lista: o save guarda pela ordem
  solta(4, 900, (x, y) => poe('esqueleto', x, y, { chao: true }));
  void F;
  return { jarro, bomba, fogoFendas, fogoRaspagem };
}
// a parede da rocha branca da fenda, com as camadas de sal; serve para fora e para dentro
const CAMADAS = ['#d8cec0', '#c4b6a4', '#b09c88', '#a48e7c', '#8e7a6a', '#7c6a5e'];
function pintaFenda(g, x0, y0) {
  const N = FENDA.alto, dim = (x, a, b) => x > x0 - a && x < x0 + CH + b;
  g.save(); g.translate(-x0, -y0);
  for (let x = Math.max(FENDA.x0 - 260, x0 - 4) & ~3; x < Math.min(FENDA.x1 + 60, x0 + CH); x += 4) {
    const ent = x < FENDA.x0 ? (x - FENDA.x0 + 260) / 260 : 1;   // a rampa da ponta oeste: a parede vai crescendo
    const n = fendaN(x), s = fendaS(x), alt = Math.round(N * ent / 4) * 4;
    if (x >= FENDA.x1) { g.fillStyle = '#7c6a5e'; g.fillRect(x, n - alt, 4, s - n + alt + 30); g.fillStyle = '#b09c88'; g.fillRect(x, n - alt, 4, 10); continue; }
    for (let k = 0; k < 6; k++) { const a = Math.round(alt * k / 6), b = Math.round(alt * (k + 1) / 6), on = Math.round((hash(x >> 4, k) - 0.5) * 10 * ent); g.fillStyle = CAMADAS[k]; g.fillRect(x, n - alt + a + (k ? on : 0), 4, b - a + 10); }
    if (hash(x, 17) < 0.35) { const h = hash(x, 5); g.fillStyle = h < 0.5 ? 'rgba(60,40,30,.28)' : 'rgba(255,250,240,.3)'; g.fillRect(x, Math.round(n - alt + 12 + h * alt * 0.7), 4, 10 + Math.round(hash(5, x) * 34)); }
    g.fillStyle = '#fbf9f2'; g.fillRect(x, n - alt - 4, 4, 6); g.fillStyle = 'rgba(70,48,38,.45)'; g.fillRect(x, n - alt + 2, 4, 5);   // a beira de cima
    const ch = Math.min(1, ent * 1.4);   // o chão da fenda: poeira de sal pisada
    g.fillStyle = ch < 1 ? `rgba(196,182,162,${ch})` : '#c4b6a2'; g.fillRect(x, n, 4, s - n);
    if (ent === 1) { g.fillStyle = 'rgba(70,50,40,.34)'; g.fillRect(x, n, 4, 22); g.fillStyle = 'rgba(70,50,40,.16)'; g.fillRect(x, n + 22, 4, 26); }
    const vao = Math.abs(x - PASSO_SUL) + (hash(x >> 3, 23) - 0.5) * 14, ab = Math.min(1, Math.max(0, (vao - 82) / 44));
    if (ab < 1) {   // a passagem: a beira vai baixando, e o chão da vila se mistura com o sal
      const d = Math.round(22 * ab / 2) * 2; if (d) { g.fillStyle = '#6a584c'; g.fillRect(x, s, 4, d); g.fillStyle = '#4e4038'; g.fillRect(x, s, 4, Math.min(d, 6)); g.fillStyle = '#fbf9f2'; g.fillRect(x, s + d, 4, 4); }
      for (let q = d ? d + 4 : 0; q < 60; q += 4) if (hash(x * 3 + q, 71) > q / 60 + ab * 0.5) { g.fillStyle = q < 24 ? '#c4b6a2' : '#d2c6b4'; g.fillRect(x, s + q, 4, 4); }
      continue;
    }
    g.fillStyle = '#6a584c'; g.fillRect(x, s, 4, Math.round(22 * ent)); g.fillStyle = '#4e4038'; g.fillRect(x, s, 4, Math.round(6 * ent)); g.fillStyle = '#fbf9f2'; g.fillRect(x, s + Math.round(22 * ent), 4, 6);   // a beira sul (só o topo)
  }
  for (let k = 0; k < 900; k++) {   // pedrinhas, manchas e pegadas no chão
    const x = Math.round(FENDA.x0 + hash(k, 41) * (FENDA.x1 - FENDA.x0)); if (!dim(x, 20, 20)) continue;
    const y = Math.round(fendaN(x) + 30 + hash(43, k) * (fendaS(x) - fendaN(x) - 44)); g.fillStyle = ['#b0a08a', '#d8ccb8', '#a8967e'][k % 3]; g.fillRect(x, y, 4 + (k % 4) * 4, 3);
  }
  const PANO = ['#a63c2c', '#2e6a74', '#c8943c', '#6a4a7a', '#3a6a8a'];
  for (const p of PORTAS_FENDA) {
    if (!dim(p.x, 160, 160)) continue;
    const y = fendaN(p.x) + 2, id = p.id, w = p.id === 'gruta' ? 104 : 72, h = p.id === 'gruta' ? 150 : 132;
    g.fillStyle = '#6a584c'; g.fillRect(p.x - w / 2 - 12, y - h - 10, w + 24, h + 10); g.fillStyle = '#e6e0d4'; g.fillRect(p.x - w / 2 - 10, y - h - 8, w + 20, 6); g.fillRect(p.x - w / 2 - 10, y - h - 8, 6, h + 8);
    g.fillStyle = '#1a120e'; g.fillRect(p.x - w / 2, y - h, w, h); g.fillStyle = id ? 'rgba(255,190,110,.35)' : 'rgba(255,190,110,.12)'; g.fillRect(p.x - w / 2 + 8, y - h + 26, w - 16, h - 26);
    g.fillStyle = PANO[p.cor];   // o pano da porta: fechado em casa de morador, puxado de lado onde se entra
    if (!id) { g.fillRect(p.x - w / 2 + 2, y - h, w - 4, h - 12); g.fillStyle = 'rgba(0,0,0,.22)'; for (let q = 8; q < w; q += 16) g.fillRect(p.x - w / 2 + q, y - h, 5, h - 12); g.fillStyle = '#e8dcc0'; g.fillRect(p.x - w / 2 + 2, y - 34, w - 4, 5); }
    else { g.fillRect(p.x - w / 2, y - h, w, 16); g.fillRect(p.x - w / 2, y - h, 16, h - 26); g.fillStyle = '#e8dcc0'; for (let q = 4; q < w; q += 14) g.fillRect(p.x - w / 2 + q, y - h + 16, 6, 6); }
    for (const l of [-1, 1]) if (p.id !== 'gruta') { g.fillStyle = '#6a584c'; g.fillRect(p.x + l * 74 - 15, y - 118, 30, 34); g.fillStyle = '#2a1c14'; g.fillRect(p.x + l * 74 - 12, y - 114, 24, 28); g.fillStyle = 'rgba(255,190,110,.4)'; g.fillRect(p.x + l * 74 - 8, y - 104, 16, 18); }
    if (id === 'fendas') { g.fillStyle = '#5a3a22'; g.fillRect(p.x - 34, y - h - 44, 68, 30); g.fillStyle = '#a07448'; g.fillRect(p.x - 31, y - h - 41, 62, 24); g.fillStyle = '#fbf9f2'; g.fillRect(p.x - 12, y - h - 37, 24, 16); g.fillStyle = '#b4aa9e'; g.fillRect(p.x + 4, y - h - 37, 8, 16); }
    if (id === 'pouso') { g.fillStyle = '#5a3a22'; g.fillRect(p.x - 34, y - h - 44, 68, 30); g.fillStyle = '#a07448'; g.fillRect(p.x - 31, y - h - 41, 62, 24); g.fillStyle = '#2e3a5a'; g.fillRect(p.x - 22, y - h - 30, 44, 8); g.fillStyle = '#e8dcc0'; g.fillRect(p.x - 22, y - h - 36, 12, 7); }
    if (id === 'gruta') { g.fillStyle = '#4a8a98'; for (const [dx, dy] of [[-20, 0], [0, -8], [20, 0]]) { g.fillRect(p.x + dx - 2, y - h - 40 + dy, 4, 6); g.fillRect(p.x + dx - 5, y - h - 34 + dy, 10, 12); } }
  }
  for (const c of CORDAS) {   // escadas de corda
    if (!dim(c.x, 60, 60)) continue;
    const a = fendaN(c.x) - N - 8, b = fendaN(c.x) + 8;
    g.fillStyle = '#5a4026'; g.fillRect(c.x - 20, a, 5, b - a); g.fillRect(c.x + 15, a, 5, b - a); g.fillStyle = '#c8a46a'; g.fillRect(c.x - 19, a, 2, b - a); g.fillRect(c.x + 16, a, 2, b - a);
    for (let y = a + 8; y < b - 4; y += 16) { g.fillStyle = '#4a2e18'; g.fillRect(c.x - 18, y, 36, 6); g.fillStyle = '#a87a4a'; g.fillRect(c.x - 18, y, 36, 3); }
    g.fillStyle = '#3a2414'; for (const l of [-20, 14]) g.fillRect(c.x + l, a - 6, 8, 12);
  }
  // varais de pano entre a parede e a beira, com bandeirinhas
  for (const [vx, k] of [[35480, 0], [36740, 2]]) if (dim(vx, 260, 260)) for (let i = 0; i < 9; i++) { const x = vx - 160 + i * 40, y = fendaN(x) - 176 + Math.round(18 * Math.sin(i / 8 * 3.14)); g.fillStyle = '#5a4026'; g.fillRect(x - 20, y - 2, 40, 2); g.fillStyle = PANO[(i + k) % 5]; g.fillRect(x - 8, y, 16, 14); g.fillRect(x - 5, y + 14, 10, 6); }
  g.restore();
}
function pintaRocha(g, C) {   // por dentro da rocha branca: paredes em camadas, chão de sal batido, porta com luz
  const [x, y, w, h] = C.sala, gruta = C.id === 'gruta', X = x - 40, W = w + 80, Y = y - 170, Hh = h + 230;
  g.fillStyle = '#0c0806'; g.fillRect(X - 14, Y - 14, W + 28, Hh + 28);
  const P = gruta ? ['#5a5a62', '#6a6a70', '#5e6066', '#52545c', '#484a52', '#3e4048'] : ['#8a7a6a', '#a4927e', '#b4a28c', '#a08c78', '#8e7a68', '#7a685a'];
  for (let vx = X; vx < X + W; vx += 8) for (let k = 0; k < 6; k++) { g.fillStyle = P[k]; g.fillRect(vx, Y + k * 28 + (k ? Math.round((hash(vx >> 4, k + 60) - 0.5) * 12) : 0), 8, 40); }
  g.fillStyle = gruta ? '#6a6e74' : '#b4a48e'; g.fillRect(X, y, W, h + 60);
  for (let i = 0; i < (gruta ? 900 : 380); i++) { g.fillStyle = gruta ? ['#60646a', '#767a80', '#565a60'][i % 3] : ['#a69680', '#c4b6a0', '#9c8a74'][i % 3]; g.fillRect(X + 4 + Math.round(hash(i, x) * (W - 40)), y + 4 + Math.round(hash(y, i) * (h + 44)), 8 + (i % 5) * 6, 4); }
  g.fillStyle = 'rgba(0,0,0,.28)'; g.fillRect(X, y - 4, W, 26);
  if (gruta) {   // o poço da nascente, com a luz azul da água
    const px = x + w / 2 + 120, py = y + 300, el = (k, cor) => { g.fillStyle = cor; g.beginPath(); g.ellipse(px, py, 300 * k, 130 * k, 0, 0, 6.283); g.fill(); };
    el(1.12, '#e6e0d4'); el(1.05, '#a89e90'); el(1, '#1e4a5a'); el(0.8, '#266070'); el(0.5, '#1a4252');
    g.fillStyle = '#7ab8c4'; for (let k = 0; k < 16; k++) g.fillRect(Math.round(px + (hash(k, 23) - 0.5) * 420), Math.round(py + (hash(29, k) - 0.5) * 150), 12 + (k % 4) * 8, 2);
    for (let k = 0; k < 26; k++) { const vx = X + 20 + Math.round(hash(k, 31) * (W - 60)), c = 24 + Math.round(hash(37, k) * 66); for (let q = 0; q < c; q += 4) { const l = Math.max(4, Math.round((1 - q / c) * 18 / 4) * 4); g.fillStyle = '#d8d2c6'; g.fillRect(vx - l / 2, Y + q, l, 4); g.fillStyle = '#8e8a88'; g.fillRect(vx, Y + q, l / 2, 4); } }
  }
  g.fillStyle = '#2a201a'; g.fillRect(X - 14, y + h + 60, W + 28, 14);
  const px = x + w / 2; g.fillStyle = '#f0e4c8'; g.fillRect(px - 50, y + h + 54, 100, 22); g.fillStyle = '#fffaf0'; g.fillRect(px - 42, y + h + 58, 84, 14);
  if (!gruta) { g.fillStyle = '#2e5a64'; g.fillRect(px - 60, y + h + 20, 120, 34); g.fillStyle = '#3e7a84'; g.fillRect(px - 56, y + h + 24, 112, 26); }
}
// v58: dentro de casa a luz vem de lampiões presos na parede e de velas nas mesas, não de postes de rua
let LUMI = null, VELA = null;
function pinta(w, h, l) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); for (const [cor, ...r] of l) { g.fillStyle = cor; g.fillRect(...r); } return c; }
function luzDeParede(coisas, x, y) {
  LUMI = LUMI || pinta(24, 38, [['#1c130b', 9, 0, 6, 12], ['#6e4e2e', 10, 1, 4, 10], ['#1c130b', 4, 8, 16, 4], ['#4a4640', 5, 9, 14, 2], ['#1c130b', 5, 12, 14, 22], ['#8a8478', 6, 12, 12, 3], ['#ffe9a8', 7, 15, 10, 13], ['#fff6d8', 9, 17, 5, 9], ['#8a8478', 6, 28, 12, 4], ['#4a4640', 6, 31, 12, 2], ['#4a4640', 11, 15, 1, 13]]);
  coisas.push({ tipo: 'peca', nome: 'lampiao', img: LUMI, x, y, ox: 12, oy: 82, luz: true, dl: [0, -61], raioLuz: 420 });
}
function velaNaMesa(coisas, x, y, alto = 54, raioLuz = 250) {
  VELA = VELA || pinta(10, 14, [['#1c130b', 1, 3, 8, 11], ['#e8dcc0', 3, 4, 4, 7], ['#b8a888', 6, 4, 1, 7], ['#6e4e2e', 2, 11, 6, 2]]);
  coisas.push({ tipo: 'peca', nome: 'lampiao', img: VELA, x, y: y + 1, ox: 5, oy: alto + 12, luz: true, dl: [0, -alto - 10], raioLuz });
}
function dentroDaRocha(C, poe, coisas) {
  const [x, y, w, h] = C.sala, mx = x + w / 2;
  luzDeParede(coisas, x + 34, y); luzDeParede(coisas, x + w - 34, y);
  if (C.id === 'fendas') {
    poe('balcao', mx, y + 170, { caixas: [[-210, -40, 420, 44]] });
    for (const d of [-180, 180]) poe('estante_pedra', mx + d, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja: 'fendas', n: d > 0 ? 1 : 0, de: 2 } });
    poe('monte_sal', x + 70, y + h - 50); poe('caixote', x + w - 60, y + h - 40); poe('barril', x + w - 110, y + h - 30);
  } else if (C.id === 'bomba') {   // v62: a roda, o cano morno e o baú de quem cuidava
    poe('bomba_roda', x + 300, y + 150, { caixas: [[-150, -70, 300, 104]], usa: 'bombaV', alcance: 200 }); poe('bau_casa', x + 660, y + 90, { caixas: [[-55, -40, 110, 44]], usa: 'bauV', alcance: 125 });
    poe('barril', x + 50, y + h - 40); poe('barril', x + 100, y + h - 26); poe('caixote', x + w - 60, y + h - 40); poe('moita', x + 60, y + 60, { raio: 0 });
  } else if (C.id === 'pouso') {
    [x + 130, x + 380, x + 630].forEach((cx, i) => poe('esteira_sal', cx, y + 120, { caixas: [[-105, -74, 210, 76]], ...(i === 1 ? { usa: 'pousoCama', alcance: 160 } : {}) }));
    poe('tapete', mx, y + 330, { chao: true }); poe('jarro', x + 50, y + h - 30); poe('mesa_casa', x + w - 90, y + h - 50, { caixas: [[-65, -40, 130, 44]] });
  } else {
    const px = mx + 120, py = y + 300;
    for (const [dx, dy, bw, bh] of [[0, 0, 540, 150], [0, 0, 420, 200], [0, 0, 260, 236]]) coisas.push({ tipo: 'peca', nome: 'rocha', x: px + dx, y: py + dy, oculto: true, caixas: [[-bw / 2, -bh / 2, bw, bh]] });
    coisas.push({ tipo: 'ponto', x: px - 60, y: py + 150, usa: 'nascente', alcance: 230 });
    for (const [dx, dy] of [[-560, -120], [-500, 260], [520, 200], [560, -40], [-300, -250], [440, -240]]) poe('estalagmite', px - 120 + dx, py + dy + 60);
  }
}

// o que está em volta de cada um: a lista curta só é refeita quando a pessoa anda um pouco, quando algo novo aparece no mapa ou de vez em quando
const EM_VOLTA = new WeakMap();
function emVolta(p, coisas) {
  let v = EM_VOLTA.get(p);
  if (!v || v.de !== coisas || v.n !== coisas.length || ++v.usos > 40 || Math.abs(p.x - v.x) > 90 || Math.abs(p.y - v.y) > 90) {
    v = { de: coisas, n: coisas.length, usos: 0, x: p.x, y: p.y, l: coisas.filter(c => !c.chao && c.tipo === 'peca' && Math.abs(c.x - p.x) <= 420 + (c.vao || 0) && Math.abs(c.y - p.y) <= 320 + (c.vao || 0)) };
    EM_VOLTA.set(p, v);
  }
  return v.l;
}
// quem está perto de quem: a gente do mapa em quadras de 256, refeitas a cada passo do jogo (contaPasso). Ninguém anda uma quadra num passo
let PASSO = 0, QG = { de: null, n: 0, passo: -1, m: new Map() };
export const contaPasso = () => { PASSO++; };
function emQuadras(gente) {
  if (QG.de === gente && QG.n === gente.length && QG.passo === PASSO) return QG.m;
  const m = QG.m; for (const l of m.values()) l.length = 0; if (m.size > 900) m.clear();
  for (let i = 0; i < gente.length; i++) { const o = gente[i], k = Math.floor(o.x / 256) * 4096 + Math.floor(o.y / 256); let l = m.get(k); if (!l) m.set(k, l = []); l.push(o); }
  QG.de = gente; QG.n = gente.length; QG.passo = PASSO; return m;
}
export function empurra(p, coisas, gente, R = 16) {   // a Mãe-dos-Cânions passa por cima do próprio ninho
  for (const c of emVolta(p, coisas)) {
    if (c.chao || c.tipo !== 'peca' || c.nome === 'ninho' && p.fera === 'mae' || c.oculto && c.vai || Math.abs(c.x - p.x) > 320 + (c.vao || 0) || Math.abs(c.y - p.y) > 220 + (c.vao || 0)) continue;
    if (c.caixas) {
      for (const [bx, by, bw, bh] of c.caixas) {
        const x0 = c.x + bx - R, x1 = c.x + bx + bw + R, y0 = c.y + by - R * 0.6, y1 = c.y + by + bh + R * 0.6;
        if (p.x > x0 && p.x < x1 && p.y > y0 && p.y < y1) {
          const m = [p.x - x0, x1 - p.x, p.y - y0, y1 - p.y], k = m.indexOf(Math.min(...m));
          if (k === 0) p.x = x0; else if (k === 1) p.x = x1; else if (k === 2) p.y = y0; else p.y = y1;
        }
      }
    } else if (c.raio) {
      const rx = c.raio + R, ry = (c.raio + R) * 0.55, dx = (p.x - c.x) / rx, dy = (p.y - c.y) / ry, d = Math.hypot(dx, dy);
      if (d < 1 && d > 0.0001) { p.x = c.x + dx / d * rx; p.y = c.y + dy / d * ry; }
    }
  }
  const Q = gente.length && emQuadras(gente), qx = Math.floor(p.x / 256), qy = Math.floor(p.y / 256);
  for (let i = 0; Q && i < 9; i++) for (const o of Q.get((qx + i % 3 - 1) * 4096 + qy + (i / 3 | 0) - 1) || []) {
    if (o === p || o.caido || o.oculto || o.atado || o.leva) continue;   // quem vem na corrente, ou leva você nas costas, não tranca o caminho
    const dx = p.x - o.x, dy = (p.y - o.y) * 1.8, d = Math.hypot(dx, dy), min = (o.raioP || 15) + (p.raioP || 15);
    if (d < min && d > 0.001) { p.x = o.x + dx / d * min; p.y = o.y + dy / d * min / 1.8; }
  }
  if (p.sub) {   // lá embaixo: só onde tem chão (salas e corredores)
    const AREAS = SALAS_E_CASAS;
    if (!AREAS.some(([x, y, w, h]) => p.x >= x && p.x <= x + w && p.y >= y && p.y <= y + h)) {
      let bx = p.x, by = p.y, bd = 1e9;
      for (const [x, y, w, h] of AREAS) { const cx = Math.max(x, Math.min(x + w, p.x)), cy = Math.max(y, Math.min(y + h, p.y)), d = Math.hypot(cx - p.x, cy - p.y); if (d < bd) { bd = d; bx = cx; by = cy; } }
      p.x = bx; p.y = by;
    }
    return;
  }
  if (dentroTunel(p.x, p.y, R)) {   // aqui em cima, a rocha dos túneis é parede
    const B = TUNEL.box, m = [p.x - (B[0] - R), B[2] + R - p.x, p.y - (B[1] - R), B[3] + R - p.y], k = m.indexOf(Math.min(...m));
    if (k === 0) p.x = B[0] - R; else if (k === 1) p.x = B[2] + R; else if (k === 2) p.y = B[1] - R; else p.y = B[3] + R;
  }
  if (!p.nada) doLago(p);   // o lago é fundo, menos em cima das passarelas (fora.js); o Capivarão anda dentro dele
  p.x = Math.max(40, Math.min(MW - 40, p.x)); p.y = Math.max(190, Math.min(MH - 12, p.y));
}

// o que já foi visto, numa grade de 200 em 200 pixels (para o mapa de papel)
export const CEL = 200, GW = Math.ceil(MW / CEL), GH = Math.ceil(MH / CEL);
export function descobre(visto, x, y, raio = 520) {
  const c0 = Math.max(0, Math.floor((x - raio) / CEL)), c1 = Math.min(GW - 1, Math.floor((x + raio) / CEL));
  const r0 = Math.max(0, Math.floor((y - raio) / CEL)), r1 = Math.min(GH - 1, Math.floor((y + raio) / CEL));
  for (let cy = r0; cy <= r1; cy++) for (let cx = c0; cx <= c1; cx++)
    if (Math.hypot(cx * CEL + CEL / 2 - x, (cy * CEL + CEL / 2 - y) * 1.2) < raio) visto[cy * GW + cx] = 1;
}

// os túneis têm a sua própria folha: o que já foi visto lá embaixo não se mistura com o deserto de cima
export const GWS = Math.ceil((TUNEL.box[2] - TUNEL.box[0]) / CEL), GHS = Math.ceil((TUNEL.box[3] - TUNEL.box[1]) / CEL);
export function descobreSub(visto, x, y, raio = 520) {
  x -= TUNEL.box[0]; y -= TUNEL.box[1];
  for (let cy = Math.max(0, Math.floor((y - raio) / CEL)); cy <= Math.min(GHS - 1, Math.floor((y + raio) / CEL)); cy++)
    for (let cx = Math.max(0, Math.floor((x - raio) / CEL)); cx <= Math.min(GWS - 1, Math.floor((x + raio) / CEL)); cx++)
      if (Math.hypot(cx * CEL + CEL / 2 - x, (cy * CEL + CEL / 2 - y) * 1.2) < raio) visto[cy * GWS + cx] = 1;
}
// a folha que está sendo mostrada: o deserto inteiro ou só os túneis
export const folhaDoMapa = (M, G, sub) => sub ? { x0: TUNEL.box[0], y0: TUNEL.box[1], w: TUNEL.box[2] - TUNEL.box[0], h: TUNEL.box[3] - TUNEL.box[1], gw: GWS, gh: GHS, visto: G.vistoSub, img: M.mapaSub }
  : { x0: 0, y0: 0, w: MW, h: MH, gw: GW, gh: GH, visto: G.visto, img: M.mapa };
