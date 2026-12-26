// Rahal, mini MVP: v65, por dentro do Farol Tombado e da Mina Funda: onde se pisa, o que tem em cada lugar e o chão pintado.
// Ficam numa caixa só deles (FUNDO), ao lado da caixa dos túneis, longe de tudo: a câmera não sai dela. O que acontece lá é em salnorte.js.
import { LUGARES_NOVOS as N } from './terras.js?v=83';

import { COBRE_CASA, mobiliaCobre } from './cobre.js?v=83';
export const FUNDO = { box: [41000, 130400, 50300, 137200] };
export const noFundo = (x, y) => x > FUNDO.box[0] && x < FUNDO.box[2] && y > FUNDO.box[1] && y < FUNDO.box[3];
export const PE_FAROL = [42200, 131100];   // o ponto do chão que serve de medida para tudo o que está dentro do farol
const F = PE_FAROL, boca = { x: N.minafunda.x, y: N.minafunda.y + 36 };
export const FRESTA = { x: N.minafunda.x + 640, y: N.minafunda.y + 430 };   // a outra saída, do lado de fora: uma rachadura na crosta de sal
// salas: os pedaços de chão de cada andar (cada corredor entra um pouco nas salas que liga); entra: onde você aparece ao chegar de fora
export const CASAS_FUNDO = [
  { id: 'farolD', nome: 'o farol tombado', fundo: true, sala: [F[0] - 540, F[1] - 90, 1080, 235], porta: { x: N.farol.x - 222, y: N.farol.y + 62 }, entra: [F[0] - 400, F[1] + 120], sai: [F[0] - 400, F[1] + 160] },
  { id: 'mina1', nome: 'a mina, primeiro andar', fundo: true, mina: 1, sala: [44000, 131000, 1500, 300], porta: boca, entra: [44170, 131130],
    salas: [[44000, 131000, 1500, 300], [44780, 131270, 240, 480], [44250, 131720, 1250, 320]] },
  { id: 'mina2', nome: 'a mina, segundo andar', fundo: true, mina: 2, sala: [47000, 131100, 900, 330], porta: boca, entra: [47170, 131230],
    salas: [[47000, 131100, 900, 330], [47870, 131200, 560, 150], [48400, 131060, 760, 1240], [47050, 131960, 1380, 380]] },
  { id: 'mina3', nome: 'a mina, terceiro andar', fundo: true, mina: 3, sala: [44000, 134200, 1700, 400], porta: boca, entra: [44170, 134330],
    salas: [[44000, 134200, 1700, 400], [45000, 134570, 170, 460], [44400, 135000, 1150, 380]] },
  COBRE_CASA,   // a mina de cobre dos Cânions (cobre.js)
];
// as paredes de cavar: andar, minério, onde, e se é a parede grande de sal rosa. A ordem não muda: o save guarda a carga por ela
export const PAREDES = [
  [1, 'sal', 44900, 131060], [1, 'sal', 45300, 131780], [2, 'sal', 48900, 131110],
  [2, 'salRosa', 47380, 132010], [3, 'salRosa', 44640, 134232, true], [3, 'salRosa', 45330, 134232, true], [3, 'salRosa', 45250, 135032, true],
];
export const PRESO = [44660, 135170];
// os recados que ficaram: [andar, x, y, qual]
const RECADOS = [[44420, 131030, 'turnos'], [44900, 131750, 'ferramentas'], [45440, 131120, 'sino'], [47620, 131130, 'devagar'], [48480, 131330, 'botas'], [47820, 131990, 'conta'], [44980, 134232, 'riscos'], [45600, 134420, 'marmita']];

export function mobiliaFundo(C, poe, coisas) {
  if (C.id === 'cobreM') return mobiliaCobre(C, poe, coisas);
  const ponto = (usa, x, y, alcance = 100, ex = {}) => coisas.push({ tipo: 'ponto', x, y, usa, alcance, ...ex });
  if (C.id === 'farolD') {
    const [x, y] = F;
    poe('farol_dentro', x, y, { chao: true, vao: 640 });
    ponto('sair', x - 400, y + 160, 95, { casa: 'farolD' });
    // o que barra o caminho já está no desenho: aqui só vão as caixas
    coisas.push({ tipo: 'peca', nome: 'farolCaixas', x, y, oculto: true, vao: 560, caixas: [[0, -112, 120, 50], [122, -112, 56, 40], [285, -107, 55, 45], [-545, -95, 28, 245]] });
    for (const luz of [false, true]) poe(luz ? 'lamparina_acesa' : 'lamparina_farol', x + 468, y + 20, { caixas: [[-46, -26, 92, 38]], usa: 'lampF', alcance: 150, acesa: luz, oculto: luz, vai: true });
    ponto('camaF', x + 60, y - 40, 90); ponto('livroF', x + 150, y - 50, 70); ponto('latasF', x + 312, y - 40, 80); ponto('mapaF', x + 215, y - 70, 60);
    return;
  }
  const n = C.mina, [ex, ey] = C.entra;
  poe('escada_sobe', ex, ey - 60, { caixas: [[-34, -14, 68, 20]], usa: 'sobeM', alcance: 120, de: n });
  if (n === 1) {
    poe('escada_mina', 45250, 131960, { caixas: [[-92, -52, 184, 74]], usa: 'desceM', alcance: 165, de: n });
    poe('escora', 44560, 131190, { caixas: [[-118, -14, 34, 22], [88, -14, 34, 22]] }); poe('escora', 44900, 131500, { caixas: [[-118, -14, 34, 22], [88, -14, 34, 22]] });
    poe('vagonete_sal', 45160, 131210, { caixas: [[-96, -44, 192, 62]] });
    poe('caixote', 44420, 131800, { usa: 'latasM', alcance: 95 }); poe('barril', 44480, 131790); poe('monte_sal', 44080, 131240); poe('monte_sal', 45420, 131240); poe('caixa_ferramentas', 44850, 131800);
  } else if (n === 2) {
    poe('escada_mina', 47250, 132210, { caixas: [[-92, -52, 184, 74]], usa: 'desceM', alcance: 165, de: n });
    poe('escora', 47700, 131260, { caixas: [[-118, -14, 34, 22], [88, -14, 34, 22]] }); poe('escora', 48760, 131560, { caixas: [[-118, -14, 34, 22], [88, -14, 34, 22]] }); poe('escora', 47980, 132190, { caixas: [[-118, -14, 34, 22], [88, -14, 34, 22]] });
    poe('monte_sal', 49080, 132220); poe('monte_sal', 47450, 131380); poe('barricada', 49000, 131900, { caixas: [[-92, -26, 176, 40]] });
  } else {
    poe('escora', 44900, 134400, { caixas: [[-118, -14, 34, 22], [88, -14, 34, 22]] }); poe('vagonete_sal', 45520, 134520, { caixas: [[-96, -44, 192, 62]] });
    poe('esteira', PRESO[0] - 110, PRESO[1] + 20); poe('caixote', PRESO[0] - 190, PRESO[1] - 60);
    poe('pedra_grande', ex, ey - 24, { usa: 'entulhoM', alcance: 130, oculto: true, vai: true, entulho: true });
    ponto('frestaM', 45500, 135010, 95);
  }
  PAREDES.forEach(([m, min, x, y, grande], i) => { if (m === n) poe(grande ? 'parede_rosa' : min === 'sal' ? 'laje_sal' : 'laje_rosa', x, y, { usa: 'veio', min, funda: i, carga: 3, alcance: grande ? 150 : 110, ...(grande ? { caixas: [[-200, -60, 400, 62]] } : {}) }); });
  for (const [x, y, qual] of RECADOS) if (C.salas.some(([a, b, w, h]) => x >= a && x <= a + w && y >= b && y <= b + h)) ponto('recadoM', x, y, 80, { qual });
}

// ---------- o chão ----------
const hash = (a, b) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
const COR = {   // parede (3 tons), chão, 3 manchas do chão: do sal cinzento de cima ao rosa do fundo
  1: [['#8a7f76', '#9c9188', '#70665f'], '#a2988c', ['#958b80', '#b2a89c', '#877d72']],
  2: [['#6e625e', '#7e706c', '#564c4a'], '#8a7d76', ['#7d7069', '#9a8d86', '#6e635d']],
  4: [['#7a4a38', '#8f5a44', '#5e3629'], '#94644c', ['#855641', '#a5735a', '#744a38']],   // a de cobre, vermelha
  3: [['#7a4c50', '#945c60', '#5a383e'], '#8a6466', ['#7a5659', '#a07478', '#684a4e']],
};
export function pintaFundo(g, x0, y0, CH) {
  g.fillStyle = '#0c0907'; g.fillRect(x0, y0, CH, CH);
  for (let k = 0; k < 160; k++) { g.fillStyle = k % 2 ? '#17110e' : '#080605'; g.fillRect(Math.round(x0 + hash(k, x0 + 3) * CH), Math.round(y0 + hash(y0 + 5, k) * CH), 3 + (k % 4), 2); }
  for (const C of CASAS_FUNDO) {
    if (!C.mina && !C.cor) continue; const [P, chao, M] = COR[C.mina || C.cor], alto = 104, l = C.salas.map(([x, y, w, h]) => [x - 18, y - 24, w + 36, h + 44]).filter(([x, y, w, h]) => x < x0 + CH + 20 && x + w > x0 - 20 && y - alto < y0 + CH + 20 && y + h > y0 - 20);
    for (const [x, y, w] of l) for (let vx = x; vx < x + w; vx += 16) for (let k = 0; k < 7; k++) { const r = hash(vx >> 4, k + y); g.fillStyle = P[(r * 3) | 0]; const t = y - alto + k * 16 - (k ? 0 : Math.round(r * 14)); g.fillRect(vx, t, 16, 18 + (k ? 0 : 14)); if (r > 0.8) { g.fillStyle = C.mina === 3 ? '#d89a98' : '#cfc6ba'; g.fillRect(vx + 4, t + 6, 5, 3); } }
    for (const [x, y, w, h] of l) { g.fillStyle = '#1a1411'; g.fillRect(x - 4, y + h, w + 8, 8); g.fillStyle = chao; g.fillRect(x, y, w, h); }
    for (const [x, y, w, h] of l) {
      const a = Math.floor(Math.max(x, x0 - 30) / 26), b = Math.min(x + w, x0 + CH), c = Math.floor(Math.max(y, y0 - 20) / 15), d = Math.min(y + h, y0 + CH);
      for (let j = c; j * 15 < d; j++) for (let i = a; i * 26 < b; i++) { const r = hash(i, j); if (r > 0.62) continue; const qx = i * 26 + ((r * 90) | 0) % 14, qy = j * 15 + ((r * 700) | 0) % 9, L = 8 + ((r * 400) | 0) % 16; if (qx < x || qy < y || qx + L > x + w || qy + 4 > y + h) continue; g.fillStyle = M[((r * 997) | 0) % 3]; g.fillRect(qx, qy, L, 3); }
    }
    if (C.mina === 3) for (let k = 0; k < 22; k++) {   // a rachadura na parede, por onde entra um fio de dia
      const L = Math.round(26 * Math.sin((k + 2) / 24 * 3.14)) + 2, vx = 45500 + Math.round((hash(k >> 1, 9) - 0.5) * 10), vy = 134890 + k * 4; g.fillStyle = '#140c0e'; g.fillRect(vx - (L >> 1) - 3, vy, L + 6, 4); if (k > 3) { g.fillStyle = k > 12 ? '#c8d8e4' : '#7c8c9c'; g.fillRect(vx - (L >> 2), vy, L >> 1, 4); }
    }
    for (const [x, y, w] of l) { g.fillStyle = 'rgba(0,0,0,.3)'; for (let vx = x; vx < x + w; vx += 16) if (!l.some(([a, b, c, d]) => b < y && b + d > y && vx + 8 > a && vx + 8 < a + c)) g.fillRect(vx, y, 16, 14); }
  }
}
