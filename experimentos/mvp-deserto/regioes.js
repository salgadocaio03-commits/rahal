// Rahal, mini teste: as regiões do mapa maior (v56). Onde ficam, a cor do chão e o que cada uma espalha pelo caminho.
// Cada região é uma mancha oval de beira torta: x, y é o meio; rx, ry o tamanho. t = seis tons do chão, do escuro ao claro.
const cor = s => s.split(' ').map(h => [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)));
// v73: as regiões se afastaram. PLANTA é onde cada uma ficava no mapa de antes (100000 × 68000); `para` é onde o meio dela está agora.
// O que foi escrito ou sorteado com as medidas antigas passa por leva(): vai inteiro, com a região dele, sem mudar nada por dentro.
export const PLANTA = [
  { id: 'cinzas', nome: 'As Cinzas', x: 80000, y: 12000, rx: 15500, ry: 9500, para: [170000, 20000], t: cor('4a4240 6e6460 857a74 968a82 a4988e b4a89c') },
  { id: 'canions', nome: 'Cânions Vermelhos', x: 48500, y: 32500, rx: 13500, ry: 8000, para: [46000, 50000], t: cor('6e2e1c 94442a ac5836 ba6640 c6744a d2865a') },
  { id: 'tempestade', nome: 'A Tempestade', x: 86500, y: 38500, rx: 11500, ry: 10000, para: [172000, 56000], t: cor('5a4650 7e6460 98796a a88872 b6977e c6aa90') },
  { id: 'baia', nome: 'Baía Seca', x: 37500, y: 56500, rx: 15500, ry: 9000, para: [54000, 88000], t: cor('7a6a52 9c8a6c b8a684 c4b392 d0c0a0 dccfb2') },
  { id: 'verde', nome: 'O Verde', x: 9500, y: 49500, rx: 8800, ry: 9500, para: [10500, 80000], t: cor('2e4a2a 48683a 5c7e42 6a8c48 7a9a50 8eaa5c') },
  { id: 'dunas', nome: 'Mar de Dunas', x: 76000, y: 58500, rx: 21000, ry: 9500, para: [164000, 98000], t: cor('9a6236 c08448 d29a58 deaa66 eabb78 f4cd90') },
];
export const REGIOES = PLANTA.map(({ para, ...r }) => ({ ...r, x: para[0], y: para[1] }));
export const VAZIO = { id: 'vazio', nome: 'O Vazio', x: 107000, y: 52000, rx: 43000, ry: 31000 };   // o grande deserto do meio: não muda o chão, só o que ele cobra
export const DESCE_MAIS = 60000;   // os túneis e o lado de dentro das casas desceram junto com a beira de baixo do mapa
const beira = (r, x, y) => { const d = Math.hypot(x - r.x, y - r.y), k = Math.hypot((x - r.x) / r.rx, (y - r.y) / r.ry); return k < 1e-6 ? -r.ry : d * (1 - 1 / k); };
const cx = (x, y, w, h) => Math.hypot(Math.max(0, x - w), Math.max(0, y - h));   // o canto do começo e o Sal Branco, que não saem do lugar
// quanto um ponto do mapa de antes andou: [dx, dy]
export function desloca(x, y) {
  if (y > 70000) return [0, DESCE_MAIS];
  let m = Math.min(cx(x, y, 40000, 28000), cx(x, y, 57800, 21000)), r = null; if (m <= 0) return [0, 0];
  for (const p of PLANTA) { const d = beira(p, x, y); if (d < m) { m = d; r = p; } }
  return r ? [r.para[0] - r.x, r.para[1] - r.y] : [0, 0];
}
export const leva = (x, y, ...r) => { const [a, b] = desloca(x, y); return [x + a, y + b, ...r]; };
export const REG = Object.fromEntries(REGIOES.map(r => [r.id, r]));
const dentro = (r, x, y, k) => ((x - r.x) / (r.rx * k)) ** 2 + ((y - r.y) / (r.ry * k)) ** 2 < 1;
export const naPlanta = (id, x, y, k = 1) => dentro(PLANTA.find(r => r.id === id), x, y, k);
export const plantaEm = (x, y, k = 1) => PLANTA.find(r => dentro(r, x, y, k)) || null;
export const naRegiao = (id, x, y, k = 1) => dentro(REG[id], x, y, k);
export const regiaoEm = (x, y, k = 1) => REGIOES.find(r => dentro(r, x, y, k)) || null;
