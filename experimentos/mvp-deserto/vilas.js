// Rahal, mini jogo: por dentro das casas das terras longe (26/12/2026). Ficam numa caixa só delas (VILAS), ao lado da caixa da mina.
// Casa nova: uma linha em CASAS_VILAS (sala a mais de 1700 px da vizinha na horizontal e 1100 na vertical) e a mobília embaixo.
import { LUGARES_NOVOS as N } from './terras.js?v=83';

import { SALA_BAR, SALA_ABILIO, PORTA_BAR, PORTA_ABILIO } from './vilapedra.js?v=83';

import { CASAS_VIVAS, mobiliaViva } from './salas.js?v=83';
import { VELHA_CASA } from './cobre.js?v=83';
export const VILAS = { box: [51600, 130400, 96800, 137200] };
export const nasVilas = (x, y) => x > VILAS.box[0] && x < VILAS.box[2] && y > VILAS.box[1] && y < VILAS.box[3];
export const CASAS_VILAS = [
  { id: 'pedraA', nome: 'a casa fresca', vila: true, rocha: true, sala: [52400, 131000, 700, 420], porta: { x: N.vilapedra.x - 477, y: N.vilapedra.y - 146 } },
  { id: 'barP', nome: 'o bar da Nhá Firma', vila: true, rocha: true, sala: SALA_BAR, porta: PORTA_BAR },
  { id: 'abilioP', nome: 'a casa do Seu Abílio', vila: true, rocha: true, sala: SALA_ABILIO, porta: PORTA_ABILIO },
  VELHA_CASA,   // a cidade velha, em cima do paredão (cobre.js)
  { id: 'zincoA', nome: 'o barraco alugado', vila: true, sala: [54400, 131000, 640, 400], porta: { x: N.debaixo.x + 368, y: N.debaixo.y - 112 } },
  ...CASAS_VIVAS,   // as cinco regiões vivas (salas.js)
];
export function mobiliaVila(C, poe, luz, vela = () => {}, coisas = []) {
  if (C.viva) return mobiliaViva(C, poe, luz, vela, coisas);
  const [x, y, w, h] = C.sala;
  luz(x + 34, y); luz(x + w - 34, y);
  if (C.id === 'barP') {   // o balcão da Nhá Firma, as prateleiras do que ela tem e quatro mesas (os irmãos em pontas opostas)
    poe('balcao_bar', x + 330, y + 170, { caixas: [[-320, -40, 640, 44]] }); vela(x + 560, y + 170); vela(x + 110, y + 170);
    poe('estante_pedra', x + 200, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja: 'firma', n: 0, de: 2 } }); poe('estante_pedra', x + 460, y + 8, { caixas: [[-110, -20, 220, 26]], expoe: { loja: 'firma', n: 1, de: 2 } });
    for (const [dx, dy] of [[w - 150, 150], [w - 170, 430], [180, 420], [480, 470]]) { poe('mesa_bar', x + dx, y + dy); vela(x + dx + 2, y + dy, 1); }
    poe('barril', x + w - 40, y + 230); poe('barril', x + w - 40, y + 280); poe('jarro', x + 40, y + h - 40); poe('caixote', x + 90, y + h - 24);
  }
  if (C.id === 'abilioP') {   // a mesa das contas, o livro e o cofre da vila
    poe('tapete', x + w / 2, y + 300, { chao: true }); poe('mesa_casa', x + 430, y + 190, { caixas: [[-65, -40, 130, 44]], usa: 'livroP', alcance: 95 }); vela(x + 470, y + 190, 1);
    poe('bau_casa', x + 610, y + 70, { caixas: [[-55, -40, 110, 44]], usa: 'cofreP', alcance: 115 }); poe('prateleira', x + 300, y + 16, { caixas: [[-76, -20, 152, 24]] });
    poe('cama', x + 150, y + 140, { caixas: [[-135, -112, 270, 116]] }); poe('jarro', x + 44, y + h - 34);
  }
  if (C.id === 'pedraA' || C.id === 'zincoA') {
    poe('tapete', x + w / 2, y + 290, { chao: true });
    poe('cama', x + 150, y + 140, { caixas: [[-135, -112, 270, 116]], usa: 'camaR', casa: C.id, alcance: 170 });
    poe('bau_casa', x + 350, y + 70, { caixas: [[-55, -40, 110, 44]], usa: 'bauR', casa: C.id, alcance: 120 });
    poe('prateleira', x + w - 130, y + 16, { caixas: [[-76, -20, 152, 24]] }); poe('mesa_casa', x + w - 100, y + h - 70, { caixas: [[-65, -40, 130, 44]] });
    poe(C.rocha ? 'jarro' : 'barril', x + 44, y + h - 34);
  }
}
