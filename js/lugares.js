// Rahal: onde fica cada coisa no mapa da Fase 1 (dados puros, sem DOM; o trabalhador do chão também lê).
// Coordenadas em tiles (32 px). O mapa tem 384 x 288 tiles.
import { TS } from './core.js?v=0.4.0';

// lado de fora da mina (quem acorda sozinho no deserto, e o título do jogo)
export const START = { x: 41.5 * TS, y: 67 * TS };

// ---------- dentro da Mina das Correntes ----------
// a montanha é um bloco de rocha; os túneis são retângulos cavados nele. '.' chão, ',' fresta baixa (só passa agachado)
export const MINE = { x0: 6, y0: 20, x1: 38, y1: 57 };
const MINE_RECTS = [
  ['.', 9, 23, 20, 30], ['.', 8, 25, 8, 29], ['.', 12, 22, 17, 22],   // galeria do sal (onde os presos trabalham)
  ['.', 21, 26, 28, 27],                                               // túnel principal (com trilho)
  ['.', 28, 24, 33, 29],                                               // encruzilhada
  ['.', 34, 26, 34, 27], ['.', 35, 23, 37, 28],                         // depósito
  ['.', 31, 30, 32, 42],                                               // corredor do sul
  ['.', 25, 43, 36, 51],                                               // salão dos guardas
  ['.', 33, 52, 34, 57],                                               // saída para a boca da mina
  ['.', 12, 46, 24, 47],                                               // corredor do oeste (a ronda vai até o fim)
  ['.', 9, 38, 11, 55], ['.', 8, 41, 8, 44], ['.', 12, 50, 12, 53],    // túnel velho
  [',', 10, 31, 11, 37],                                               // fresta aberta pelo desabamento
  [',', 10, 56, 11, 57],                                               // fresta de saída, na encosta
];
const MW_ = MINE.x1 - MINE.x0 + 1, MH_ = MINE.y1 - MINE.y0 + 1;
const MGRID = new Uint8Array(MW_ * MH_); // 0 rocha, 1 chão, 2 fresta baixa
for (const [c, x0, y0, x1, y1] of MINE_RECTS) for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) MGRID[(y - MINE.y0) * MW_ + x - MINE.x0] = c === ',' ? 2 : 1;
export const inMineBlock = (tx, ty) => tx >= MINE.x0 && tx <= MINE.x1 && ty >= MINE.y0 && ty <= MINE.y1;
// -1 fora do bloco; 0 rocha; 1 chão; 2 fresta baixa
export function mineTile(tx, ty) { return inMineBlock(tx, ty) ? MGRID[(ty - MINE.y0) * MW_ + tx - MINE.x0] : -1; }
// a passagem pela boca da mina (fora do bloco, debaixo do desenho da entrada)
export const DOORWAY = { x0: 33, x1: 34, y0: 58, y1: 61 };
export const inDoorway = (tx, ty) => tx >= DOORWAY.x0 && tx <= DOORWAY.x1 && ty >= DOORWAY.y0 && ty <= DOORWAY.y1;
// onde o fugitivo acorda acorrentado
export const MINE_START = { x: 12.5 * TS, y: 24.4 * TS };
export const CHAIN_ANCHOR = { x: 12.5 * TS, y: 22.7 * TS };
// trilho do carrinho no túnel principal
export const RAIL = { x0: 20 * TS, x1: 29 * TS, y: 26.95 * TS };

// estrada velha: corre de oeste para leste; y em pixels para cada x em pixels
export const ROAD_X0 = 46 * TS;
export function roadY(px) { return 148 * TS + Math.sin(px * .0021) * 120 + Math.sin(px * .0067 + 1) * 26 + Math.max(0, px - 250 * TS) * .04; }

// trilhas de cascalho (linhas quebradas em tiles); largura em pixels
export const TRAILS = [
  { w: 20, pts: [[38, 63], [42, 72], [47, 86], [50, 104], [52, 124], [55, 142], [58, roadAt(58)]] },   // mina -> estrada
  { w: 16, pts: [[180, roadAt(180)], [192, 130], [208, 112], [222, 96], [228, 88]] },                   // estrada -> mirante
  { w: 22, pts: [[298, roadAt(298)], [299, 166]] },                                                       // estrada -> Cisterna
];
function roadAt(tx) { return roadY(tx * TS) / TS; }

// prédios: retângulo em tiles (inclusivo), porta na parede sul em x=door; mat: zinco | barro
export const BUILDINGS = [
  { id: 'barraco', name: 'Barraco do Posto 7', x0: 150, y0: 134, x1: 154, y1: 137, door: 152, mat: 'zinco' },
  { id: 'casaA', x0: 284, y0: 165, x1: 289, y1: 169, door: 286, mat: 'barro' },
  { id: 'casaB', x0: 293, y0: 163, x1: 297, y1: 167, door: 295, mat: 'barro' },
  { id: 'casaC', x0: 305, y0: 165, x1: 310, y1: 170, door: 307, mat: 'barro' },
  { id: 'pousada', name: 'Pousada da Cisterna', x0: 283, y0: 185, x1: 290, y1: 190, door: 286, mat: 'barro' },
  { id: 'casaE', x0: 306, y0: 185, x1: 311, y1: 189, door: 308, mat: 'barro' },
  { id: 'clinica', name: 'Clínica', x0: 294, y0: 191, x1: 299, y1: 195, door: 296, mat: 'barro' },
];

// praça da Cisterna (terra batida)
export const PLAZA = { x: 298, y: 178, r: 15 };
// pátio de concreto do Posto 7
export const YARD = { x0: 147, y0: 131, x1: 166, y1: 146 };

// zonas de rocha: faixa oeste (onde fica a mina) e a mesa do mirante
export const MESA = { x: 228, y: 84, r: 7 };
export function rockAt(tx, ty, n) {
  // faixa oeste
  const edge = 24 + n * 12 + Math.sin(ty * .09) * 4;
  if (tx < edge) return true;
  // mesa do mirante
  const d = Math.hypot(tx - MESA.x, (ty - MESA.y) * 1.2);
  if (d < MESA.r + n * 3) return true;
  // afloramentos soltos
  return false;
}

// lugares com nome (aparecem ao chegar e no mapa de papel)
export const PLACES = [
  { id: 'galeria', name: 'Galeria do Sal', sub: 'Onde as Correntes prendem quem cava', x: 14, y: 26, r: 6, mina: 1 },
  { id: 'salao', name: 'Salão dos Guardas', sub: 'Fogo, mesa e porrete', x: 30.5, y: 47, r: 5, mina: 1 },
  { id: 'tunelVelho', name: 'Túnel Velho', sub: 'Ninguém passa por aqui há anos', x: 10, y: 46, r: 4, mina: 1 },
  { id: 'deposito', name: 'Depósito', sub: 'Caixas, trapos e ferramentas', x: 36, y: 25.5, r: 2.5, mina: 1 },
  { id: 'mina', name: 'Mina das Correntes', sub: 'De onde você fugiu', x: 34, y: 64, r: 9 },
  { id: 'posto7', name: 'Posto 7', sub: 'À beira da estrada velha', x: 156, y: 139, r: 18 },
  { id: 'cisterna', name: 'Cisterna', sub: 'A cidade do poço', x: 298, y: 178, r: 22 },
  { id: 'mirante', name: 'Mirante da Caixa-d\'Água', sub: 'Dá para ver longe lá de cima', x: 228, y: 84, r: 10 },
  { id: 'barreira', name: 'Barreira da Ferrugem', sub: 'A estrada para o leste está fechada', x: 368, y: Math.round(roadAt(368)), r: 12 },
];
// regiões grandes (o título aparece ao entrar)
export function regionAt(tx, ty) {
  if (mineTile(Math.floor(tx), Math.floor(ty)) > 0) return { id: 'minaDentro', name: 'Mina das Correntes', sub: 'Galerias de sal, debaixo da encosta' };
  if (tx < 30) return { id: 'rochas', name: 'Encosta da Mina', sub: 'Pedra, sal e correntes' };
  if (ty > 205) return { id: 'dunas', name: 'Dunas do Sul', sub: 'Areia que anda com o vento' };
  return { id: 'planicie', name: 'Planície de Sal', sub: 'Branca até onde a vista alcança' };
}

// os três gigantes: posição muito além da borda do mapa (em tiles), para apontar a direção certa
export const GIANTS = [
  { id: 'arca', name: 'A Arca', x: 700, y: -260 },
  { id: 'ferrugem', name: 'A Ferrugem', x: 820, y: 170 },
  { id: 'torre', name: 'A Torre', x: 150, y: 760 },
];

// barreira da Ferrugem fecha a estrada no leste
export const BARRIER_X = 370;
