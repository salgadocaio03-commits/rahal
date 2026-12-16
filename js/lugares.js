// Rahal: onde fica cada coisa no mapa da Fase 1 (dados puros, sem DOM; o trabalhador do chão também lê).
// Coordenadas em tiles (32 px). O mapa tem 384 x 288 tiles.
import { TS } from './core.js?v=0.1.0';

// começo: logo fora da fresta da mina (a fuga de dentro da mina entra na etapa 3)
export const START = { x: 41.5 * TS, y: 67 * TS };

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
  { id: 'mina', name: 'Mina das Correntes', sub: 'De onde você fugiu', x: 34, y: 60, r: 14 },
  { id: 'posto7', name: 'Posto 7', sub: 'À beira da estrada velha', x: 156, y: 139, r: 18 },
  { id: 'cisterna', name: 'Cisterna', sub: 'A cidade do poço', x: 298, y: 178, r: 22 },
  { id: 'mirante', name: 'Mirante da Caixa-d\'Água', sub: 'Dá para ver longe lá de cima', x: 228, y: 84, r: 10 },
  { id: 'barreira', name: 'Barreira da Ferrugem', sub: 'A estrada para o leste está fechada', x: 368, y: Math.round(roadAt(368)), r: 12 },
];
// regiões grandes (o título aparece ao entrar)
export function regionAt(tx, ty) {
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
