// Rahal: desenhos dos itens. Cada item tem um ícone do tamanho dele na grade (16 px por casa, a tela aumenta 3x)
// e vira também o desenho do item caído no chão (SPR['it_' + id]), quando não tem um desenho próprio.
import { crisp, WOOD, METAL, RUST, CLOTH, BONE, MUD, sh } from './core.js?v=0.4.0';
import { ITEMS } from './itens.js?v=0.4.0';
import { SPR } from './sprites.js?v=0.4.0';

export const ICON = {};      // id -> canvas
export const ICON_URL = {};  // id -> dataURL (para o HTML da mochila)
const LEATHER = ['#3a2416', '#5a3a22', '#7a5232', '#9a6e44', '#b88a58'];
const CANVAS = ['#4e4a36', '#6a6a4e', '#82825e', '#a0a07a', '#c0bc98'];
const BREAD = ['#6a4a24', '#9a6e38', '#c09450', '#ddb874'];

const D = {
  porrete: g => { g.fillStyle = WOOD[1]; g.fillRect(6, 22, 4, 24); g.fillStyle = WOOD[3]; g.fillRect(6, 22, 1, 24); g.fillStyle = WOOD[2]; g.fillRect(3, 3, 10, 21); g.fillStyle = WOOD[3]; g.fillRect(4, 4, 2, 18); g.fillStyle = METAL[4]; for (const [x, y] of [[2, 6], [13, 9], [2, 13], [13, 16], [2, 20]]) g.fillRect(x, y, 2, 2); },
  picareta: g => { g.fillStyle = WOOD[1]; g.fillRect(7, 8, 3, 38); g.fillStyle = WOOD[3]; g.fillRect(7, 8, 1, 38); g.fillStyle = METAL[2]; g.beginPath(); g.moveTo(1, 9); g.quadraticCurveTo(8, 1, 15, 9); g.lineTo(15, 12); g.quadraticCurveTo(8, 5, 1, 12); g.fill(); g.fillStyle = METAL[4]; g.fillRect(4, 6, 8, 1); },
  faca: g => { g.fillStyle = WOOD[1]; g.fillRect(6, 20, 4, 10); g.fillStyle = WOOD[3]; g.fillRect(6, 20, 1, 10); g.fillStyle = METAL[1]; g.fillRect(4, 18, 8, 2); g.fillStyle = METAL[3]; g.beginPath(); g.moveTo(5, 18); g.lineTo(5, 6); g.lineTo(9, 1); g.lineTo(11, 18); g.fill(); g.fillStyle = METAL[5]; g.fillRect(6, 5, 1, 12); },
  cantil: g => { g.fillStyle = METAL[2]; g.fillRect(6, 1, 4, 4); g.fillStyle = LEATHER[2]; g.beginPath(); g.ellipse(8, 18, 6.5, 11, 0, 0, 6.283); g.fill(); g.fillStyle = LEATHER[3]; g.beginPath(); g.ellipse(6, 15, 2.5, 6, 0, 0, 6.283); g.fill(); g.fillStyle = LEATHER[1]; g.fillRect(2, 18, 12, 2); },
  pao: g => { g.fillStyle = BREAD[1]; g.beginPath(); g.ellipse(8, 9, 7, 5, 0, 0, 6.283); g.fill(); g.fillStyle = BREAD[2]; g.beginPath(); g.ellipse(7, 8, 5, 3, 0, 0, 6.283); g.fill(); g.fillStyle = BREAD[0]; g.fillRect(5, 7, 1, 3); g.fillRect(8, 6, 1, 3); g.fillRect(11, 7, 1, 3); g.fillStyle = '#f0ece0'; g.fillRect(6, 6, 1, 1); g.fillRect(10, 9, 1, 1); },
  carne: g => { g.fillStyle = '#5a1e14'; g.beginPath(); g.moveTo(2, 4); g.lineTo(13, 2); g.lineTo(14, 12); g.lineTo(3, 14); g.fill(); g.fillStyle = '#8a3424'; g.fillRect(4, 5, 8, 2); g.fillRect(4, 9, 7, 2); g.fillStyle = BONE[3]; g.fillRect(5, 7, 6, 1); },
  tamaras: g => { g.fillStyle = MUD[1]; for (const [x, y] of [[5, 6], [10, 5], [7, 10], [11, 10], [4, 11]]) { g.beginPath(); g.ellipse(x, y, 3, 2.2, .4, 0, 6.283); g.fill(); } g.fillStyle = MUD[3]; for (const [x, y] of [[4, 5], [9, 4], [6, 9]]) g.fillRect(x, y, 1, 1); },
  trapos: g => { g.fillStyle = '#a89c80'; g.fillRect(2, 4, 12, 9); g.fillStyle = '#c4b898'; g.fillRect(3, 4, 10, 3); g.fillStyle = '#8a7e64'; g.fillRect(2, 10, 12, 1); g.fillRect(5, 13, 2, 2); g.fillRect(10, 13, 3, 1); },
  bandagem: g => { g.fillStyle = '#e8e2d0'; g.beginPath(); g.ellipse(8, 8, 6.5, 6.5, 0, 0, 6.283); g.fill(); g.fillStyle = '#c8c0a8'; g.beginPath(); g.ellipse(8, 8, 3, 3, 0, 0, 6.283); g.fill(); g.fillStyle = '#b02a20'; g.fillRect(7, 1, 2, 4); g.fillRect(5, 2, 6, 2); },
  tala: g => { g.fillStyle = WOOD[2]; g.fillRect(3, 1, 4, 30); g.fillRect(9, 1, 4, 30); g.fillStyle = WOOD[4]; g.fillRect(3, 1, 1, 30); g.fillRect(9, 1, 1, 30); g.fillStyle = '#e8e2d0'; g.fillRect(2, 7, 12, 3); g.fillRect(2, 21, 12, 3); },
  radio: g => { g.fillStyle = METAL[1]; g.fillRect(1, 4, 14, 11); g.fillStyle = METAL[3]; g.fillRect(2, 5, 12, 2); g.fillStyle = RUST[2]; g.fillRect(2, 8, 6, 5); g.fillStyle = METAL[0]; for (let y = 9; y < 13; y += 2) g.fillRect(3, y, 4, 1); g.fillStyle = '#e8c070'; g.fillRect(10, 9, 3, 2); g.fillStyle = METAL[4]; g.fillRect(12, 0, 1, 4); },
  lenco: g => { g.fillStyle = CLOTH[3]; g.beginPath(); g.moveTo(1, 4); g.lineTo(15, 4); g.lineTo(8, 14); g.fill(); g.fillStyle = sh(CLOTH[3], .25); g.fillRect(2, 4, 12, 2); g.fillStyle = CLOTH[6]; g.fillRect(5, 7, 1, 1); g.fillRect(9, 7, 1, 1); g.fillRect(7, 10, 1, 1); },
  chapeu: g => { g.fillStyle = LEATHER[1]; g.beginPath(); g.ellipse(16, 11, 15, 4, 0, 0, 6.283); g.fill(); g.fillStyle = LEATHER[3]; g.fillRect(9, 2, 14, 9); g.fillStyle = LEATHER[4]; g.fillRect(9, 2, 14, 2); g.fillStyle = WOOD[0]; g.fillRect(9, 8, 14, 2); },
  colete: g => { g.fillStyle = LEATHER[2]; g.beginPath(); g.moveTo(5, 2); g.lineTo(12, 6); g.lineTo(20, 6); g.lineTo(27, 2); g.lineTo(29, 28); g.lineTo(3, 28); g.fill(); g.fillStyle = LEATHER[3]; g.fillRect(6, 8, 7, 18); g.fillRect(19, 8, 7, 18); g.fillStyle = LEATHER[0]; g.fillRect(15, 7, 2, 21); g.fillStyle = METAL[4]; for (let y = 11; y < 26; y += 5) { g.fillRect(13, y, 1, 1); g.fillRect(18, y, 1, 1); } },
  calca: g => { g.fillStyle = CANVAS[2]; g.beginPath(); g.moveTo(5, 2); g.lineTo(27, 2); g.lineTo(28, 30); g.lineTo(18, 30); g.lineTo(16, 12); g.lineTo(14, 30); g.lineTo(4, 30); g.fill(); g.fillStyle = CANVAS[3]; g.fillRect(6, 4, 6, 24); g.fillStyle = CANVAS[0]; g.fillRect(5, 2, 22, 3); g.fillStyle = METAL[3]; g.fillRect(15, 3, 2, 1); },
  botas: g => { for (const x of [2, 18]) { g.fillStyle = LEATHER[1]; g.fillRect(x, 1, 8, 10); g.fillRect(x, 8, 12, 6); g.fillStyle = LEATHER[3]; g.fillRect(x + 1, 2, 3, 8); g.fillStyle = WOOD[0]; g.fillRect(x, 13, 12, 2); } },
  lona: g => { g.fillStyle = CANVAS[1]; g.fillRect(3, 6, 26, 24); g.fillStyle = CANVAS[2]; g.fillRect(5, 8, 22, 10); g.fillStyle = CANVAS[3]; g.fillRect(5, 8, 22, 2); g.fillStyle = LEATHER[1]; g.fillRect(9, 2, 3, 8); g.fillRect(20, 2, 3, 8); g.fillRect(14, 16, 4, 5); g.fillStyle = CANVAS[0]; g.fillRect(3, 21, 26, 2); },
  couro: g => { g.fillStyle = LEATHER[1]; g.fillRect(3, 6, 26, 40); g.fillStyle = LEATHER[2]; g.fillRect(5, 8, 22, 18); g.fillStyle = LEATHER[3]; g.fillRect(5, 8, 22, 2); g.fillStyle = WOOD[1]; g.fillRect(1, 4, 2, 42); g.fillRect(29, 4, 2, 42); g.fillStyle = LEATHER[0]; g.fillRect(9, 1, 3, 8); g.fillRect(20, 1, 3, 8); g.fillRect(5, 30, 22, 2); g.fillStyle = METAL[4]; g.fillRect(15, 24, 2, 3); g.fillStyle = CANVAS[2]; g.fillRect(6, 36, 20, 8); },
  cobre: g => { g.strokeStyle = RUST[4]; g.lineWidth = 1.6; for (let i = 0; i < 3; i++) { g.beginPath(); g.ellipse(8, 8, 6 - i * 1.6, 4.5 - i, .3, 0, 6.283); g.stroke(); } g.fillStyle = RUST[6]; g.fillRect(4, 5, 2, 1); },
  chapa: g => { g.fillStyle = METAL[2]; g.beginPath(); g.moveTo(1, 3); g.lineTo(30, 1); g.lineTo(31, 13); g.lineTo(2, 15); g.fill(); g.fillStyle = METAL[3]; g.fillRect(3, 4, 26, 3); g.fillStyle = RUST[3]; g.fillRect(20, 9, 6, 3); g.fillRect(5, 11, 3, 2); g.fillStyle = METAL[0]; g.fillRect(4, 5, 1, 1); g.fillRect(27, 4, 1, 1); },
  engrenagem: g => { g.fillStyle = METAL[2]; for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283; g.fillRect(8 + Math.cos(a) * 6 - 1.5, 8 + Math.sin(a) * 6 - 1.5, 3, 3); } g.beginPath(); g.ellipse(8, 8, 5, 5, 0, 0, 6.283); g.fill(); g.fillStyle = METAL[4]; g.fillRect(5, 5, 3, 1); g.fillStyle = METAL[0]; g.beginPath(); g.ellipse(8, 8, 1.8, 1.8, 0, 0, 6.283); g.fill(); },
};
const PALS = [WOOD, METAL, RUST, CLOTH, BONE, MUD, LEATHER, CANVAS, BREAD, ['#5a1e14', '#8a3424', '#a89c80', '#c4b898', '#8a7e64', '#e8e2d0', '#c8c0a8', '#b02a20', '#e8c070', sh(CLOTH[3], .25)]];

export function buildIcons() {
  for (const id in ITEMS) {
    const d = ITEMS[id], f = D[id]; if (!f) continue;
    const c = crisp(d.w * 16 - 2, d.h * 16 - 2, f, PALS);
    ICON[id] = c; ICON_URL[id] = c.toDataURL();
    // no chão: deitado, menor (metade), com o pé embaixo do desenho
    if (!SPR[id]) SPR['it_' + id] = crisp(Math.ceil(d.w * 9), Math.ceil(d.h * 9), g => { g.scale(.56, .56); f(g); }, PALS);
  }
}
// desenho de um monte de sucata (para catar)
export function mkJunk() {
  return crisp(46, 26, g => {
    g.fillStyle = RUST[1]; g.beginPath(); g.moveTo(2, 24); g.lineTo(10, 10); g.lineTo(22, 6); g.lineTo(34, 9); g.lineTo(44, 24); g.fill();
    g.fillStyle = METAL[2]; g.fillRect(8, 13, 14, 4); g.fillStyle = METAL[3]; g.fillRect(8, 13, 14, 1);
    g.fillStyle = RUST[3]; g.fillRect(24, 10, 9, 6); g.fillStyle = RUST[5]; g.fillRect(25, 11, 3, 1);
    g.fillStyle = METAL[1]; g.beginPath(); g.ellipse(34, 18, 5, 4, 0, 0, 6.283); g.fill(); g.fillStyle = METAL[4]; g.fillRect(32, 16, 2, 1);
    g.fillStyle = WOOD[2]; g.fillRect(4, 19, 16, 2); g.fillStyle = RUST[4]; g.fillRect(15, 7, 2, 7);
  }, [RUST, METAL, WOOD]);
}
