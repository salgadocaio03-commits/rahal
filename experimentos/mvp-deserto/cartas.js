// v73: os mapas que se compram. De rota: risca uma estrada inteira no seu mapa, com a água do caminho. De região: diz onde fica um
// bioma, sem mostrar o que há dentro. De tesouro: um cofre cheio, bem longe. Quanto mais longe, mais caro. Sem DOM: quem desenha é jogo.js.
import { REGIOES, VAZIO } from './regioes.js?v=72';
import { ESTRADAS_NOVAS, PARADAS } from './terras.js?v=72';
import { ITENS, ICONE, ICONE_P } from './itens.js?v=72';

// [as estradas de ESTRADAS_NOVAS, preço, nome, o que se lê, onde ela termina (nomes de LUGAR)]
export const ROTAS_C = {
  mapaEstCanions: [[3, 4], 65, 'Mapa: o caminho dos Cânions', 'Da Guilda até a Vila na Pedra, por dentro da rocha, e dali para a Baía.', ['guilda', 'passagem', 'vilapedra', 'arca']],
  mapaEstVerde: [[6], 70, 'Mapa: a trilha do Verde', 'Desce pelo oeste até onde a areia vira mato.', ['engolida']],
  mapaEstArca: [[1], 85, 'Mapa: a estrada da Arca', 'A estrada das caravanas. Os poços estão marcados; quem cobra passagem, não.', ['guilda', 'arca']],
  mapaEstBeira: [[7, 9, 11], 120, 'Mapa: a beira do deserto', 'As últimas águas antes do grande vazio, dos dois lados. No meio o papel está em branco.', ['vilapedra', 'mosteiro']],
  mapaEstMosteiro: [[8], 135, 'Mapa: do Forte ao Mosteiro', 'Caminho de peregrino, da cinza até a tempestade.', ['forte', 'mosteiro']],
  mapaEstNorte: [[0], 155, 'Mapa: a estrada do norte', 'A volta por cima do deserto, até o Forte. Seis poços, um dia inteiro de estrada.', ['forte']],
  mapaEstSul: [[10], 175, 'Mapa: a volta pelo sul', 'Da Arca ao Mosteiro sem entrar no vazio. A mais longa de todas.', ['arca', 'porto', 'mosteiro']],
};
export const REGS_C = {
  mapaRegSal: ['sal', 45, 'o Sal Branco'], mapaRegCanions: ['canions', 60, 'os Cânions Vermelhos'], mapaRegVerde: ['verde', 70, 'o Verde'], mapaRegBaia: ['baia', 80, 'a Baía Seca'],
  mapaRegVazio: ['vazio', 100, 'o grande deserto'], mapaRegCinzas: ['cinzas', 140, 'as Cinzas'], mapaRegTempestade: ['tempestade', 150, 'a Tempestade'], mapaRegDunas: ['dunas', 160, 'o Mar de Dunas'],
};
// quem vende o quê (cada loja mostra só dois por dia, sorteados entre os que você ainda não tem)
const VENDE = {
  zuleica: ['mapaRegSal', 'mapaEstVerde', 'mapaEstCanions'], lauro: ['mapaEstArca', 'mapaEstCanions', 'mapaRegCanions', 'mapaRegBaia', 'mapaRegVerde', 'mapaTesouro'],
  guilda: ['mapaEstArca', 'mapaEstCanions', 'mapaEstVerde', 'mapaEstNorte', 'mapaEstSul', 'mapaRegBaia', 'mapaRegVazio', 'mapaRegCinzas'], mascate: ['mapaRegVerde', 'mapaRegBaia', 'mapaRegCanions', 'mapaEstBeira', 'mapaTesouro'],
  ferrugem: ['mapaEstNorte', 'mapaRegCinzas'], quartel: ['mapaEstNorte', 'mapaEstMosteiro', 'mapaRegTempestade'], lua: ['mapaTesouro', 'mapaRegVazio'], jandira: ['mapaEstBeira', 'mapaRegVazio', 'mapaEstArca'],
  zinco: ['mapaTesouro', 'mapaEstSul', 'mapaRegDunas'], perolino: ['mapaTesouro', 'mapaRegDunas', 'mapaRegTempestade', 'mapaEstSul'], zaira: ['mapaRegDunas', 'mapaRegVazio', 'mapaEstSul'], parafuso: ['mapaEstMosteiro', 'mapaRegTempestade'],
};
const base = { tipo: 'mapa', w: 2, h: 2, kg: 0.1 };
for (const [id, [, val, nome, desc]] of Object.entries(ROTAS_C)) ITENS[id] = { ...base, nome, val, desc: desc + ' Leia para riscar no seu mapa.' };
for (const [id, [, val, nome]] of Object.entries(REGS_C)) ITENS[id] = { ...base, nome: 'Mapa: ' + nome, val, desc: 'Diz onde fica e até onde vai. O que tem lá dentro é por sua conta. Leia para passar para o seu mapa.' };
ITENS.mapaTesouro = { ...base, nome: 'Mapa de tesouro', val: 260, desc: 'Couro velho, um X e a letra de alguém que não voltou. Fica longe. Leve uma picareta.' };

// os ícones: o mesmo papel, com o que ele mostra em cima
function icone(id, f, papel = '#e2cc96') {
  const c = document.createElement('canvas'); c.width = c.height = 48; const g = c.getContext('2d'), q = (cor, ...r) => { g.fillStyle = cor; g.fillRect(...r); };
  q('#2a1c10', 5, 8, 38, 32); q(papel, 7, 10, 34, 28); q('rgba(255,255,255,.4)', 7, 10, 34, 2); q('rgba(90,56,24,.28)', 18, 10, 1, 28); q('rgba(90,56,24,.28)', 30, 10, 1, 28); f(g, q);
  c.url = c.toDataURL(); c.novo = true; ICONE[id] = ICONE_P[id] = c;
}
for (const id in ROTAS_C) icone(id, (g, q) => { g.strokeStyle = '#8e2c20'; g.lineWidth = 2.4; g.setLineDash([4, 3]); g.beginPath(); g.moveTo(10, 33); g.bezierCurveTo(18, 14, 28, 38, 37, 15); g.stroke(); g.setLineDash([]); q('#2e6a86', 21, 23, 4, 4); q('#2a1c10', 35, 13, 5, 5); });
for (const [id, [r]] of Object.entries(REGS_C)) icone(id, g => { const R = REGIOES.find(o => o.id === r); g.fillStyle = R ? 'rgb(' + R.t[2].join(',') + ')' : r === 'sal' ? '#faf6ec' : '#dca05c'; g.strokeStyle = '#3a2412'; g.lineWidth = 2; g.beginPath(); g.ellipse(24, 24, 12, 8.5, -0.2, 0, 7); g.fill(); g.stroke(); });
icone('mapaTesouro', g => { g.strokeStyle = '#b02a18'; g.lineWidth = 4; g.lineCap = 'round'; g.beginPath(); g.moveTo(26, 18); g.lineTo(35, 28); g.moveTo(35, 18); g.lineTo(26, 28); g.stroke(); g.strokeStyle = '#3a2412'; g.lineWidth = 1.6; g.setLineDash([2, 3]); g.beginPath(); g.moveTo(11, 33); g.lineTo(23, 27); g.stroke(); }, '#c89a62');

// C: { G, R, BRANCO, REG_VISTA(o): quanto já se viu daquela mancha, 0 a 1; cofre(): põe um cofre cheio longe e devolve onde; rumo(p) }
export function criaCartas(C) {
  const { G, R } = C, Z = () => G.cart || (G.cart = { r: {}, b: {} });
  const LA = id => (id === 'sal' ? C.BRANCO : id === 'vazio' ? VAZIO : REGIOES.find(r => r.id === id));
  const regiao = id => !!Z().b[id] || C.vista(LA(id)) > 0.16;   // quem já andou por lá também sabe onde fica
  const conhece = id => (ROTAS_C[id] ? !!Z().r[id] : REGS_C[id] ? regiao(REGS_C[id][0]) : id === 'mapaTesouro' ? (G.achados || []).filter(a => a.rico).length >= 3 : null);
  const tem = id => { const c = conhece(id); return c === null ? null : !c; };   // null: não é mapa daqui
  function para(loja) { const l = (VENDE[loja] || []).filter(tem), r = []; while (l.length && r.length < 2) r.push(l.splice(R() * l.length | 0, 1)[0]); return r; }
  // ler: devolve o aviso, ou '' se não mostra nada novo
  function le(id) {
    if (!tem(id)) return '';
    if (ROTAS_C[id]) { Z().r[id] = G.dia; return 'O caminho está riscado no seu mapa, com a água marcada.'; }
    if (REGS_C[id]) { Z().b[REGS_C[id][0]] = G.dia; return 'Agora você sabe onde ' + (/^[oa]s /.test(REGS_C[id][2]) ? 'ficam ' : 'fica ') + REGS_C[id][2] + ': ' + C.rumo(LA(REGS_C[id][0])) + '.'; }
    const a = C.cofre(); return a ? 'Um X, longe, ' + C.rumo(a) + '. Está no seu mapa.' : '';
  }
  // o que o mapa de papel desenha por cima do que ainda não foi visto
  const rotas = () => Object.keys(ROTAS_C).filter(id => Z().r[id]).map(id => ({ id, linhas: ROTAS_C[id][0].map(i => ESTRADAS_NOVAS[i].pts), agua: PARADAS.filter(([x, y]) => ROTAS_C[id][0].some(i => ESTRADAS_NOVAS[i].pts.some(p => Math.hypot(p[0] - x, p[1] - y) < 800))), fim: ROTAS_C[id][4] }));
  const regioes = () => ['sal', 'canions', 'verde', 'baia', 'cinzas', 'tempestade', 'dunas', 'vazio'].filter(regiao).map(id => ({ ...LA(id), id, nome: id === 'sal' ? 'Sal Branco' : LA(id).nome }));
  return { tem, para, le, rotas, regioes, comeca: d => { G.cart = { r: { ...(d && d.r) }, b: { ...(d && d.b) } }; } };
}
