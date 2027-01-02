// Rahal: o que a base planta e fabrica (29/12/2026, plano em docs/design/2026-12-29-tres-caminhos.md).
// Aqui moram as fichas: as sementes e o que sai delas, as peças novas da base, as receitas de cada máquina, quem trabalha nelas, e a mão que
// quem anda com você dá na hora de cavar, cortar e catar. O estado fica nas peças de G.base (p.planta, p.cresce, p.fruta) e em g.faz de cada um.
import { NOMES_BANHO } from './tempera.js?v=95';
import { ITENS, LOJAS, PRECO_LUGAR, conta, guarda } from './itens.js?v=95';
import { icone } from './biomas.js?v=95';

const m = (nome, w, h, kg, val, max, desc, ex = {}) => ({ nome, tipo: 'material', w, h, kg, val, max, desc, ...ex }), com = (nome, val, fome, sede, desc) => ({ nome, tipo: 'comida', w: 1, h: 1, kg: 0.4, val, max: 6, fome, sede, revenda: 0.5, desc });
Object.assign(ITENS, {
  algodao: m('Algodão-de-areia', 1, 1, 0.1, 4, 12, 'Branco, leve e teimoso. Cresce onde nada cresce. No tear vira trapo, pano ou lona.'),
  pano: m('Peça de pano', 2, 1, 1, 30, 4, 'Enrolada e amarrada. Onde faz frio, ou onde não nasce nada, pagam bem.'),
  semAlgodao: m('Semente de algodão', 1, 1, 0.05, 7, 12, 'Para a sua horta. Quatro dias com água e a terra fica branca. Na prensa, também dá óleo.'),
  semErva: m('Semente de casca-amarga', 1, 1, 0.05, 14, 12, 'Para a sua horta. Demora cinco dias e bebe todo dia. O que nasce vira remédio.'),
  semCacto: m('Broto de cacto', 1, 1, 0.1, 5, 12, 'Para a sua horta. Quase não pede água: uma vez e ele se vira.'),
  semTamara: m('Muda de tamareira', 1, 2, 1.2, 60, 2, 'Para o seu terreno. Leva uns doze dias para subir. Depois dá tâmara para sempre.'),
  compota: com('Compota de tâmara', 12, 0.4, -0.05, 'Doce grosso, num pote de barro. Não estraga nunca, e em terra sem fruta vale o dobro.'),
  picles: com('Legume em conserva', 10, 0.35, 0.02, 'Legume, sal e paciência. Azedo, crocante. Aguenta qualquer viagem.'),
});
// quem vende semente, e onde cada coisa vale mais
for (const [l, ids] of Object.entries({ lauro: ['semAlgodao'], celeste: ['semAlgodao', 'semCacto'], joana: ['semTamara', 'semErva'], zaira: ['semTamara'], seiva: ['semErva'], cumbuca: ['semErva'], jandira: ['semCacto'], fendas: ['semCacto'], nilza: ['semErva', 'semAlgodao'], mosteiro: ['semErva'], serra: ['semAlgodao'] })) if (LOJAS[l]) LOJAS[l].vende.push(...ids);
for (const [l, o] of Object.entries({ mosteiro: { pano: 1.9, compota: 1.9, picles: 1.6 }, forte: { pano: 1.7, compota: 1.8, picles: 1.7 }, porto: { pano: 1.6, picles: 1.6, compota: 1.4 }, lago: { pano: 1.6, compota: 1.6 }, fendas: { pano: 1.7, compota: 1.7, picles: 1.6 }, povo: { pano: 0.8, compota: 1.5 }, vilapedra: { pano: 0.8, compota: 1.5, picles: 1.4 }, ferrovelho: { picles: 1.7, compota: 1.5, algodao: 1.4 }, queimada: { pano: 1.5, picles: 1.6 }, arca: { pano: 1.3, compota: 1.5 }, guilda: { pano: 1.2, lona: 1.3 }, trepadeira: { pano: 1.5 }, serraria: { compota: 1.7, picles: 1.5 }, ferrugem: { picles: 1.4, compota: 1.4 }, beirafunda: { pano: 1.5 }, feira: { compota: 1.6, pano: 1.2 } })) if (PRECO_LUGAR[l]) Object.assign(PRECO_LUGAR[l], o);

// ---------- as peças ----------
export const PECAS_NOVAS = {
  tamareira: { nome: 'Tamareira', aba: 4, custo: { semTamara: 1, barro: 4, pedra: 4 }, h: 1, max: 8, raio: 14, pe: [70, 50], obra: 'obra_p', desc: 'Doze dias de água e paciência. Depois, tâmara de três em três dias, sem fim.' },
  tear: { nome: 'Tear', aba: 4, custo: { madeira: 3, lenha: 6, trapos: 2 }, h: 4, cx: [-66, -34, 132, 54], lado: { cx: [-30, -62, 66, 108] }, obra: 'obra_p', desc: 'Algodão entra, trapo, pano ou lona sai. Pano é leve e viaja bem.' },
  prensa: { nome: 'Prensa de óleo', aba: 4, custo: { madeira: 4, pedra: 10, ferro: 2 }, h: 5, cx: [-54, -40, 108, 70], obra: 'obra_p', desc: 'Uma rosca de madeira e muita força. Semente de algodão ou tâmara viram óleo.' },
  conserva: { nome: 'Cozinha de conserva', aba: 4, custo: { barro: 14, madeira: 2, cobre: 2 }, h: 4, cx: [-66, -32, 132, 54], obra: 'obra_p', desc: 'Um tacho, uma prateleira de potes. O que sai daqui não estraga.' },
  oficina: { nome: 'Oficina', aba: 2, custo: { madeira: 4, aco: 2, ferro: 4 }, h: 6, cx: [-80, -34, 160, 62], lado: { cx: [-30, -74, 68, 132] }, obra: 'obra_p', desc: 'Bigorna, mesa e ferramenta na parede. Flecha, faca, picareta: em casa, e não na loja.' },
  patio: { nome: 'Pátio da caravana', aba: 3, custo: { madeira: 5, lenha: 8, lona: 1 }, h: 5, max: 1, cx: [-80, -50, 174, 94], obra: 'obra_g', desc: 'Onde a sua caravana encosta e carrega. Ela pega nos baús daqui e volta para cá.' },
  parede: { nome: 'Parede de troféus', aba: 1, custo: { madeira: 4, ferro: 2 }, h: 3, max: 1, cx: [-92, -22, 184, 40], obra: 'obra_p', desc: 'Prego e tábua. O que você tirou de quem não queria dar.' },
};
export const NOMES_NOVOS = { ...NOMES_BANHO, algodao: ['algodão', 'algodões'], pano: ['pano', 'panos'], semAlgodao: ['semente de algodão', 'sementes de algodão'], semErva: ['semente de casca-amarga', 'sementes de casca-amarga'], semCacto: ['broto de cacto', 'brotos de cacto'], semTamara: ['muda de tamareira', 'mudas de tamareira'], tamaras: ['tâmara', 'tâmaras'], legume: ['legume', 'legumes'], aco: ['aço', 'aços'], cobre: ['cobre', 'cobres'], oleo: ['óleo', 'óleos'], compota: ['compota', 'compotas'], picles: ['conserva', 'conservas'] };

// ---------- o que cresce na horta: dias, o que dá, e de quantos em quantos dias bebe ----------
export const PLANTAS = {
  legume: { nome: 'Legume', dias: 3, id: 'legume', n: 5, bebe: 1, verbo: 'Você arranca com as duas mãos. Cheira a terra molhada.' },
  algodao: { nome: 'Algodão-de-areia', sem: 'semAlgodao', dias: 4, id: 'algodao', n: 9, volta: 3, bebe: 1, verbo: 'Você enche os braços de branco. Não pesa nada.' },
  erva: { nome: 'Casca-amarga', sem: 'semErva', dias: 5, id: 'remedio', n: 4, volta: 2, bebe: 1, verbo: 'O cheiro arde no nariz. É bom sinal.' },
  cacto: { nome: 'Cacto', sem: 'semCacto', dias: 5, id: 'miolo', n: 7, volta: 2, bebe: 4, verbo: 'Lâmina rente ao chão. O miolo vem inteiro, pingando.' },
};
export const pronta = p => p.cresce >= PLANTAS[p.planta || 'legume'].dias, ADULTA = 12;

// ---------- as receitas de cada máquina: o que entra, o que sai, as horas ----------
export const RECEITAS_B = {
  tear: [{ id: 'trapos', n: 3, de: { algodao: 2 }, h: 1, txt: 'Tecer trapos' }, { id: 'pano', n: 1, de: { algodao: 5 }, h: 2, txt: 'Tecer uma peça de pano' }, { id: 'lona', n: 1, de: { algodao: 4, trapos: 1 }, h: 2, txt: 'Tecer lona' }],
  prensa: [{ id: 'oleo', n: 1, de: { semAlgodao: 2 }, h: 1, txt: 'Prensar semente' }, { id: 'oleo', n: 1, de: { tamaras: 4 }, h: 1, txt: 'Prensar tâmara' }],
  conserva: [{ id: 'compota', n: 2, de: { tamaras: 4 }, h: 1, txt: 'Cozinhar compota' }, { id: 'picles', n: 3, de: { legume: 3, sal: 1 }, h: 1, txt: 'Fazer conserva de legume' }],
  oficina: [{ id: 'flecha', n: 10, de: { lenha: 1, sucata: 1 }, h: 1, txt: 'Fazer flechas' }, { id: 'flechaFerro', n: 8, de: { lenha: 1, ferro: 1 }, h: 1, txt: 'Fazer flechas de ferro' }, { id: 'faca', n: 1, de: { ferro: 2, lenha: 1 }, h: 2, txt: 'Bater uma faca' },
    { id: 'picareta', n: 1, de: { aco: 1, madeira: 1 }, h: 3, txt: 'Bater uma picareta' }, { id: 'pa', n: 1, de: { aco: 1, madeira: 1 }, h: 3, txt: 'Bater uma pá' }, { id: 'espada', n: 1, de: { aco: 3, couro: 1 }, h: 5, txt: 'Bater uma espada' }],
};
Object.assign(NOMES_NOVOS, { couro: ['couro', 'couros'], flecha: ['flecha', 'flechas'], flechaFerro: ['flecha de ferro', 'flechas de ferro'], faca: ['faca', 'facas'], picareta: ['picareta', 'picaretas'], pa: ['pá', 'pás'], espada: ['espada', 'espadas'] });

// ---------- quem trabalha nelas ----------
export const GENTE_NOVA = {
  tear: { nome: 'Nhá Filó', ofi: 'tecelã', arte: 'nhafilo', ela: true, paga: 9, precisa: 'tear', oque: 'Senta no tear e só levanta quando acaba o algodão.', diz: ['Fio que arrebenta, a gente emenda. Gente também.', 'Eu tecia vela de barco. Aí a água foi embora.', 'Esse azul aqui é de casca. Não conta para ninguém.'] },
  cozinha: { nome: 'Zefa do Tacho', ofi: 'conserveira', arte: 'zefa', ela: true, paga: 9, precisa: 'conserva', oque: 'Cuida do tacho, da prensa, da salga e do curtume.', diz: ['Sal, fogo e tampa. O resto é conversa.', 'Tudo estraga, menos o que passou por esta panela.', 'Prova. Prova e me diz se a tua mãe fazia melhor.'] },
  ferreiro: { nome: 'Tião Lima', ofi: 'ferreiro', arte: 'tiaolima', paga: 12, precisa: 'oficina', oque: 'Toca a oficina e o forno, sem parar.', diz: ['Ferro frio não ouve ninguém.', 'Trabalhei na Forja nove anos. Lá eu contava os dias. Aqui eu conto as facas.', 'Escuta esse som. Quando tine assim, está pronto.'] },
  catador: { nome: 'Grilo', ofi: 'catador', arte: 'grilo', paga: 7, oque: 'Sai cedo e volta com o que houver por perto: lenha, sucata, sal, minério.', diz: ['Hoje fui até a pedra torta e voltei. Amanhã eu passo dela.', 'Achei um sapato. Só um. Deixei lá, vai que o dono volta.', 'O chão conta tudo. O povo é que olha para cima.'] },
};
const CATA = { lenha: ['Trazer lenha', 7], sucata: ['Trazer sucata', 6], sal: ['Trazer sal', 7], ferro: ['Trazer ferro', 4], cobre: ['Trazer cobre', 3] };

// C: o que a base empresta (veja o fim de base.js)
export function criaProducao(C) {
  const { G, eu, som, aviso, escolhas, R } = C;
  const lista = de => Object.entries(de).map(([id, n]) => C.diz(id, n)).join(' e ');
  const nomeS = r => (r.n > 1 ? C.diz(r.id, r.n) : ITENS[r.id].nome.toLowerCase());
  const daPraFazer = (de, tenho) => Math.min(...Object.entries(de).map(([id, n]) => Math.floor(tenho(id) / n)));
  const SKILL = { tear: ['constroi', 0.12], prensa: ['constroi', 0.12], conserva: ['cozinha', 0.25], oficina: ['forja', 0.3] };
  const FEITO = { tear: 'A trama fecha. O tear descansa.', prensa: 'O óleo pinga grosso, e o cheiro fica na roupa.', conserva: 'Tampa, pano, barbante. Mais uma fileira na prateleira.', oficina: 'Sai quente, sai torto, você acerta. Pronto.' };

  // ---------- as máquinas na sua mão ----------
  function maquina(p, titulo) {
    const cansa = h => { const n = C.eu.need; for (const [q, v] of [['sede', 0.05], ['fome', 0.035], ['sono', 0.035]]) n[q] = Math.max(n[q], Math.min(0.95, n[q] + v * h)); };   // trabalho dá sede, fome e sono, como erguer uma obra
    const faz = (r, k) => { C.gasta(Object.fromEntries(Object.entries(r.de).map(([id, n]) => [id, n * k]))); C.entrega(r.id, r.n * k); C.passaHoras(r.h * k * 0.75); cansa(r.h * k * 0.75); C.treina(r.h * k * 0.5); C.aprende(SKILL[p.t][0], SKILL[p.t][1] * r.h * k); som.achou(); C.poeira(p.x, p.y, 6); aviso(FEITO[p.t], 2.8); };
    escolhas(titulo, [...RECEITAS_B[p.t].map(r => { const k = Math.min(6, daPraFazer(r.de, C.tenho));
      return { txt: r.txt, info: lista(r.de), off: k < 1, porque: 'Precisa de ' + lista(r.de) + '.', f: () => (k < 2 ? faz(r, 1) : escolhas(titulo, [{ txt: 'Uma vez', info: nomeS(r), f: () => faz(r, 1) }, { txt: 'Tudo o que der, até cansar', info: C.diz(r.id, r.n * k), f: () => faz(r, k) }, { txt: 'Voltar', f: () => maquina(p, titulo) }])) }; }), ...(p.t === 'oficina' ? C.tempera.naOficina({ tenho: C.tenho, gasta: C.gasta }, () => maquina(p, titulo)) : []), { txt: 'Deixar para depois', f: () => {} }]);
  }
  // ---------- a horta ----------
  function horta(p) {
    const K = PLANTAS[p.planta || 'legume'];
    if (pronta(p)) {
      const n = K.n + (C.temGente('horta') ? 2 : 0); C.entrega(K.id, n); if (K.volta) C.entrega(K.sem, K.volta + (R() < 0.4 ? 1 : 0)); p.cresce = 0; C.aprende('sobrevive', 0.2); som.achou(); C.monta(); aviso(K.verbo, 3); if (K.sem && C.tenho(K.sem)) C.gasta({ [K.sem]: 1 }); else p.planta = null; return;
    }
    const molha = () => { if (eu.corpo.agua > 0) { eu.corpo.agua--; p.agua0 = G.dia; som.bebe(); aviso('A terra bebe tudo e pede mais.', 2.2); } else { som.nao(); aviso('A terra está seca. Falta água: do cantil, de uma talha ou de um poço.', 3); } };
    const troca = Object.entries(PLANTAS).filter(([k, q]) => k !== (p.planta || 'legume') && (!q.sem || C.tenho(q.sem) > 0));
    const olha = () => aviso(p.cresce >= 1 ? 'Folha verde, miúda. Mais um pouco.' : 'Terra molhada e nada ainda. Paciência.', 2.5);
    if (!troca.some(([k]) => k !== 'legume') && !p.planta) return C.regada(p) ? olha() : molha();   // sem semente na mão, a horta é a de sempre
    escolhas('A horta (' + K.nome.toLowerCase() + ')', [!C.regada(p) && { txt: 'Regar', f: molha },
      ...troca.map(([k, q]) => ({ txt: 'Plantar ' + q.nome.toLowerCase(), info: q.sem ? 'uma semente' : 'não gasta nada', desc: p.cresce > 0 ? 'O que está crescendo se perde.' : 'Colhe em ' + ['', '', '', 'três', 'quatro', 'cinco'][q.dias] + ' dias.' + (q.bebe > 1 ? ' Quase não pede água.' : ''), f: () => { if (q.sem) C.gasta({ [q.sem]: 1 }); p.planta = k === 'legume' ? null : k; p.cresce = 0; som.cata(); C.poeira(p.x, p.y, 8); C.monta(); aviso('Dedo na terra, semente, e terra por cima.', 2.4); } })),
      { txt: 'Olhar', f: olha }].filter(Boolean));
  }
  function tamareira(p) {
    if ((p.fruta || 0) >= 3) { p.fruta = 0; C.entrega('tamaras', 9); if (R() < 0.2) C.entrega('semTamara', 1); som.achou(); aviso('Você sacode o tronco e corre. Chove tâmara.', 2.8); return; }
    if ((p.cresce || 0) < ADULTA) { if (!C.regada(p) && eu.corpo.agua > 0) { eu.corpo.agua--; p.agua0 = G.dia; som.bebe(); aviso('A muda bebe. Dá quase para ver.', 2.2); } else aviso(p.cresce > 7 ? 'Já passa da sua cabeça. Falta pouco.' : p.cresce > 3 ? 'O tronco engrossou.' : 'Uma muda. Um dia ela vai fazer sombra.', 2.5); return; }
    aviso('Tem flor, e tem fruta verde. Mais uns dias.', 2.4);
  }
  const OFICIO = { tear: p => maquina(p, 'O tear'), prensa: p => maquina(p, 'A prensa'), conserva: p => maquina(p, 'O tacho'), oficina: p => maquina(p, 'A oficina'), horta, tamareira, patio: p => C.patio(p), parede: p => C.parede(p) };
  const rotulo = p => ({ tear: 'Usar o tear', prensa: 'Usar a prensa', conserva: 'Usar o tacho', oficina: 'Usar a oficina', horta: pronta(p) ? 'Colher' : C.regada(p) ? 'Olhar a horta' : 'Regar a horta', tamareira: (p.fruta || 0) >= 3 ? 'Colher tâmara' : (p.cresce || 0) >= ADULTA || C.regada(p) ? 'Olhar a tamareira' : 'Regar a muda', patio: 'O pátio da caravana', parede: 'Olhar a parede de troféus' })[p.t];

  // ---------- um dia ----------
  // agua(quanto): tira das talhas (true se tinha; com poço, sempre)
  function cresce(p, agua) {
    if (p.t === 'tamareira') { const viva = agua(0.06) || G.dia - (p.agua0 ?? -9) <= 2; if ((p.cresce || 0) < ADULTA) { if (viva) { p.cresce = (p.cresce || 0) + 1; if (p.cresce >= ADULTA) { p.fruta = 0; C.recado('A tamareira cresceu. Tem sombra, e daqui a pouco tem fruta.'); } } } else p.fruta = Math.min(3, (p.fruta || 0) + 1); return; }
    const K = PLANTAS[p.planta || 'legume'], molhada = G.dia - (p.agua0 ?? -9) <= K.bebe; if (molhada || agua(0.12)) { if (!molhada) p.agua0 = G.dia; p.cresce = Math.min(K.dias, (p.cresce || 0) + 1); }
  }
  // o que alguém faz num dia, tirando dos baús e pondo nos baús. Dez horas de trabalho.
  function produz(l, t, faz) {
    const tem = id => l.reduce((s, g) => s + conta(g, id), 0), R0 = RECEITAS_B[t], ordem = faz != null && R0[faz] ? [R0[faz]] : R0.slice().sort((a, b) => ITENS[b.id].val * b.n / b.h - ITENS[a.id].val * a.n / a.h); let h = 10, fez = 0;
    for (const r of ordem) { let k = Math.min(Math.floor(h / r.h), daPraFazer(r.de, tem)); while (k-- > 0) { for (const [id, n] of Object.entries(r.de)) C.tiraDos(l, id, n); const sobra = C.poeNos(l, r.id, r.n); if (sobra) { if (sobra === r.n) for (const [id, n] of Object.entries(r.de)) C.poeNos(l, id, n); C.recado('Os baús encheram. Não coube tudo o que fizeram.'); return fez; } h -= r.h; fez++; } }
    return fez;
  }
  const perto = () => { const b = C.B(), d = new Set(['lenha', 'sucata']); if (C.noSal(b.x, b.y)) d.add('sal'); for (const v of C.veios()) if (!v.sub && Math.hypot(v.x - b.x, v.y - b.y) < 7000 && CATA[v.min]) d.add(v.min); return [...d]; };
  const TRABALHO = {
    tear(l, T, g) { if (C.tem1('tear')) produz(l, 'tear', g.faz); },
    cozinha(l, T, g) { if (C.tem1('conserva')) produz(l, 'conserva', g.faz); if (C.tem1('prensa')) produz(l, 'prensa'); for (const p of C.feitas('salga')) C.pendurado(l, p, ['carneBicho', 'carneCrua'], 6, 1 / 3, 1, 'carne'); for (const p of C.feitas('curtume')) C.pendurado(l, p, ['couro'], 4, 1, 2, 'couroBom'); },
    ferreiro(l, T, g) { const tem = id => l.reduce((s, x) => s + conta(x, id), 0); if (C.tem1('forno') && g.faz !== 'flechas') { let k = Math.min(3, Math.floor(tem('ferro') / 3), Math.floor(tem('lenha') / 2)); while (k-- > 0) { C.tiraDos(l, 'ferro', 3); C.tiraDos(l, 'lenha', 2); if (C.poeNos(l, 'aco', 1)) break; } } if (C.tem1('oficina') && g.faz !== 'aco') produz(l, 'oficina', typeof g.faz === 'number' ? g.faz : 0); },
    catador(l, T, g) { const d = perto(), id = d.includes(g.faz) ? g.faz : 'lenha', n = CATA[id][1] + (R() * 3 | 0); if (C.poeNos(l, id, n)) C.recado('Os baús encheram. O Grilo deixou metade no caminho.'); if (R() < 0.12) C.poeNos(l, ['semAlgodao', 'semCacto', 'semErva'][R() * 3 | 0], 1); },
  };
  // o que dá para mandar cada um fazer
  function ordens(k, manda) {
    if (k === 'catador') return perto().map(id => manda(id, CATA[id][0]));
    const t = { tear: 'tear', cozinha: 'conserva', ferreiro: 'oficina' }[k]; if (!t) return [];
    return [...RECEITAS_B[t].map((r, i) => manda(i, r.txt)), ...(k === 'ferreiro' ? [manda('aco', 'Só fazer aço')] : [])];
  }

  // ---------- quem anda com você dá uma mão, e o que não cabe na mochila vai para o bicho de carga ----------
  let tDiz = 0;
  const PEGA = ['Mais um.', 'Este é bom.', 'Deixa que eu levo.', 'Peguei outro aqui.'];
  const cargasPerto = () => C.CARGAS.filter(f => f.dono && !f.caido && !!f.sub === !!eu.sub && Math.hypot(f.x - eu.x, f.y - eu.y) < 700);
  // guarda na sua mochila e, sem lugar, no bicho de carga por perto. Devolve o que não coube
  function recebe(id, n = 1) { n = guarda(eu.corpo.grade, id, n); if (n) for (const f of cargasPerto()) { const antes = n; n = guarda(f.grade, id, n); if (n < antes && !G.avisou.noBicho) { G.avisou.noBicho = 1; aviso('A mochila encheu. O resto vai no lombo do bicho.', 3); } if (!n) break; } return n; }
  function ajuda(id, x, y, chance = 0.45) {
    let k = 0;
    for (const a of C.companhia()) {
      if (a.caido || !!a.sub !== !!eu.sub || a.modo === 'espera' || a.ia === 'luta' || a.vida < 0.35 || Math.hypot(a.x - eu.x, a.y - eu.y) > 620 || R() > chance) continue;
      const g = a.corpo && a.corpo.grade; let sobra = g && a.nosso ? guarda(g, id, 1) : 1; if (sobra) for (const f of cargasPerto()) if (!(sobra = guarda(f.grade, id, 1))) break; if (sobra) continue;
      k++; for (let i = 0; i < 4; i++) G.poeira.push({ x: x + (R() - .5) * 50, y: y - R() * 20, vx: (R() - .5) * 90, vy: -30 - R() * 60, t: 0, v: .5, tam: 2, c: [206, 164, 110] }); if (G.t - tDiz > 25) { tDiz = G.t; C.balao(a, PEGA[R() * PEGA.length | 0], 1.6, 0); }
    }
    return k;
  }
  return { OFICIO, rotulo, cresce, TRABALHO, ordens, recebe, ajuda };
}

// ---------- os ícones ----------
const ESC = '#2a1a10', semente = (a, b) => (g, q, e) => { e(ESC, 24, 33, 17, 11); e('#8a6a3c', 24, 33, 15.4, 9.4); e('#b08c54', 24, 30, 13, 6); for (const [x, y, r] of [[17, 28, .4], [24, 25, -.3], [31, 28, .2], [21, 32, 0], [28, 33, .6]]) { e(ESC, x, y, 5, 3.6, r); e(a, x, y, 3.8, 2.6, r); e(b, x - 1, y - 0.8, 1.6, 1, r); } };
const potinho = (a, b, pano) => (g, q, e) => { q(ESC, 11, 15, 26, 28); q('#c8dcd8', 12.5, 16.5, 23, 25); q(a, 13.5, 20, 21, 20.5); for (const [x, y] of [[18, 25], [27, 24], [22, 31], [30, 33], [17, 36]]) e(b, x, y, 3.4, 2.8); q('rgba(255,255,255,.45)', 15, 21, 3, 17); q(ESC, 9, 7, 30, 11); q(pano, 10.5, 8.5, 27, 8); q('#a07848', 10.5, 14, 27, 2.4); };
icone('algodao', (g, q, e) => { q('#7a5a34', 22.5, 28, 3, 16); e('#5a7a3a', 17, 36, 7, 3, 0.5); e('#6c8c42', 31, 36, 7, 3, -0.5); for (const [x, y, r] of [[17, 22, 9], [31, 22, 9], [24, 14, 9], [24, 25, 9]]) e(ESC, x, y, r + 1.4, r + 1.4); for (const [x, y, r] of [[17, 22, 9], [31, 22, 9], [24, 14, 9], [24, 25, 9]]) { e('#d6d0c0', x, y, r, r); e('#fbf8f0', x - 1.5, y - 2, r * 0.68, r * 0.6); } });
icone('pano', (g, q, e, p) => { p(ESC, [4, 18], [36, 12], [44, 17], [44, 31], [12, 38], [4, 33]); p('#d8c8a0', [6, 19], [35, 13.5], [42, 18], [42, 29.5], [12, 36], [6, 32]); p('#b84e30', [6, 23], [42, 21], [42, 23.5], [6, 26]); p('#2e5a86', [6, 28], [42, 25.5], [42, 27.5], [6, 30.5]); e(ESC, 9, 26, 5.6, 8.4); e('#f0e4c4', 9, 26, 4.2, 7); e('#b8a47a', 9, 26, 2, 3.4); q('#7a5634', 24, 12, 3, 23); });
icone('semAlgodao', semente('#4a3a2c', '#8a7a64')); icone('semErva', semente('#7a8a34', '#c9b84a')); icone('semCacto', (g, q, e) => { e(ESC, 24, 40, 14, 5); e('#8a6a3c', 24, 40, 12.6, 3.8); e(ESC, 24, 26, 9.4, 14.4); e('#4e7a42', 24, 26, 8, 13); e('#6a9a58', 21, 23, 3, 9); e(ESC, 35, 24, 5.4, 7.4); e('#5c8a4c', 35, 24, 4, 6); e('#d85a7a', 24, 12, 4, 3); for (let i = 0; i < 6; i++) q('#e8e4c8', 20 + (i % 2) * 8, 17 + i * 3.4, 2, 1); });
icone('semTamara', (g, q, e) => { q(ESC, 13, 30, 22, 15); q('#7a5634', 14.5, 31.5, 19, 12); q('#9a7248', 14.5, 31.5, 19, 4); q('#5a3e24', 22.5, 18, 3.4, 14); g.lineCap = 'round'; for (const [w, c] of [[5.4, ESC], [3, '#5c8a3c']]) { g.strokeStyle = c; g.lineWidth = w; for (const [x, y] of [[7, 16], [12, 7], [24, 4], [36, 7], [41, 16]]) { g.beginPath(); g.moveTo(24, 20); g.quadraticCurveTo((x + 24) / 2, y - 1, x, y + 4); g.stroke(); } } });
icone('compota', potinho('#a8541e', '#d07a2c', '#c8563c')); icone('picles', potinho('#8a9a4a', '#c9b84a', '#e8dcc0'));
