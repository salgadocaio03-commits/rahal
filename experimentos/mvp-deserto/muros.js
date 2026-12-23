// Rahal, mini teste: o lado comprido das muralhas, visto de cima (só o topo do muro aparece), pintado por código para combinar com os
// muros desenhados: barro (Ponto Final), pedra branca (Arca) e chapas (Forte da Ferrugem).
// Cada pedaço tem 52x236 e se repete de 224 em 224: o que está nas 12 primeiras linhas aparece igual nas 12 últimas, sem emenda.
const L = 52, A = 236, P = 224;
export function pintaLados(cen, IMG) {
  const faz = (nome, semente, pinta) => {
    if (cen.pecas[nome]) return;
    const c = document.createElement('canvas'); c.width = L; c.height = A; const g = c.getContext('2d');
    let k = semente; const s = () => ((k = (k * 16807) % 2147483647) / 2147483647), e = l => l[(s() * l.length) | 0];
    const r = (cor, x, y, w, h) => { g.fillStyle = cor; for (const d of [-P, 0, P]) g.fillRect(x | 0, (y | 0) + d, w | 0, h | 0); };
    const bloco = (x, y, w, h, [luz, cor, som], borda) => {   // contorno, luz em cima e à esquerda, sombra embaixo e à direita
      r(borda, x, y, w, h); r(cor, x + 1, y + 1, w - 2, h - 2); r(luz, x + 1, y + 1, w - 2, 2); r(luz, x + 1, y + 1, 1, h - 2); r(som, x + 1, y + h - 3, w - 2, 2); r(som, x + w - 3, y + 2, 2, h - 3);
    };
    pinta({ r, s, e, bloco }); IMG[nome] = c; cen.pecas[nome] = { tam: [L, A], pe: [26, 230], raio: 0 };
  };
  // de alturas sorteadas até somar o pedaço inteiro
  const fileira = (s, a, b) => { const l = []; let y = 0; while (y < P) { let h = Math.round(a + s() * (b - a)); if (P - y - h < a) h = P - y; l.push([y, h]); y += h; } return l; };

  faz('muro_lado', 77, ({ r, s, e, bloco }) => {
    const BORDA = '#3a2016', BARRO = [['#d9a068', '#c08050', '#8e5636'], ['#cf935e', '#b27448', '#824c30'], ['#c08a5a', '#a06c44', '#74452c']], PEDRA = [['#b0a088', '#94866e', '#6a5c4c'], ['#9c8c74', '#7e705c', '#584a3e']];
    r(BORDA, 1, 0, 50, P); r('#7a4a30', 2, 0, 6, P); r('#6a3c28', 44, 0, 6, P);
    for (const [y, h] of fileira(s, 26, 44)) bloco(6, y, 40, h, e(BARRO), BORDA);
    for (let i = 0; i < 90; i++) r(s() < 0.5 ? '#a86c44' : '#d8a070', 9 + s() * 33, s() * P, 1 + s() * 2, 1);
    for (const [x, y] of [[16, 34], [30, 96], [14, 150], [28, 196]]) { r('#6a3a26', x, y, 1, 9); r('#6a3a26', x + 1, y + 8, 5, 1); r('#6a3a26', x + 5, y + 9, 1, 7); }   // rachaduras
    for (const y of [70, 172]) for (let i = 0; i < 3; i++) { bloco(12 + (i % 2) * 5, y + i * 5, 12, 6, ['#c07850', '#a45c3c', '#7c402c'], '#6a3a26'); bloco(23 + (i % 2) * 5, y + i * 5, 11, 6, ['#b87048', '#98543a', '#743a28'], '#6a3a26'); }   // os tijolos que aparecem
    for (const y of [14, 70 - 26, 126, 182 + 14]) { const c = e(PEDRA); r('#5c3626', 5, y + 20, 44, 5); bloco(3, y, 46, 22, c, BORDA); for (let i = 0; i < 10; i++) r(c[2], 6 + s() * 38, y + 4 + s() * 14, 2, 1); }   // as pedras de cima
    for (let y = 6; y < P; y += 19) { bloco(0, y + s() * 5, 7, 9 + s() * 5, e(PEDRA), BORDA); bloco(45, y + s() * 5, 7, 9 + s() * 5, e(PEDRA), BORDA); }   // o pé de pedra, dos dois lados
  });
  faz('muro_lado_branco', 91, ({ r, s, e, bloco }) => {
    const BORDA = '#5a4c48', CAL = [['#fffaf0', '#ece4d6', '#c8bcaa'], ['#f8f0e2', '#e2d8c8', '#beb09e'], ['#ece2d0', '#d2c6b0', '#ac9e8a']];
    r('#3a302e', 0, 0, L, P); for (const x of [1, 41]) for (const [y, h] of fileira(s, 18, 30)) bloco(x, y, 10, h, e(CAL), '#a09488');
    for (const x of [10, 39]) { r('#8a5a1c', x, 0, 3, P); r('#e0aa3c', x, 0, 2, P); }   // os frisos de ouro
    r('#f2ebde', 13, 0, 26, P); r('#fffaf0', 13, 0, 2, P); r('#d2c6b4', 36, 0, 3, P);
    for (let i = 0; i < 110; i++) r(s() < 0.6 ? '#dcd2c2' : '#fffdf6', 15 + s() * 20, s() * P, 1 + s() * 2, 1);
    for (let y = 8; y < P; y += 56) {   // as ameias com o telhadinho azul
      r('#bcae9c', 9, y + 34, 36, 5); r(BORDA, 8, y, 36, 36); r('#fffaf0', 9, y + 1, 34, 34);
      for (let i = 0; i < 30; i++) { const m = Math.min(i, 29 - i); r('#5cacb8', 11, y + 3 + i, m + 1, 1); r('#46829e', 40 - m, y + 3 + i, m + 1, 1); if (i > 14) { r('#336a88', 11 + m + 1, y + 3 + i, 28 - 2 * m, 1); } else r('#fff8ea', 11 + m + 1, y + 3 + i, 28 - 2 * m, 1); }
    }
  });
  faz('muro_lado_ferro', 133, ({ r, s, e }) => {
    const CHAPA = [['#b05a30', '#8c3a22', '#5c2018'], ['#a85028', '#86401f', '#5a2a1a'], ['#8e9a9c', '#6c787c', '#464e54'], ['#76716e', '#54504e', '#38343a'], ['#8a6440', '#66482e', '#40301f']];
    r('#1e181c', 1, 0, 50, P);
    for (const [y, h] of fileira(s, 30, 52)) {   // chapas onduladas, uma depois da outra
      const [luz, cor, som] = e(CHAPA), x = 5 + s() * 3, w = 40 - s() * 3; r('#1e181c', x, y, w, h); r(cor, x + 1, y + 1, w - 2, h - 2);
      for (let i = 2; i < h - 2; i += 5) { r(luz, x + 1, y + i, w - 2, 1); r(som, x + 1, y + i + 3, w - 2, 1); }
      for (let i = 0; i < 5; i++) r('#a24a26', x + 3 + s() * (w - 14), y + 4 + s() * (h - 10), 4 + s() * 6, 2 + s() * 2);
    }
    for (const x of [2, 43]) { r('#1e181c', x, 0, 8, P); r('#5c595e', x + 1, 0, 3, P); r('#3c393e', x + 4, 0, 3, P); }   // os trilhos que seguram tudo
    for (let y = 18; y < P; y += 56) for (const x of [1, 41]) { r('#1e181c', x, y, 11, 14); r('#a45228', x + 1, y + 1, 9, 12); r('#c8743c', x + 1, y + 1, 9, 2); r('#5a4a48', x + 2, y + 5, 2, 3); r('#5a4a48', x + 7, y + 5, 2, 3); }
    for (let y = 0; y < P; y++) { const x = 25 + Math.round(Math.sin(y / 28 * Math.PI * 2) * 6); r('#28242a', x, y, 3, 2); r('#77737a', x, y, 1, 1); if (y % 14 === 3) { r('#28242a', x - 3, y, 9, 1); r('#9a969c', x - 3, y, 1, 1); } }   // o arame farpado no meio
    for (let y = 40; y < P; y += 56) for (const [x, d] of [[0, -1], [46, 1]]) for (let i = 0; i < 6; i++) r(i < 2 ? '#6a4c30' : '#3e2c20', d < 0 ? i : x + 5 - i, y + 5 - i, 1, 1 + i * 2);   // as estacas
  });
}
