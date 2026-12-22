// Rahal, mini teste: as regiões do mapa maior (v56). Onde ficam, a cor do chão e o que cada uma espalha pelo caminho.
// Cada região é uma mancha oval de beira torta: x, y é o meio; rx, ry o tamanho. t = seis tons do chão, do escuro ao claro.
const cor = s => s.split(' ').map(h => [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)));
export const REGIOES = [
  { id: 'cinzas', nome: 'As Cinzas', x: 80000, y: 12000, rx: 15500, ry: 9500, t: cor('4a4240 6e6460 857a74 968a82 a4988e b4a89c') },
  { id: 'canions', nome: 'Cânions Vermelhos', x: 48500, y: 32500, rx: 13500, ry: 8000, t: cor('6e2e1c 94442a ac5836 ba6640 c6744a d2865a') },
  { id: 'tempestade', nome: 'A Tempestade', x: 86500, y: 38500, rx: 11500, ry: 10000, t: cor('5a4650 7e6460 98796a a88872 b6977e c6aa90') },
  { id: 'baia', nome: 'Baía Seca', x: 37500, y: 56500, rx: 15500, ry: 9000, t: cor('7a6a52 9c8a6c b8a684 c4b392 d0c0a0 dccfb2') },
  { id: 'verde', nome: 'O Verde', x: 9500, y: 49500, rx: 8800, ry: 9500, t: cor('2e4a2a 48683a 5c7e42 6a8c48 7a9a50 8eaa5c') },
  { id: 'dunas', nome: 'Mar de Dunas', x: 76000, y: 58500, rx: 21000, ry: 9500, t: cor('9a6236 c08448 d29a58 deaa66 eabb78 f4cd90') },
];
export const REG = Object.fromEntries(REGIOES.map(r => [r.id, r]));
const dentro = (r, x, y, k) => ((x - r.x) / (r.rx * k)) ** 2 + ((y - r.y) / (r.ry * k)) ** 2 < 1;
export const naRegiao = (id, x, y, k = 1) => dentro(REG[id], x, y, k);
export const regiaoEm = (x, y, k = 1) => REGIOES.find(r => dentro(r, x, y, k)) || null;
