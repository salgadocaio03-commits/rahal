// v73: os mapas que se compram. De rota: risca uma estrada inteira no seu mapa, com a água do caminho. De região: diz onde fica um
// bioma, sem mostrar o que há dentro. De tesouro: um cofre cheio, bem longe. Quanto mais longe, mais caro. Sem DOM: quem desenha é jogo.js.
import { REGIOES, VAZIO, regiaoEm } from './regioes.js?v=76';
import { ESTRADAS_NOVAS, PARADAS, PEDAGIOS } from './terras.js?v=76';
import { ITENS, ICONE, ICONE_P, PRECO_LUGAR } from './itens.js?v=76';

// [as estradas de ESTRADAS_NOVAS, preço, nome, o que se lê, onde ela termina (nomes de LUGAR)]
export const ROTAS_C = {
  mapaEstCanions: [[3, 4], 65, 'Mapa: o caminho dos Cânions', 'Da Guilda até a Vila na Pedra, por dentro da rocha, e dali para a Baía.', ['guilda', 'passagem', 'vilapedra', 'arca']],
  mapaEstVerde: [[6], 70, 'Mapa: a trilha do Verde', 'Desce pelo oeste até onde a areia vira mato.', ['engolida']],
  mapaEstArca: [[1], 85, 'Mapa: a estrada da Arca', 'A estrada das caravanas, com os poços marcados. Se ele conta quem cobra passagem, depende de quem desenhou.', ['guilda', 'arca']],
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
  zuleica: ['mapaRegSal', 'mapaEstVerde', 'mapaEstCanions'], lauro: ['mapaComercio', 'mapaEstArca', 'mapaEstCanions', 'mapaRegCanions', 'mapaRegBaia', 'mapaRegVerde', 'mapaTesouro'],
  // v74: o do comércio, com o que falta e o que sobra em cada praça
  guilda: ['mapaComercio', 'mapaEstArca', 'mapaEstCanions', 'mapaEstVerde', 'mapaEstNorte', 'mapaEstSul', 'mapaRegBaia', 'mapaRegVazio', 'mapaRegCinzas'], mascate: ['mapaComercio', 'mapaRegVerde', 'mapaRegBaia', 'mapaRegCanions', 'mapaEstBeira', 'mapaTesouro'],
  ferrugem: ['mapaEstNorte', 'mapaRegCinzas'], quartel: ['mapaEstNorte', 'mapaEstMosteiro', 'mapaRegTempestade'], lua: ['mapaTesouro', 'mapaRegVazio'], jandira: ['mapaEstBeira', 'mapaRegVazio', 'mapaEstArca'],
  zinco: ['mapaTesouro', 'mapaEstSul', 'mapaRegDunas'], perolino: ['mapaTesouro', 'mapaRegDunas', 'mapaRegTempestade', 'mapaEstSul'], zaira: ['mapaRegDunas', 'mapaRegVazio', 'mapaEstSul'], parafuso: ['mapaEstMosteiro', 'mapaRegTempestade'],
};
// v74: cada um anota o que sabe. p: quem cobra passagem; b: os bichos; v: o vento. Quem não anota, não avisa.
const SABE = { guilda: 'pv', lauro: 'p', ferrugem: 'p', quartel: 'p', mascate: 'bp', jandira: 'b', zaira: 'vb', parafuso: 'v', perolino: 'v', zuleica: '', lua: '', zinco: '' };
const CONTA = { p: 'quem cobra passagem', b: 'onde andam os bichos', v: 'onde o vento é forte' };
const lista = l => (l.length > 1 ? l.slice(0, -1).join(', ') + ' e ' + l[l.length - 1] : l[0]);
// o que se lê na loja, antes de comprar: o que o vendedor anotou (e o que ele não diz)
export function anotado(it) {
  if (!ROTAS_C[it.id] || !(it.de in SABE)) return '';
  const l = [...SABE[it.de]].map(k => CONTA[k]);
  return l.length ? 'Anotado à mão: ' + lista(l) + '.' : 'Só o caminho e a água. Quem vende diz que não sabe de perigo nenhum.';
}
// as praças do mapa do comércio: a de PRECO_LUGAR e onde ela fica em LUGAR (as escondidas não estão no papel)
const PRACAS = { pontofinal: 'cidade', posto: 'onibus', cisterna: 'cisterna', vila: 'vila', guilda: 'guilda', vilapedra: 'vilapedra', arca: 'arca', debaixo: 'debaixo', porto: 'porto', forte: 'forte', forja: 'forja', queimada: 'queimada', ferrovelho: 'ferrovelho', ferrugem: 'ferrugem' };
const base = { tipo: 'mapa', w: 2, h: 2, kg: 0.1 };
for (const [id, [, val, nome, desc]] of Object.entries(ROTAS_C)) ITENS[id] = { ...base, nome, val, desc: desc + ' Leia para riscar no seu mapa.' };
for (const [id, [, val, nome]] of Object.entries(REGS_C)) ITENS[id] = { ...base, nome: 'Mapa: ' + nome, val, desc: 'Diz onde fica e até onde vai. O que tem lá dentro é por sua conta. Leia para passar para o seu mapa.' };
ITENS.mapaComercio = { ...base, nome: 'Mapa: o que falta em cada praça', val: 130, desc: 'As cidades, e ao lado de cada uma, em letra miúda, o que lá pagam bem e o que lá sai barato. Leia para copiar no seu mapa.' };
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

icone('mapaComercio', (g, q) => { for (const [x, y] of [[14, 17], [30, 15], [22, 29]]) { g.fillStyle = '#2a1c10'; g.beginPath(); g.arc(x, y, 5, 0, 7); g.fill(); g.fillStyle = '#d8a63a'; g.beginPath(); g.arc(x, y, 3.6, 0, 7); g.fill(); q('#7a5418', x - 1, y - 2, 2, 4); } q('#3a2412', 11, 24, 8, 1); q('#3a2412', 28, 22, 9, 1); q('#3a2412', 27, 25, 6, 1); q('#3a2412', 30, 32, 7, 1); });

// C: { G, R, BRANCO, REG_VISTA(o): quanto já se viu daquela mancha, 0 a 1; cofre(): põe um cofre cheio longe e devolve onde; rumo(p) }
export function criaCartas(C) {
  const { G, R } = C, Z = () => G.cart || (G.cart = { r: {}, b: {}, n: {}, c: 0 });
  const LA = id => (id === 'sal' ? C.BRANCO : id === 'vazio' ? VAZIO : REGIOES.find(r => r.id === id));
  const regiao = id => !!Z().b[id] || C.vista(LA(id)) > 0.16;   // quem já andou por lá também sabe onde fica
  const conhece = id => (ROTAS_C[id] ? !!Z().r[id] : REGS_C[id] ? regiao(REGS_C[id][0]) : id === 'mapaComercio' ? !!Z().c : id === 'mapaTesouro' ? (G.achados || []).filter(a => a.rico).length >= 3 : null);
  const tem = id => { const c = conhece(id); return c === null ? null : !c; };   // null: não é mapa daqui
  function para(loja) { const l = (VENDE[loja] || []).filter(tem), r = []; while (l.length && r.length < 2) r.push(l.splice(R() * l.length | 0, 1)[0]); return r; }
  // ler: devolve o aviso, ou '' se não mostra nada novo
  function le(id, de) {   // de: quem vendeu (o que está anotado depende dele)
    if (!tem(id)) return '';
    if (ROTAS_C[id]) {
      Z().r[id] = G.dia; const n = Z().n[id] = SABE[de] ?? '', l = [...n].map(k => CONTA[k]);
      return 'O caminho está riscado no seu mapa, com a água marcada. Na margem: "' + viagem(id).nota + '"' + (l.length ? ' E, em desenhos miúdos, ' + lista(l) + '.' : '');
    }
    if (id === 'mapaComercio') { Z().c = G.dia; return 'Cada praça do mapa ganhou uma linha: o que pagam bem, e o que sai barato.'; }
    if (REGS_C[id]) { Z().b[REGS_C[id][0]] = G.dia; return 'Agora você sabe onde ' + (/^[oa]s /.test(REGS_C[id][2]) ? 'ficam ' : 'fica ') + REGS_C[id][2] + ': ' + C.rumo(LA(REGS_C[id][0])) + '.'; }
    const a = C.cofre(); return a ? 'Um X, longe, ' + C.rumo(a) + '. Está no seu mapa.' : '';
  }
  // ---------- v74: a viagem e os perigos de cada estrada (a conta é feita uma vez por mapa) ----------
  const FEITO = {};
  const DIA = 98 * 1860, GOLES = d => d / 98 / (15 * 60) / 0.35 * 1.15;   // quanto se anda a pé num dia inteiro; quantos goles isso custa
  const HORAS = ['', 'uma hora', 'duas horas', 'três horas', 'quatro horas', 'cinco horas', 'seis horas', 'sete horas', 'oito horas', 'nove horas', 'dez horas', 'onze horas', 'meio dia'];
  const emDias = k => (k < 0.3 ? 'umas horas a pé' : k < 0.42 ? 'um terço de dia a pé' : k < 0.62 ? 'meio dia a pé' : k < 0.88 ? 'quase um dia a pé' : k < 1.2 ? 'um dia a pé' : k < 1.7 ? 'um dia e meio a pé' : k < 2.3 ? 'dois dias a pé' : 'uns ' + (k < 3.5 ? 'três' : 'quatro') + ' dias a pé');
  function viagem(id) {
    if (FEITO[id]) return FEITO[id];
    let total = 0, seco = { d: 0, pts: [] }; const pedagio = [], bichos = [], vento = [], longe = (l, x, y, d) => l.every(o => Math.hypot(o.x - x, o.y - y) > d), AG = C.aguas(), FE = C.feras();
    for (const n of ROTAS_C[id][0]) {
      const l = ESTRADAS_NOVAS[n].pts; let d = 0, de = 0, i0 = 0;
      const fecha = i => { if (d - de > seco.d) seco = { d: d - de, pts: l.slice(i0, i + 1) }; de = d; i0 = i; };
      l.forEach(([x, y], i) => {
        if (i) d += Math.hypot(x - l[i - 1][0], y - l[i - 1][1]);
        if (AG.some(a => Math.hypot(a.x - x, a.y - y) < 900 + (a.rx || 0))) fecha(i);
        const R = regiaoEm(x, y, 1); if (R && ['tempestade', 'dunas'].includes(R.id) && longe(vento, x, y, 9000)) vento.push({ x, y });
        for (const f of FE) if (Math.hypot(f.x - x, f.y - y) < 2000 && longe(bichos, f.x, f.y, 4500)) bichos.push({ x: f.x, y: f.y });
      });
      fecha(l.length - 1); total += d;
      for (const P of PEDAGIOS) if (P.e === n) pedagio.push({ x: P.x, y: P.y });
    }
    const g = GOLES(seco.d), h = Math.round(seco.d / DIA * 24), nota = emDias(total / DIA) + (h < 3 ? ', com água perto' : '. ' + (HORAS[h] || 'mais de meio dia').replace(/^./, c => c.toUpperCase()) + ' sem água no trecho riscado') + (g < 1.2 ? '' : g <= 3 ? '. Saia com o cantil cheio' : g <= 10 ? '. Um cantil não chega: leve um odre' : '. Só com barril');
    return FEITO[id] = { total, seco, goles: g, horas: h, nota: nota[0].toUpperCase() + nota.slice(1) + '.', p: pedagio, b: bichos, v: vento };
  }
  function comercio() {   // o que falta (pagam bem) e o que sobra (sai barato), do mais forte para o mais fraco
    if (!Z().c) return [];
    const nome = id => ITENS[id].nome.toLowerCase().replace(/ \(.*/, ''), l = [];
    for (const [k, onde] of Object.entries(PRACAS)) {
      const p = C.lugar(onde); if (!p) continue;
      const e = Object.entries(PRECO_LUGAR[k] || {}).filter(([id]) => ITENS[id] && !['tintaAzul', 'muda'].includes(id));
      l.push({ x: p.x, y: p.y, nome: p.nome, falta: e.filter(q => q[1] >= 1.4).sort((a, b) => b[1] - a[1]).slice(0, 3).map(q => nome(q[0])), sobra: e.filter(q => q[1] <= 0.8).sort((a, b) => a[1] - b[1]).slice(0, 2).map(q => nome(q[0])) });
    }
    return l;
  }
  // o que o mapa de papel desenha por cima do que ainda não foi visto
  const rotas = () => Object.keys(ROTAS_C).filter(id => Z().r[id]).map(id => ({ id, sabe: Z().n[id] || '', v: viagem(id), linhas: ROTAS_C[id][0].map(i => ESTRADAS_NOVAS[i].pts), agua: PARADAS.filter(([x, y]) => ROTAS_C[id][0].some(i => ESTRADAS_NOVAS[i].pts.some(p => Math.hypot(p[0] - x, p[1] - y) < 800))), fim: ROTAS_C[id][4] }));
  const regioes = () => ['sal', 'canions', 'verde', 'baia', 'cinzas', 'tempestade', 'dunas', 'vazio'].filter(regiao).map(id => ({ ...LA(id), id, nome: id === 'sal' ? 'Sal Branco' : LA(id).nome }));
  return { tem, para, le, rotas, regioes, viagem, comercio, comeca: d => { G.cart = { r: { ...(d && d.r) }, b: { ...(d && d.b) }, n: { ...(d && d.n) }, c: d && d.c || 0 }; } };
}
