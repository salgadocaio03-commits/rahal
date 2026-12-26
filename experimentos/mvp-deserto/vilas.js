// Rahal, mini jogo: por dentro das casas das terras longe (26/12/2026). Ficam numa caixa só delas (VILAS), ao lado da caixa da mina.
// Casa nova: uma linha em CASAS_VILAS (sala a mais de 1700 px da vizinha na horizontal e 1100 na vertical) e a mobília embaixo.
import { LUGARES_NOVOS as N } from './terras.js?v=82';

export const VILAS = { box: [51600, 130400, 64800, 137200] };
export const nasVilas = (x, y) => x > VILAS.box[0] && x < VILAS.box[2] && y > VILAS.box[1] && y < VILAS.box[3];
export const CASAS_VILAS = [
  { id: 'pedraA', nome: 'a casa fresca', vila: true, rocha: true, sala: [52400, 131000, 700, 420], porta: { x: N.vilapedra.x - 477, y: N.vilapedra.y - 146 } },
  { id: 'zincoA', nome: 'o barraco alugado', vila: true, sala: [54400, 131000, 640, 400], porta: { x: N.debaixo.x + 368, y: N.debaixo.y - 112 } },
];
export function mobiliaVila(C, poe, luz) {
  const [x, y, w, h] = C.sala;
  luz(x + 34, y); luz(x + w - 34, y);
  if (C.id === 'pedraA' || C.id === 'zincoA') {
    poe('tapete', x + w / 2, y + 290, { chao: true });
    poe('cama', x + 150, y + 140, { caixas: [[-135, -112, 270, 116]], usa: 'camaR', casa: C.id, alcance: 170 });
    poe('bau_casa', x + 350, y + 70, { caixas: [[-55, -40, 110, 44]], usa: 'bauR', casa: C.id, alcance: 120 });
    poe('prateleira', x + w - 130, y + 16, { caixas: [[-76, -20, 152, 24]] }); poe('mesa_casa', x + w - 100, y + h - 70, { caixas: [[-65, -40, 130, 44]] });
    poe(C.rocha ? 'jarro' : 'barril', x + 44, y + h - 34);
  }
}
