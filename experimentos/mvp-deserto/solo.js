// Rahal, mini jogo: a carreira solo (29/12/2026): quatro mestres em duelo, a luta de aposta, três bichos enormes, quatro lugares
// fechados, a arma com encaixes, a parede de troféus e o que muda para quem anda só. Sem DOM. Estado em G.solo.
// Ninguém ensina golpe: a luta é a de sempre. Quem luta em duelo é um par: a pessoa (cid, que conversa) e o lutador (no fim de
// BANDIDOS, escondido até a luta). b.arena = contra quem ele luta: só esse apanha dele, e só esse bate nele.
import { LUGARES_NOVOS as N } from './terras.js?v=85';
import { leva } from './regioes.js?v=85';
import { ITENS, LENDARIAS, novaLendaria, novoItem, serIt, desIt, nomeIt, conta, tira, guardaIt } from './itens.js?v=85';
import { ICONE } from './itens.js?v=85';
import { COFRES_SOLO } from './fora.js?v=85';

const em = (x, y) => { const [a, b] = leva(x, y); return { x: a, y: b }; };
// jeito: o que muda na cabeça de sempre. df: defende · rola · ritmo: espera entre um golpe e outro · vel: passo · combo: golpes a mais
export const MESTRES = {
  setecortes: { nome: 'Sete Cortes', ela: true, onde: { x: N.passagem.x + 340, y: N.passagem.y + 260 }, vida: 2.5, eq: 1.6, arma: 'sabre', lenda: 'seteCortes', reserva: 'sabre', roupa: { tronco: 'colete' }, jeito: { df: 0.5, rola: 1.9, ritmo: 0.62, vel: 1.18, combo: 1 },
    oi: ['Passou gente rica, passou gente armada. Você parou.', 'Um contra um. Até alguém não querer mais. Se for eu, a lâmina é sua.'], de: ['De novo? A resposta é a mesma, a minha mão é que muda.'],
    comeca: 'Conta comigo. Um.', ganhei: ['Sete. Você caiu no quarto.', 'Volta quando o braço parar de tremer.'], perdi: ['...Oito.', 'Leva. Eu dei nome a ela por causa dos que caíram. Com você, ela vai ter de aprender a contar de novo.'], fugiu: 'Isso também é uma resposta.', boato: 'Na Passagem, nos Cânions, tem uma mulher sentada que não vende nada e não vai a lugar nenhum. Quem conversa com ela volta mancando.' },
  calado: { nome: 'Irmão Calado', onde: { x: N.mosteiro.x - 640, y: N.mosteiro.y + 560 }, vida: 2.4, eq: 1.8, arma: 'lanca', lenda: 'silencio', reserva: 'lanca', roupa: { tronco: 'tunica' }, jeito: { df: 1.45, rola: 0.7, ritmo: 1.15, vel: 1, combo: 0 },
    oi: ['(Ele aponta para você. Depois para o chão, entre os dois. Depois para a lança.)', '(Espera.)'], de: ['(Ele só inclina a cabeça.)'],
    comeca: '...', ganhei: ['(Ele encosta a ponta no seu peito, sem força nenhuma, e recolhe.)', '(Aponta para o sol, e gira o dedo: outro dia.)'], perdi: ['(Ele olha a lança por muito tempo.)', 'É sua.', '(É a primeira vez que alguém do Mosteiro ouve a voz dele. Você decide não contar para ninguém.)'], fugiu: '(Ele se senta de novo.)', boato: 'No Mosteiro tem um irmão que não fala. Os outros dizem que é voto. O abade diz que é paciência.' },
  bigorna: { nome: 'Zé Bigorna', onde: { x: N.forja.x + 700, y: N.forja.y + 460 }, vida: 3.1, eq: 3.4, arma: 'maca', premio: 'aventalForja', roupa: { tronco: 'colete' }, jeito: { df: 0.7, rola: 0, ritmo: 1.3, vel: 0.86, combo: 0, firme: true },
    oi: ['Eu bati ferro trinta anos. O ferro nunca revidou.', 'Me derruba, e o meu avental é seu. Ninguém nunca me tirou do lugar com ele.'], de: ['Boa! Bora! O braço estava enferrujando.'],
    comeca: 'Pode vir. Eu não saio daqui.', ganhei: ['Ô, levanta, levanta. Foi bonito.', 'Come uma carne, dorme, volta.'], perdi: ['Rapaz!', 'Trinta anos em pé e você me senta no chão. Toma. Está queimado, mas segura.'], fugiu: 'Vai pela sombra!', boato: 'Perto da Forja tem um ferreiro grande demais para a forja. Aposta o próprio avental com qualquer um.' },
  ilda: { nome: 'Cega Ilda', ela: true, onde: { x: N.porto.x - 1450, y: N.porto.y + 760 }, vida: 2.1, eq: 1.4, arma: 'facasGemeas', premio: 'mantoLuas', roupa: { tronco: 'jaqueta' }, jeito: { df: 0.8, rola: 2.4, ritmo: 0.72, vel: 1.24, combo: 1, costas: true },
    oi: ['Você anda pesado do lado esquerdo.', 'Eu não vejo desde menina. Não faz falta. Quer que eu mostre?', 'Se eu cair, o meu manto vai com você.'], de: ['Eu ouvi você chegar faz uma hora.'],
    comeca: 'Não prende a respiração. Eu escuto.', ganhei: ['Você olhou para a minha mão. Todo mundo olha.', 'Volta. De noite é mais justo.'], perdi: ['Silêncio... Que coisa boa. Fazia tempo.', 'O manto é seu. De noite, ninguém vai saber de onde você veio.'], fugiu: 'Correu na ponta dos pés. Gentil.', boato: 'No Porto Seco, para os lados do navio encalhado, mora uma cega. Os ladrões dão a volta por fora.' },
};
const QM = Object.keys(MESTRES);
const RODA = { tamanco: { nome: 'Tamanco', arma: 'porrete', vida: 1.5, eq: 1.4, manha: 1, paga: 1.5, jeito: { df: 0.9, rola: 0.4, ritmo: 1.1, vel: 0.95, combo: 0 }, roupa: { tronco: 'colete' }, diz: ['Vou devagar. Só no começo.', 'Meu pé pesa, minha mão mais.'], perdeu: 'Tá bom! Tá bom! Valeu!', venceu: 'Senta. Bebe uma água.' },
  faisca: { nome: 'Faísca', ela: true, arma: 'faca', vida: 1.25, eq: 1, manha: 2, paga: 2, jeito: { df: 0.6, rola: 1.8, ritmo: 0.7, vel: 1.2, combo: 1 }, roupa: { tronco: 'jaqueta' }, diz: ['Pisca. Vai. Pisca uma vez só.', 'Hoje eu estou de bom humor. Azar o seu.'], perdeu: 'Ai. Tá. Essa eu não vi.', venceu: 'Piscou!' } };
const QR = Object.keys(RODA);
export const LUTA_SOLO = [...QM.map((k, i) => ({ arma: MESTRES[k].arma, x: 800, y: 3400 + i * 60, nome: MESTRES[k].nome, grupo: 'mestre', papel: k, vida: MESTRES[k].vida, manha: 3, roupa: MESTRES[k].roupa })),
  ...QR.map((k, i) => ({ arma: RODA[k].arma, x: 800, y: 3700 + i * 60, nome: RODA[k].nome, grupo: 'roda', papel: k, vida: RODA[k].vida, manha: RODA[k].manha, roupa: RODA[k].roupa }))];
const ARENA = { x: 17010, y: 7190, r: 230 };   // a roda no chão, no Ponto Final

// ---------- os três bichos: onde dormem (mudam de toca) e o que largam ----------
export const UNICOS = {
  avo: { nome: 'a Avó', tocas: [[58800, 29500], [54800, 37600], [60200, 36400], [47480, 34600]], larga: [['crinaAvo', 1], ['denteGrande', 1], ['couroVelho', 1]], boato: 'Nos Cânions as hienas andam quietas. Diz que a mais velha delas ainda está viva, e que as outras saem do caminho.', fim: 'Matei a Avó. Naquela noite, nenhuma hiena uivou.' },
  nevoa: { nome: 'Olho-de-Névoa', tocas: [[7600, 47600], [12900, 46600], [8000, 54000], [13900, 51800]], larga: [['peleNevoa', 1], ['denteGrande', 1], ['perneira', 1]], boato: 'A onça preta do Verde tem um olho só. Já comeu dois caçadores. O terceiro voltou para dizer que as capivaras avisam antes.', fim: 'Matei a Olho-de-Névoa. As capivaras voltaram para a beira.' },
  cinzento: { nome: 'o Cinzento', tocas: [[74600, 9200], [83800, 17600], [91000, 12000], [76800, 18000]], larga: [['presaCinzento', 1], ['denteGrande', 2]], boato: 'Nas Cinzas tem um fuçador do tamanho de uma carroça, com brasa no couro. Onde ele dorme, o chão fica quente até de tarde.', fim: 'Matei o Cinzento. A brasa dele demorou a noite inteira para apagar.' },
};
const QU = Object.keys(UNICOS);
const TOCA = Object.fromEntries(QU.map(k => [k, UNICOS[k].tocas.map(t => em(...t))]));

// ---------- os lugares fechados (a porta fica em fora.js, a sala em salas.js) ----------
const DENTRO = {
  can: [['botasVento', 1, 'Embrulhadas em pano, no lugar mais seco do poço. Couro fino, sola de nada. Alguém as guardou para voltar correndo.'], ['cunha', 180, 'Cunhas antigas, de um cunho que ninguém usa mais. O metal é o mesmo.'], ['vidroRaio', 2, 'Dois vidros de raio, embrulhados um no outro.']],
  sal: [['chapeuSal', 1, 'Trançado de palha e sal, inteiro. Quem fez isto andava muito, e sozinho.'], ['ferroCeu', 2, 'Dois pedaços do ferro que cai do céu, num caixote com capim.'], ['cunha', 220, 'Cunhas, contadas em maços de vinte.']],
  cin: [['ferroCeu', 3, 'Três pedaços de ferro do céu. O caixote tem número, mas não tem nome.'], ['aco', 4, 'Aço bom, em barra.'], ['cunha', 160, 'Uma caixa de pagamento. O pagamento não chegou.']],
  ver: [['madreperola', 3, 'Madrepérola, do tempo em que a água chegava ao teto.'], ['denteGrande', 1, 'Um dente do tamanho de uma mão, pendurado num cordão.'], ['cunha', 240, 'Um pote de barro lacrado com cera. Cunhas até a boca.']],
};
const PEDE = { can: ['Olhar para dentro do poço', 'O poço é seco e fundo. Dá para ver um degrau, lá embaixo. Só com uma corda com gancho.'], sal: ['Olhar o cadeado', 'Três voltas de trinco, e nada de ferrugem. Pede gazua, e calma.'], cin: ['Olhar o túnel', 'Lá dentro não se vê a própria mão. Sem um lampião aceso, não.'], ver: ['Olhar o degrau debaixo da água', 'A escada desce para dentro da água e continua. Do outro lado deve haver ar. Só com o fôlego inteiro, e leve.'] };

// ---------- os encaixes ----------
export const ENCAIXES = { denteGrande: { k: 'dente', nome: 'dente', cor: ['#f4e8c8', '#b89a68'], diz: 'morde um pouco mais fundo' }, chapaCasco: { k: 'casco', nome: 'chapa de Casco', cor: ['#b4c4c8', '#5e7078'], diz: 'tira mais o equilíbrio' }, vidroRaio: { k: 'raio', nome: 'vidro de raio', cor: ['#d8fbff', '#58b4cc'], diz: 'às vezes estala' }, ferroCeu: { k: 'ceu', nome: 'ferro do céu', cor: ['#7a7a92', '#26262e'], diz: 'custa a perder o fio' } };
export const POR_K = Object.fromEntries(Object.values(ENCAIXES).map(e => [e.k, e]));
const aceita = it => it && ITENS[it.id].tipo === 'arma' && !ITENS[it.id].ferramenta && ITENS[it.id].classe !== 'arco' && !ITENS[it.id].tiro && !ITENS[it.id].maos;

// ---------- a parede ----------
const PAREDE = [['lend', 'seteCortes'], ['lend', 'silencio'], ['id', 'aventalForja'], ['id', 'mantoLuas'], ['id', 'crinaAvo'], ['id', 'peleNevoa'], ['id', 'presaCinzento'], ['id', 'botasVento'], ['id', 'chapeuSal'], ['id', 'couroVelho'], ['id', 'perneira'], ['livre', 0]];
const iconeDe = i => { const [t, v] = PAREDE[i]; return t === 'lend' ? LENDARIAS[v].base : t === 'id' ? v : null; };
const cabe = (i, it) => { const [t, v] = PAREDE[i]; return t === 'lend' ? it.lend === v : t === 'id' ? it.id === v : !!(it.lend || it.rar >= 2) && !PAREDE.some(([a, b]) => a === 'lend' && it.lend === b); };

export function criaSolo(C) {
  const { G, eu, R, dist, som, aviso, balao, abreFala, escolhas, bandidos, gente } = C;
  const Z = () => G.solo, um = l => l[R() * l.length | 0], bolsa = () => eu.corpo.grade, hora = () => G.min / 60, tchau = { txt: 'Até mais', f: () => {} };
  const lutador = Object.fromEntries(bandidos.filter(b => b.grupo === 'mestre' || b.grupo === 'roda').map(b => [b.papel, b]));
  for (const [k, D] of [...Object.entries(MESTRES), ...Object.entries(RODA)]) Object.assign(lutador[k], { arte: k, jeito: D.jeito, equilMax: D.eq, equil: D.eq, oculto: true, caido: true, nome: D.nome });
  const pessoa = {};
  for (const k of QM) { const D = MESTRES[k], q = C.perto(D.onde.x, D.onde.y); pessoa[k] = C.cid('mestre_' + k, D.nome, 'andarilho', q.x, q.y, { arte: k, solo: 'mestre', mk: k, ela: !!D.ela, alcance: 125 }); }
  for (const [i, k] of QR.entries()) pessoa[k] = C.cid('roda_' + k, RODA[k].nome, 'andarilho', ARENA.x + (i ? 70 : -70), ARENA.y - 150, { arte: k, solo: 'roda', mk: k, ela: !!RODA[k].ela, alcance: 105, oculto: true });
  const rufino = C.cid('rufino', 'Rufino', 'andarilho', ARENA.x - 300, ARENA.y + 20, { arte: 'rufino', solo: 'rufino', alcance: 125, oculto: true });
  const PLATEIA = ['caravaneiro', 'carregador', 'carregadora', 'peregrino', 'raspador', 'aguadeiro'].map((a, i) => { const g = -2.6 + i * 0.62; return C.npc('Alguém na roda', 'andarilho', Math.round(ARENA.x + Math.cos(g) * (ARENA.r + 62)), Math.round(ARENA.y + Math.sin(g) * (ARENA.r + 62) * 0.6), { arte: a, alcance: 0, oculto: true }); });
  for (const p of PLATEIA) { p.ang = C.angDe(ARENA.x - p.x, ARENA.y - p.y); p.dir = C.dirDe(p.ang); }
  gente.push(...Object.values(pessoa), rufino, ...PLATEIA); C.cidadaos.push(...Object.values(pessoa), rufino);
  const unico = Object.fromEntries(QU.map(k => [k, C.feras.find(f => f.fera === k)]));
  const portas = C.coisas.filter(c => c.rgi === 'solo'), revirar = C.coisas.filter(c => c.rgi === 'solodentro');

  const fila = [], depois = (f, ms) => fila.push([G.t + ms / 1000, f]);
  let duelo = null;   // { t: 'mestre' | 'roda' | 'ver', l: [lutadores], aposta, em, x, y }
  const novo = () => ({ v: {}, d: {}, roda: { dia: 0, n: 0, g: 0, p: 0 }, b: Object.fromEntries(QU.map((k, i) => [k, { i: i % 4, dia: 1, morto: 0 }])), c: { can: 0, sal: 0, cin: 0, ver: 0 }, r: { can: [0, 0, 0], sal: [0, 0, 0], cin: [0, 0, 0], ver: [0, 0, 0] }, par: {}, viu: {}, conte: 0 });
  function comeca(d) {
    const z = novo(), v = d ? JSON.parse(JSON.stringify(d)) : {}; for (const k in z) if (v[k] !== undefined) z[k] = z[k] && typeof z[k] === 'object' && !Array.isArray(z[k]) ? { ...z[k], ...v[k] } : v[k]; G.solo = z; duelo = null; fila.length = 0;
    for (const k in lutador) some(lutador[k]); for (const k of QM) pessoa[k].oculto = false;
    for (const k of QU) aloja(k, true); arruma();
  }
  const dados = () => Z();
  function some(b) { Object.assign(b, { oculto: true, caido: true, revistado: true, arena: null, ia: 'ronda', estado: 'livre', acao: null, viu: 0, vida: 1, sangra: 0 }); if (eu.trava === b) eu.trava = null; }
  function arruma() { for (const c of revirar) c.usa = Z().r[c.sala][c.i] ? null : 'achaS'; }

  // ================= os duelos =================
  const armado = k => { const D = MESTRES[k] || RODA[k]; return D.lenda && !Z().v[k] ? novaLendaria(D.lenda) : novoItem(D.reserva || D.arma); };
  function entra(k, x, y, contra) {
    const b = lutador[k], D = MESTRES[k] || RODA[k]; C.ergue(b, x, y, 'luta'); Object.assign(b, { arena: contra, inimigo: true, fraco: false, furia: false, fol: 1, cd: 0.9 + R() * 0.5, pronto: G.t + 0.9, plano: 0, viu: 0, sub: !!eu.sub, ferida: null, st: {}, equil: D.eq, ifr: 0 });
    b.corpo.eq.arma1 = armado(k); b.ang = C.angDe(contra.x - x, contra.y - y); b.dir = C.dirDe(b.ang); pessoa[k].oculto = true; return b;
  }
  const podeLutar = () => !duelo && !eu.carrega && eu.vida > 0.45 && !C.briga();
  function desafia(k) {
    const p = pessoa[k]; duelo = { t: 'mestre', k, l: [], em: G.t, x: p.x, y: p.y }; duelo.l = [entra(k, p.x, p.y, eu)];
    som.alerta(); if (MESTRES[k].comeca) balao(duelo.l[0], MESTRES[k].comeca, 2.4, 0); C.cartaz(MESTRES[k].nome, 'Um contra um');
  }
  function fecha(k, onde = null) { const b = lutador[k], p = pessoa[k]; if (!b.oculto) { Object.assign(p, { x: b.x, y: b.y, ang: b.ang, dir: b.dir, vx: 0, vy: 0, anda: false }); } if (onde) Object.assign(p, onde); p.volta = MESTRES[k] ? C.perto(MESTRES[k].onde.x, MESTRES[k].onde.y) : null; some(b); p.oculto = false; return p; }
  const respira = () => { eu.vida = Math.max(0.3, eu.vida); eu.sangra = Math.min(eu.sangra, 0.12); eu.fol = 0.3; eu.estado = 'dano'; eu.acao = { t: 0, dur: 0.9 }; eu.trava = null; eu.caido = false; eu.bloqueando = false; };
  // alguém chegaria ao chão numa luta destas: ninguém cai de verdade. Devolve verdadeiro quando a queda era daqui
  function caiu(o, por) {
    if (!duelo || !(o === eu || duelo.l.includes(o))) return false;
    if (o === eu && por && por !== eu && !duelo.l.includes(por)) { encerra(); return false; }   // foi outra coisa que derrubou você: a luta acabou, a queda é de verdade
    const d = duelo; duelo = null; G.lento = Math.max(G.lento || 0, 0.7); som.quebra();
    if (d.t === 'mestre') {
      const D = MESTRES[d.k], z = Z(); z.d[d.k] = G.dia;
      if (o === eu) { respira(); const p = fecha(d.k); aviso(D.nome + ' para o golpe no último dedo.', 2.6); C.fato('duelo_perdeu'); depois(() => abreFala(p.nome, D.ganhei), 1100); }
      else { const p = fecha(d.k), nova = !z.v[d.k]; if (nova) z.v[d.k] = G.dia; C.treina('resist', 0.6); C.fato('duelo_venceu', { x: 1.2 }); C.mudaFama('moradores', nova ? 0.08 : 0.01);
        depois(() => abreFala(p.nome, nova ? D.perdi : ['Outra vez no chão. Eu já estou gostando da vista.'].slice(0, d.k === 'calado' ? 0 : 1).concat(d.k === 'calado' ? ['(Ele abaixa a cabeça, e sorri.)'] : [])), 1100);
        if (nova) { som.achou(); C.daIt(D.lenda ? novaLendaria(D.lenda) : novoItem(D.premio)); C.lembra('Venci ' + (D.ela ? 'a ' : 'o ') + D.nome + ' num duelo. ' + (D.lenda ? 'A arma agora é minha.' : D.premio === 'aventalForja' ? 'O avental agora é meu.' : 'O manto agora é meu.')); } }
      return true;
    }
    // a roda: quem caiu perdeu. Com dois contra você, precisam cair os dois
    const z = Z().roda;
    if (o !== eu && d.t === 'roda' && d.l.length > 1) { d.l = d.l.filter(b => b !== o); const p = fecha(o.papel, canto(o.papel)); balao(p, RODA[o.papel].perdeu, 2, 0); duelo = d; return true; }
    const venceuEu = d.t === 'roda' && o !== eu, quem = d.t === 'ver' ? d.l.find(b => b !== o).papel : null; if (o === eu) respira();
    for (const b of [...d.l]) { const p = fecha(b.papel, d.t === 'ver' || true ? canto(b.papel) : null); balao(p, b === o ? RODA[b.papel].perdeu : RODA[b.papel].venceu, 2.4, 0); }
    if (d.t === 'roda') { z[venceuEu ? 'g' : 'p']++; if (venceuEu) { C.treina('resist', 0.25); C.fato('roda_venceu'); } }
    const ganhou = d.t === 'ver' ? quem === d.em1 : venceuEu;
    for (const p of PLATEIA) if (!p.oculto) balao(p, um(ganhou ? ['Êêê!', 'Paga! Paga!', 'Eu sabia!', 'Que mão!'] : ['Ih...', 'Perdi o jantar.', 'Outra! Outra!', 'Eu avisei.']), 1.8, 0);
    if (ganhou && d.paga) { eu.corpo.cunhas += d.paga; som.moeda(); }
    depois(() => abreFala('Rufino', [ganhou ? um(['Pagou, pagou! Aqui está, contado duas vezes.', 'Eu só perco com você. Toma.', 'Bonito! Caro, mas bonito.']) : um(['A casa agradece.', 'Acontece com os bons. Com os ruins, mais.', 'Amanhã a sorte acorda do outro lado.'])]), 1200);
    return true;
  }
  const canto = k => ({ x: ARENA.x + (k === 'tamanco' ? -70 : 70), y: ARENA.y - 150, ang: 0, dir: 0 });
  function encerra(diz) { const d = duelo; if (!d) return; duelo = null; for (const b of [...d.l]) { const p = fecha(b.papel, RODA[b.papel] ? canto(b.papel) : null); if (diz && d.t === 'mestre') balao(p, MESTRES[d.k].fugiu, 2.6, 0); } if (d.t === 'mestre') Z().d[d.k] = G.dia; else if (diz) aviso(d.t === 'ver' ? 'Você deixou a roda. A aposta ficou.' : 'Você saiu da roda. A aposta ficou.', 2.6); }
  const emDuelo = () => !!duelo;
  function falaMestre(c) {
    const k = c.mk, D = MESTRES[k], z = Z(), hoje = z.d[k] === G.dia; if (hoje) return abreFala(D.nome, k === 'calado' ? ['(Ele aponta para o sol. Outro dia.)'] : ['Uma por dia. O corpo cobra depois.']);
    abreFala(D.nome, z.v[k] || z.viu[k] ? D.de : D.oi, () => escolhas(D.nome, [{ txt: 'Aceitar o duelo', off: !podeLutar(), porque: 'Assim, machucado, não.', f: () => desafia(k) }, { txt: 'Hoje não', f: () => {} }])); z.viu[k] = 1;
  }

  // ================= a luta de aposta =================
  const aberta = () => { const h = hora(); return h >= 20 || h < 4; };
  const restam = () => { const z = Z().roda, n = noiteDe(); if (z.dia !== n) { z.dia = n; z.n = 0; } return 4 - z.n; };
  const noiteDe = () => (hora() < 12 ? G.dia - 1 : G.dia);
  function falaRufino() {
    const N0 = 'Rufino'; if (restam() <= 0) return abreFala(N0, ['Por hoje chega. Osso também dorme.', 'Amanhã, depois que escurecer.']);
    const quanto = (txt, f, k) => abreFala(N0, [txt], () => escolhas(N0, [[10, 'Dez cunhas'], [30, 'Trinta cunhas'], [80, 'Oitenta cunhas']].map(([n, t]) => ({ txt: t, info: 'paga ' + Math.round(n * k), off: eu.corpo.cunhas < n, f: () => { eu.corpo.cunhas -= n; som.moeda(); f(n, Math.round(n * k)); } })).concat([{ txt: 'Deixa para lá', f: falaRufino }])));
    const luta = (l, k) => quanto(l.length > 1 ? 'Os dois? Ao mesmo tempo? ...Quanto?' : 'Você contra ' + (RODA[l[0]].ela ? 'a ' : 'o ') + RODA[l[0]].nome + '. Quanto você põe em você?', (n, paga) => abre('roda', l, { paga }), k);
    abreFala(N0, [um(['Chega, chega! Aqui ninguém morre, só passa vergonha.', 'Entrar na roda ou apostar em quem entra?', 'Regra só tem uma: quem senta, perdeu.'])], () => escolhas(N0, [
      { txt: 'Entrar contra o Tamanco', off: !podeLutar(), porque: 'Assim, machucado, não.', f: () => luta(['tamanco'], RODA.tamanco.paga) }, { txt: 'Entrar contra a Faísca', off: !podeLutar(), porque: 'Assim, machucado, não.', f: () => luta(['faisca'], RODA.faisca.paga) },
      { txt: 'Entrar contra os dois', off: !podeLutar(), porque: 'Assim, machucado, não.', f: () => luta(['tamanco', 'faisca'], 4) },
      { txt: 'Apostar em quem luta', off: !!duelo, f: () => abreFala(N0, ['Tamanco e Faísca. Em quem?'], () => escolhas(N0, [...QR.map(q => ({ txt: RODA[q].nome, f: () => quanto('Quanto?', (n, paga) => abre('ver', ['tamanco', 'faisca'], { paga, em1: q }), 1.8) })), { txt: 'Deixa para lá', f: falaRufino }])) }, tchau]));
  }
  function abre(t, l, ex) {
    Z().roda.n++; duelo = { t, l: [], em: G.t, x: ARENA.x, y: ARENA.y, ...ex };
    if (t === 'roda') { Object.assign(eu, { x: ARENA.x, y: ARENA.y + 110, vx: 0, vy: 0, dir: 4, ang: Math.PI, trava: null }); duelo.l = l.map((k, i) => entra(k, ARENA.x + (l.length > 1 ? (i ? 110 : -110) : 0), ARENA.y - 70, eu)); }
    else { duelo.l = l.map((k, i) => entra(k, ARENA.x + (i ? 110 : -110), ARENA.y, eu)); duelo.l[0].arena = duelo.l[1]; duelo.l[1].arena = duelo.l[0]; duelo.l.forEach((b, i) => { b.ang = i ? -1.57 : 1.57; b.dir = C.dirDe(b.ang); }); }
    som.alerta(); for (const b of duelo.l) if (R() < 0.7) balao(b, um(RODA[b.papel].diz), 2.2, 0);
  }

  // ================= os bichos =================
  function aloja(k, ja = false) { const f = unico[k], b = Z().b[k], t = TOCA[k][b.i % 4]; if (!f) return; if (b.morto) { Object.assign(f, { morto: true, caido: true, oculto: true, ia: 'morto', morreuDia: 1e9 }); return; } f.casa = C.perto(t.x, t.y); if (ja || !f.anda) Object.assign(f, { x: f.casa.x, y: f.casa.y, ia: 'ronda', vida: 1, morto: false, caido: false, oculto: false, estado: 'livre', acao: null, sumiu: 0, raivou: false, uivou: 0, s1: 0, s2: 0 }); }
  const vivo = k => unico[k] && !Z().b[k].morto;
  // rastro: pegadas grandes que saem da toca para quatro lados. Quem as segue no sentido contrário acha o dono
  const PEGADAS = {};
  function pegadas(k) {
    const b = Z().b[k], id = b.i + '/' + b.dia; if (PEGADAS[k] && PEGADAS[k].id === id) return PEGADAS[k].l; const l = [], t = TOCA[k][b.i % 4], h = n => { const q = Math.sin(n * 91.7 + b.i * 17.3 + b.dia) * 43758.5; return q - Math.floor(q); };
    for (let j = 0; j < 4; j++) { let a = j * 1.571 + h(j) * 0.9, x = t.x, y = t.y; for (let i = 0; i < 30; i++) { a += (h(i * 7 + j) - 0.5) * 0.36; x += Math.cos(a) * 92; y += Math.sin(a) * 64; if (i > 2) l.push({ x: Math.round(x - Math.sin(a) * (i % 2 ? 15 : -15)), y: Math.round(y + Math.cos(a) * (i % 2 ? 10 : -10)), a, f: 1 - i / 34 }); } }
    PEGADAS[k] = { id, l }; return l;
  }
  function desenhaChao(g, visivel) {
    if (eu.sub) return;
    for (const k of QU) if (vivo(k)) { const t = TOCA[k][Z().b[k].i % 4]; if (Math.abs(t.x - eu.x) > 5000 || Math.abs(t.y - eu.y) > 4200) continue; for (const p of pegadas(k)) if (visivel(p)) { g.save(); g.translate(p.x, p.y); g.rotate(p.a); g.scale(1, 0.72); g.globalAlpha = 0.16 + p.f * 0.24; g.fillStyle = k === 'cinzento' ? '#241a18' : k === 'nevoa' ? '#22301e' : '#5a3a22';
      g.beginPath(); g.ellipse(-3, 0, 11, 10, 0, 0, 6.283); for (const [u, v] of [[9, -10], [14, -3.5], [14, 3.5], [9, 10]]) { g.moveTo(u + 4, v); g.ellipse(u, v, 4.6, 3.2, 0, 0, 6.283); } g.fill(); g.restore(); } }
    if (Math.abs(ARENA.x - eu.x) < 2200 && Math.abs(ARENA.y - eu.y) < 1700) desenhaRoda(g);
  }
  function desenhaRoda(g) {   // riscada na areia, com pedras em volta e um cordão
    const { x, y, r } = ARENA; g.save(); g.translate(x, y); g.scale(1, 0.6); g.fillStyle = 'rgba(120,72,40,.16)'; g.beginPath(); g.arc(0, 0, r, 0, 6.283); g.fill(); g.lineWidth = 5; g.strokeStyle = 'rgba(92,52,28,.5)'; g.stroke(); g.lineWidth = 2; g.strokeStyle = 'rgba(92,52,28,.35)'; g.beginPath(); g.arc(0, 0, r - 26, 0, 6.283); g.stroke(); g.restore();
    for (let i = 0; i < 34; i++) { const a = i / 34 * 6.283, q = Math.sin(i * 12.9) * 0.5 + 0.5, px = Math.round(x + Math.cos(a) * (r + 6 + q * 6)), py = Math.round(y + Math.sin(a) * (r + 6 + q * 6) * 0.6), w = 9 + Math.round(q * 7); g.fillStyle = 'rgba(70,40,24,.35)'; g.fillRect(px - w / 2 + 1, py + 3, w, 3); g.fillStyle = '#7a6250'; g.fillRect(px - w / 2, py - 5, w, 8); g.fillStyle = '#a08870'; g.fillRect(px - w / 2 + 1, py - 5, w - 3, 3); }
    g.fillStyle = 'rgba(120,30,20,.28)'; for (let i = 0; i < 9; i++) g.fillRect(Math.round(x + Math.sin(i * 51.3) * r * 0.7), Math.round(y + Math.cos(i * 37.1) * r * 0.4), 4 + i % 3 * 3, 2);
  }
  const TOCHAS = [[-1, -0.12], [1, -0.12], [-0.6, -0.84], [0.6, -0.84], [-0.72, 0.74], [0.72, 0.74]].map(([u, v]) => ({ x: Math.round(ARENA.x + u * (ARENA.r + 40)), y: Math.round(ARENA.y + v * (ARENA.r + 40) * 0.6) }));
  function luzes(l) { if (aberta() && !eu.sub && Math.abs(ARENA.x - eu.x) < 2400) for (const t of TOCHAS) l.push({ x: t.x, y: t.y - 84, h: 84, r: 330 * (1 + Math.sin(G.t * 11 + t.x) * 0.03), r0: 330, cor: [255, 160, 70], chama: true }); if (vivo('cinzento')) { const f = unico.cinzento; if (!f.oculto && dist(f, eu) < 1800) l.push({ x: f.x, y: f.y - 70, h: 70, r: 210, cor: [255, 110, 40] }); } for (const b of brasas) l.push({ x: b.x, y: b.y - 8, h: 8, r: 90, cor: [255, 120, 40] }); }
  function lista(visivel) {   // o que entra na fila de desenho, por ordem de y
    const l = []; if (!eu.sub && Math.abs(ARENA.x - eu.x) < 2200) for (const t of TOCHAS) if (visivel(t)) l.push({ x: t.x, y: t.y, elo: g => { g.fillStyle = '#2a1a10'; g.fillRect(t.x - 4, t.y - 82, 8, 84); g.fillStyle = '#6a4a2c'; g.fillRect(t.x - 3, t.y - 80, 4, 80); g.fillStyle = '#3a2a22'; g.fillRect(t.x - 7, t.y - 92, 14, 14); if (aberta()) for (let i = 0; i < 5; i++) { const q = Math.sin(G.t * 9 + i * 1.7 + t.x) * 3; g.fillStyle = ['#ffd860', '#ff9a30', '#ff7a28', '#ffb040', '#fff0b0'][i]; g.fillRect(Math.round(t.x - 6 + i * 2.4 + q * 0.4), Math.round(t.y - 100 - (i % 3) * 7 + q), 6 - i % 3, 12 - i % 3 * 2); } } });
    for (const p of C.paredes()) if (visivel(p)) l.push({ x: p.x, y: p.y + 1, elo: g => desenhaParede(g, p.x, p.y) }); return l;
  }
  const brasas = [];
  function fera(f, dt) {   // o jeito de cada um, por cima do corpo comum de bicho grande
    const k = f.fera; if (!UNICOS[k] || f.caido || f.oculto && !f.sumiu) return false; const d = dist(f, eu), luta = f.ia === 'luta' && !eu.sub;
    if (k === 'avo' && luta && !f.uivou) { f.uivou = G.t; som.em(f.x).uivo?.(); let n = 0; for (const o of C.feras) if (o.fera === 'hiena' && !o.caido && n < 3 && dist(o, f) < 3400) { n++; const a = R() * 6.283; if (!C.naTela(o) && dist(o, eu) > 1100) { o.x = f.x + Math.cos(a) * 900; o.y = f.y + Math.sin(a) * 600; } o.casa = { x: f.x, y: f.y }; o.ia = 'luta'; o.raiva = G.t + 20; o.neta = true; } }
    if (k === 'nevoa') {
      if (f.sumiu) { f.sumiu -= dt; f.vx = f.vy = 0; if (f.sumiu <= 0) { f.sumiu = 0; const a = eu.ang + Math.PI, q = C.perto(eu.x + Math.sin(a) * 230, eu.y + Math.cos(a) * 150); Object.assign(f, { x: q.x, y: q.y, oculto: false, ifr: 0, cd: 0.35, ia: 'luta' }); fumaca(f, 26); som.em(f.x).rosna?.(); } return true; }
      if (luta && (f.vida < 0.66 && !f.s1 || f.vida < 0.33 && !f.s2)) { f[f.s1 ? 's2' : 's1'] = 1; fumaca(f, 34); Object.assign(f, { oculto: true, sumiu: 1.7, estado: 'livre', acao: null }); if (eu.trava === f) eu.trava = null; aviso('Ela some no mato. O mato para de mexer.', 2); return true; }
    }
    if (k === 'cinzento') { if (f.estado === 'morde' && f.acao && C.naTela(f)) { f.brT = (f.brT || 0) - dt; if (f.brT <= 0) { f.brT = 0.09; brasas.push({ x: f.x + (R() - 0.5) * 50, y: f.y + (R() - 0.5) * 24, t: 4 }); } } if (C.naTela(f) && R() < dt * 9) G.poeira.push({ x: f.x + (R() - 0.5) * 90, y: f.y - 60 - R() * 50, vx: (R() - 0.5) * 16, vy: -30 - R() * 40, t: 0, v: 0.7, tam: 2, c: [255, 130, 50] }); }
    return false;
  }
  const fumaca = (f, n) => { for (let i = 0; i < n; i++) G.poeira.push({ x: f.x + (R() - 0.5) * 120, y: f.y - R() * 90, vx: (R() - 0.5) * 90, vy: -10 - R() * 30, t: 0, v: 0.5 + R() * 0.6, tam: 3 + (R() * 3 | 0), c: [92, 116, 74] }); };
  function matou(f) {   // chamado por caiFera
    const k = f.fera; if (!UNICOS[k]) return; const b = Z().b[k]; b.morto = G.dia; for (const [id, n] of UNICOS[k].larga) C.larga(id, n, f.x + (R() - 0.5) * 80, f.y + 10 + R() * 20); C.lembra(UNICOS[k].fim); C.fato('unico', { x: 1.3 }); C.mudaFama('moradores', 0.1);
    for (const o of C.feras) if (o.neta) { o.neta = false; o.ia = 'foge'; o.de = eu; o.fraco = true; o.vida = Math.min(o.vida, 0.24); }
  }
  // os outros bichos saem da frente deles; e quem veste o couro da Avó não é incomodado por bicho comum
  function medo(f) { if (UNICOS[f.fera] || !f.inimigo || f.neta) return null; for (const k of QU) if (vivo(k) && !unico[k].oculto && Math.abs(unico[k].x - f.x) < 900 && dist(unico[k], f) < 900) return unico[k]; return null; }
  const manso = f => veste('couroVelho') && !C.grande(f) && !UNICOS[f.fera] && !(f.vida < 0.999);

  // ================= os lugares fechados =================
  function abreCofre(c) {
    const k = c.sala, z = Z(), P = COFRES_SOLO[k], entraJa = () => { if (!z.c[k]) { z.c[k] = G.dia; C.lembra({ can: 'Desci de corda num poço seco dos Cânions. Embaixo tinha uma casa.', sal: 'Abri uma porta de ferro no meio do sal.', cin: 'Entrei num túnel das Cinzas só com o lampião.', ver: 'Mergulhei numa escada, no Verde, e saí do outro lado.' }[k]); } C.entraCasa(P.casa); };
    const nao = () => { som.nao(); aviso(PEDE[k][1], 4); };
    if (k === 'can') { if (!z.c.can && !conta(bolsa(), 'cordaGancho')) return nao(); if (C.pesado()) { som.nao(); return aviso('Com esse peso todo a corda não aguenta.', 2.6); } som.cata(); return C.quieto(c, z.c.can ? 1.2 : 2.6, entraJa); }
    if (k === 'sal') { if (z.c.sal) return entraJa(); if (!conta(bolsa(), 'gazuas')) return nao(); z.trinco = z.trinco || 0; return C.gazua(c, () => { z.trinco++; if (z.trinco >= 3) { som.achou(); entraJa(); } else aviso(z.trinco === 1 ? 'Um trinco cede. Faltam os outros.' : 'O segundo. Só mais um.', 2.4); }); }
    if (k === 'cin') { if (!eu.corpo.lampiaoAceso) return nao(); return entraJa(); }
    if (eu.fol < 0.95 || C.pesado() || C.maquina() && !z.c.ver && R() < 0) { som.nao(); return aviso(C.pesado() ? 'Com esse peso você desce, mas não volta.' : 'Respira primeiro. Você precisa do fôlego inteiro.', 3); }
    if (C.nivel('resist') < 4 && !z.c.ver) { som.nao(); eu.fol = 0.1; som.bebe(); return aviso('Você mergulha, conta até vinte, e volta engasgando. Falta peito. Um corpo mais resistente chegaria.', 4.5); }
    som.bebe(); return C.quieto(c, 1.6, () => { eu.fol = 0.05; eu.corpo.lampiaoAceso = false; entraJa(); aviso('Ar. Parado, velho, mas é ar.', 2.6); });
  }
  function revira(c) { C.quieto(c, 1.5, () => { const z = Z(); if (z.r[c.sala][c.i]) return; const [id, n, txt] = DENTRO[c.sala][c.i]; z.r[c.sala][c.i] = G.dia; c.usa = null; som.achou(); if (id === 'cunha') { eu.corpo.cunhas += n; som.moeda(); } else for (let i = 0; i < (ITENS[id].tipo === 'roupa' ? 1 : 1); i++) C.da(id, n); aviso(txt, 4.5); }); }

  // ================= os encaixes da arma =================
  function opEncaixe(onde, volta) {   // onde: 'bento', 'forja' ou a própria bancada
    const it = eu.corpo.eq.arma1; if (!aceita(it)) return null; const tem = Object.keys(ENCAIXES).filter(id => conta(bolsa(), id) > 0 && !(it.enc || []).includes(ENCAIXES[id].k)); if (!tem.length && !(it.enc || []).length) return null;
    const custo = onde ? 45 : 0, cheio = (it.enc || []).length >= 3;
    return { txt: 'Encaixar uma peça na arma da mão', info: cheio ? 'já tem três' : (it.enc || []).length ? ['', 'tem uma', 'tem duas'][it.enc.length] : '', off: cheio || !tem.length, porque: cheio ? 'Não cabe mais nada nela.' : 'Você não tem nada que sirva.', f: () => escolhas(onde || 'Bancada', [
      ...tem.map(id => ({ txt: ITENS[id].nome, info: ENCAIXES[id].diz + (custo ? ', ' + custo + ' cunhas' : ''), icone: id, off: custo > eu.corpo.cunhas || !onde && !C.sabeForja(), porque: custo > eu.corpo.cunhas ? 'Faltam cunhas.' : 'Você ainda não sabe mexer nisto. O Bento sabe.', f: () => { eu.corpo.cunhas -= custo; tira(bolsa(), id, 1); it.enc = [...(it.enc || []), ENCAIXES[id].k]; C.passaTempo(60); som.forja(); C.treina('forja', onde ? 0 : 0.5); aviso(um(['Encaixou como se sempre tivesse estado ali.', 'Duas batidas, um pouco de cobre, e a peça virou parte dela.']), 3.4); volta && depois(volta, 60); } })),
      { txt: 'Deixar como está', f: () => volta && volta() }]) };
  }
  // os anéis na arma: três faixas no meio do desenho, na cor de cada peça
  const PINTADO = new Map();
  function pintaEncaixe(g, NQ, chave, enc, x, y) {
    if (!NQ) return; const k = chave + enc.join(''); let c = PINTADO.get(k);
    if (!c) {
      const [sx, sy, w, h] = NQ.r; c = document.createElement('canvas'); c.width = w; c.height = h; const q = c.getContext('2d', { willReadFrequently: true }); q.drawImage(NQ.img, sx, sy, w, h, 0, 0, w, h); const D = q.getImageData(0, 0, w, h), d = D.data; let n = 0, mx = 0, my = 0;
      for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) if (d[(j * w + i) * 4 + 3] > 90) { n++; mx += i; my += j; } mx /= n || 1; my /= n || 1; let a = 0, b = 0, e = 0;
      for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) if (d[(j * w + i) * 4 + 3] > 90) { const u = i - mx, v = j - my; a += u * u; b += u * v; e += v * v; } const t = 0.5 * Math.atan2(2 * b, a - e), ux = Math.cos(t), uy = Math.sin(t), L = Math.sqrt(Math.max(a, e, 1) / (n || 1)) * 3.4, lug = [[0], [-0.09, 0.09], [-0.17, 0, 0.17]][enc.length - 1], m = Math.max(2.2, L * 0.032);
      const O = new Uint8ClampedArray(d.length); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const p = (j * w + i) * 4; if (d[p + 3] < 90) continue; const s = (i - mx) * ux + (j - my) * uy, qi = lug.findIndex(z => Math.abs(s - z * L) < m); if (qi < 0) continue; const cor = POR_K[enc[qi]].cor[d[p] + d[p + 1] + d[p + 2] > 330 || (i + j) % 3 === 0 ? 0 : 1]; O[p] = parseInt(cor.slice(1, 3), 16); O[p + 1] = parseInt(cor.slice(3, 5), 16); O[p + 2] = parseInt(cor.slice(5, 7), 16); O[p + 3] = 255; }
      D.data.set(O); q.putImageData(D, 0, 0); PINTADO.set(k, c); if (PINTADO.size > 400) PINTADO.delete(PINTADO.keys().next().value);
    }
    g.drawImage(c, x + NQ.dx, y + NQ.dy, NQ.w, NQ.h);
  }

  // ================= a parede de troféus =================
  const sombraDe = new Map();
  function sombra(id) { let c = sombraDe.get(id); if (!c) { const i = ICONE[id]; if (!i) return null; c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const q = c.getContext('2d'); q.drawImage(i, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = '#1c100a'; q.fillRect(0, 0, c.width, c.height); sombraDe.set(id, c); } return c; }
  function desenhaParede(g, x, y) {
    const q = (cor, ...r) => { g.fillStyle = cor; g.fillRect(...r); }; q('#2a1a14', x - 90, y - 99, 180, 80); q('#7a5230', x - 88, y - 97, 176, 76);   // a tábua, igual em casa e na base
    for (let i = 0; i < 4; i++) { q('#8c6238', x - 88, y - 97 + i * 19, 176, 2); q('#5a3a22', x - 88, y - 80 + i * 19, 176, 2); q('#6a4628', x - 60 + i * 37, y - 90 + i * 19, 26, 1); }
    PAREDE.forEach((_, i) => { const tem = Z().par[i], id = tem ? desIt(tem).id : iconeDe(i); if (!id || !ICONE[id]) return; const im = tem ? ICONE[id] : sombra(id), w = im.width || 16, h = im.height || 16, k = Math.min(23 / w, 32 / h, 2), px = x - 72 + (i % 6) * 29, py = y - 78 + (i / 6 | 0) * 38; g.globalAlpha = tem ? 1 : 0.5; g.imageSmoothingEnabled = k < 1; g.drawImage(im, Math.round(px - w * k / 2), Math.round(py - h * k / 2), Math.round(w * k), Math.round(h * k)); g.imageSmoothingEnabled = false; g.globalAlpha = 1; });
  }
  function parede() {
    const z = Z(), volta = () => depois(parede, 40), P = 'Parede de troféus', tenho = Object.keys(z.par), l = [];
    for (const e of bolsa().l) for (let i = 0; i < PAREDE.length; i++) if (!z.par[i] && cabe(i, e.it) && !l.some(o => o.uid === e.it.uid)) l.push({ uid: e.it.uid, txt: 'Pendurar: ' + nomeIt(e.it), icone: e.it.id, f: () => { z.par[i] = serIt(e.it); bolsa().l = bolsa().l.filter(q => q !== e); som.larga?.(); som.cata(); volta(); } });
    for (const i of tenho) { const it = desIt(z.par[i]); l.push({ txt: 'Tirar: ' + nomeIt(it), icone: it.id, f: () => { delete z.par[i]; C.daIt(it); som.cata(); volta(); } }); }
    if (!l.length) return abreFala(P, ['Doze pregos. Embaixo de cada um, a madeira mais escura, no feitio do que devia estar ali.']); escolhas(P, [...l, { txt: 'Só olhar', f: () => {} }]);
  }

  // ================= andar só, e o que as peças fazem =================
  const veste = (id, o = eu) => { const c = o.corpo; return !!c && ['tronco', 'pernas', 'pes', 'cabeca'].some(s => c.eq[s] && c.eq[s].id === id && (c.eq[s].gasto || 0) < 0.95); };
  const so = () => !C.companhia().length;
  const visto = () => (so() ? 0.78 : 1) * (veste('mantoLuas') && C.escuro() ? 0.5 : 1);   // de que distância os outros reparam em você
  const firme = o => (o === eu || o?.nosso) && veste('aventalForja', o) || !!(o.arena && o.jeito && o.jeito.firme);
  const cansa = () => (veste('botasVento') && !C.briga() ? 0.25 : 1);
  const sede = () => (veste('chapeuSal') && !eu.sub && !C.escuro() ? 0.6 : 1);
  const perna = () => (veste('perneira') ? 0.15 : 1);
  function emboscada(l) { if (!so() || Z().avisou > G.t || !l.length) return; Z().avisou = G.t + 180; aviso(um(['Os pássaros calaram. Tem gente ali na frente.', 'Pegada fresca, atravessando a estrada. Mais de uma.', 'Um brilho, longe, onde não devia ter brilho.']), 3.4); }
  function boato() {
    const l = [...QM.filter(k => !Z().v[k]).map(k => MESTRES[k].boato), ...QU.filter(vivo).map(k => UNICOS[k].boato), !Z().c.can && 'Nos Cânions tem um poço seco que não é poço. Jogaram um balde, o balde pousou em madeira.', !Z().c.sal && 'Lá no norte do sal tem uma porta de ferro sem casa. Três trincos. Meu tio foi com uma gazua só.', !Z().c.cin && 'Nas Cinzas, perto do trilho, tem um túnel que come luz de vela. Diz que lampião aguenta.', !Z().c.ver && 'No Verde há uma escada que desce para dentro da água. Quem mergulha conta que ela sobe de novo.', 'No Ponto Final, depois que escurece, o Rufino risca uma roda no chão. Leva cunha.'].filter(Boolean); return um(l);
  }
  function comenta() {   // a rua fala de quem anda só e do que já fez
    const z = Z(), v = Object.keys(z.v).length, mortos = QU.filter(k => z.b[k].morto).length, l = [];
    if (so()) l.push('Sozinho no mundo? Coragem ou falta de amigo.', 'Lá vem quem anda sem ninguém.', 'Vai só? Leva água por dois.');
    if (v) l.push('É essa pessoa. A do duelo.', 'Diz que um dos mestres sentou no chão.'); if (v >= 4) l.push('Os quatro. Venceu os quatro.'); if (mortos) l.push('Olha o que matou o bicho grande.', 'Eu vi a pegada daquilo. E isso aí matou.'); if (z.roda.g >= 3) l.push('Vi na roda do Rufino. Perdi vinte cunhas por sua causa.'); return um(l);
  }

  // ================= o passo =================
  function passo(dt) {
    const z = Z(); if (!z) return;
    for (let i = fila.length - 1; i >= 0; i--) if (G.t >= fila[i][0] && !G.fala) { const [[, f]] = fila.splice(i, 1); f(); break; }
    for (let i = brasas.length - 1; i >= 0; i--) { const b = brasas[i]; b.t -= dt; if (b.t <= 0) { brasas.splice(i, 1); continue; } if (R() < dt * 6) G.poeira.push({ x: b.x + (R() - 0.5) * 14, y: b.y - 4, vx: (R() - 0.5) * 8, vy: -26 - R() * 20, t: 0, v: 0.45, tam: 2, c: [255, 140, 50] }); if (!eu.caido && Math.abs(b.x - eu.x) < 24 && Math.abs(b.y - eu.y) < 16 && !(eu.ifr > 0)) { eu.vida -= dt * 0.05; if (eu.vida <= 0) C.derruba(eu, unico.cinzento); } }
    if (duelo) {
      const d = duelo; for (const b of d.l) { b.ia = 'luta'; b.viu = 0; if (b.arena && b.arena.oculto && b.arena !== eu) b.arena = d.l.find(o => o !== b) || eu; prende(b, d); }
      if (eu.sub !== !!d.l[0].sub || eu.caido || G.evento || Math.hypot(eu.x - d.x, eu.y - d.y) > (d.t === 'mestre' ? 1000 : 620)) encerra(true);
      else if (d.t === 'ver' && G.t - d.em > 90) { const b = d.l.reduce((a, c) => (a.vida < c.vida ? a : c)); caiu(b, d.l.find(o => o !== b)); }   // ninguém cede: o juiz decide por quem está pior
    }
    // a roda abre e fecha com a noite, sem ninguém aparecer na sua frente
    const ab = aberta(), perto = !eu.sub && Math.hypot(ARENA.x - eu.x, ARENA.y - eu.y) < 1500; if (rufino.oculto === ab && (!perto || !C.naTela(rufino)) && !duelo) { for (const p of [rufino, ...PLATEIA, pessoa.tamanco, pessoa.faisca]) p.oculto = !ab; for (const k of QR) if (ab) Object.assign(pessoa[k], canto(k)); }
    if (perto && ab && !eu.sub) { olha(rufino, eu, 260); if (duelo && duelo.t !== 'mestre') { const a = duelo.l[0]; for (const p of PLATEIA) olha(p, a, 900); if (R() < dt * 0.5) balao(um(PLATEIA), um(['Bate!', 'Na perna!', 'Vai, vai!', 'Levanta essa mão!', 'Uuuh!', 'Agora!']), 1.3, 0); } }
    for (const k of QM) { const p = pessoa[k]; if (p.oculto || Math.abs(p.x - eu.x) > 1600) continue; olha(p, eu, 330); if (p.volta && !G.falando(p) && !C.briga()) { const dx = p.volta.x - p.x, dy = p.volta.y - p.y, q = Math.hypot(dx, dy); if (q < 8) { p.volta = null; p.anda = false; p.vx = p.vy = 0; } else { C.anda(p, dx / q * 58, dy / q * 45, dt); C.move(p, dt); } } }
    tFera -= dt; if (tFera <= 0) { tFera = 1; cheiro(); if (so() && !eu.sub && !C.briga() && !eu.correndo) emboscada(C.hostis().filter(b => { const d = dist(b, eu); return d > 620 && d < 1150; })); }
    if ((z.conte -= dt) <= 0) { z.conte = 40 + R() * 60; if (!eu.sub && !C.briga()) { const p = gente.find(p => p.npc && !p.oculto && !p.caido && !p.nosso && !p.contratado && !p.solo && dist(p, eu) < 260 && C.cidade(p) && !G.falando(p)), t = p && comenta(); if (t) balao(p, t, 2.6, 0); } }
  }
  let tFera = 1;
  const olha = (p, o, r) => { if (dist(p, o) < r && !p.anda) { p.ang = C.angDe(o.x - p.x, o.y - p.y); p.dir = C.dirDe(p.ang); } };
  function prende(b, d) { if (d.t === 'mestre') return; const dx = b.x - ARENA.x, dy = (b.y - ARENA.y) / 0.6, q = Math.hypot(dx, dy); if (q > ARENA.r - 14) { b.x = ARENA.x + dx / q * (ARENA.r - 14); b.y = ARENA.y + dy / q * (ARENA.r - 14) * 0.6; } }
  function cheiro() {   // perto de um deles, o mundo avisa antes: um som, o cachorro, o silêncio
    if (eu.sub || C.briga()) return; const z = Z(); for (const k of QU) if (vivo(k)) { const d = dist(unico[k], eu); if (d > 2100 || d < 700 || z['s' + k] > G.t) continue; z['s' + k] = G.t + 240; const c = C.cao();
      aviso(c ? 'O Biscoito encosta na sua perna e não sai de perto.' : { avo: 'Uma hiena passa correndo por você. Ela não estava atrás de você.', nevoa: 'As cigarras param, todas de uma vez.', cinzento: 'O chão está morno, e faz horas que o sol não bate aqui.' }[k], 3.6); }
  }
  function dia() {   // de tempos em tempos eles trocam de toca, nunca com você por perto
    const z = Z(); for (const k of QU) { const b = z.b[k], f = unico[k]; if (!b.morto && G.dia - b.dia >= 6 && dist(f, eu) > 3500) { b.i = (b.i + 1 + (R() * 3 | 0)) % 4; b.dia = G.dia; aloja(k, true); } else if (!b.morto && f.ia !== 'luta' && dist(f, eu) > 2600) aloja(k, true); }
    if (duelo) encerra();
  }
  const pula = () => { encerra(); };
  function rotulo(c) { if (c.solo) return 'Falar com ' + (c.solo === 'rufino' ? 'o Rufino' : (c.ela ? 'a ' : 'o ') + c.nome); if (c.usa === 'cofreS') return Z().c[c.sala] ? { can: 'Descer no poço', sal: 'Entrar pela porta de ferro', cin: 'Entrar no túnel', ver: 'Mergulhar' }[c.sala] : PEDE[c.sala][0]; if (c.usa === 'achaS') return 'Procurar aqui'; if (c.usa === 'paredeCasa') return 'A parede de troféus'; return null; }
  function usa(c) { if (c.usa === 'cofreS') { abreCofre(c); return true; } if (c.usa === 'achaS') { revira(c); return true; } if (c.usa === 'paredeCasa') { parede(); return true; } return false; }
  function fala(c) { if (!c.solo) return false; if (c.solo === 'mestre') falaMestre(c); else if (c.solo === 'rufino') falaRufino(); else abreFala(c.nome, [c.mk === 'tamanco' ? 'Quer lutar? Fala com o Rufino. Eu só bato em quem paga.' : 'Aposta em mim. Ou contra mim. Só não fica aí parado.']); return true; }
  return { comeca, dados, passo, dia, pula, rotulo, usa, fala, caiu, emDuelo, encerra, boato, visto, firme, cansa, sede, perna, so, emboscada, manso, medo, fera, matou, desenhaChao, lista, luzes, opEncaixe, pintaEncaixe, parede, veste, abre, desafia, unico, lutador, pessoa, rufino, plateia: PLATEIA, ARENA, TOCA, portas, aberta, UNICOS, MESTRES, get duelo() { return duelo; } };
}
