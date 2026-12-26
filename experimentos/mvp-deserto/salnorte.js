// Rahal, mini MVP: v65, o norte do Sal Branco. O Farol Tombado (entrar, olhar lá de cima, acender a lamparina) e a Mina Funda
// (três andares cada vez mais escuros, luz que gasta, o que nada debaixo do sal, a parede que cai, quem não quis subir).
// Nada disto é tarefa: sem aviso, sem lista, sem trancar nada. A planta dos dois lugares está em fundo.js; o estado vai em G.funda.
import { LUGARES_NOVOS as N } from './terras.js?v=78';
import { CASAS_FUNDO, PAREDES, PRESO, FRESTA, PE_FAROL } from './fundo.js?v=78';

const NOME = 'Firmino', LATAS = 7, CARGA = { sal: 4, salRosa: 3 }, GRANDE = 5, DURA = 260;   // DURA: segundos de verdade que uma lata de óleo aguenta lá embaixo
export const PROSA_SALNORTE = {
  firmino: [
    ['Escuro? Que escuro? Isto aqui é só dia de olho fechado.'],
    ['Lá em cima tem sol, areia, gente querendo coisa. Aqui tem sal. Sal não quer nada.'],
    ['Eu canto para saber onde fica a parede. Ela responde. Lá fora ninguém respondia.'],
    ['Comi melhor quando as Correntes foram embora. Deixaram a despensa. Levaram os gritos.'],
    ['Uma vez subi até o primeiro andar. Tinha luz no chão. Achei falta de educação e desci.'],
  ],
};
const RECADO = {
  turnos: [['A tábua dos turnos. "Noite: desceram 14, subiram 14." A mesma linha, dia depois de dia.', 'Na última: "desceram 14, subiram 13". Alguém riscou o 13 e escreveu "14 está bom".']],
  ferramentas: [['Uma picareta fincada até a metade na pedra. O cabo está gasto de um lado só.', 'Quem larga uma ferramenta assim não foi embora. Saiu correndo.']],
  sino: [['A tabela do sino. "Um toque: comida. Dois: troca de turno. Três: todo mundo sobe."', 'Embaixo, a carvão, com a mão tremida: "e quatro?"']],
  devagar: [['Letras de um palmo, riscadas a picareta: "PISE DEVAGAR".', 'Embaixo, bem pequeno: "ele não vê. ele escuta."']],
  botas: [['Um par de botas, uma do lado da outra, viradas para a saída.', 'Alguém preferiu continuar descalço.']],
  conta: [['Uma conta na parede: "correram 6. chegaram 2. andou 1. chegou 1."', 'Mais embaixo, outra letra: "então ande".']],
  riscos: [['Riscos de contar dias, de cinco em cinco. Começam tortos e vão ficando bonitos.', 'Os últimos já não contam nada. São só enfeite.']],
  marmita: [['Treze marmitas empilhadas, limpas. Uma décima quarta, ainda quente.']],
};
const LIVRO = [
  ['O livro do faroleiro. "O mar recuou mais um palmo. Acendi assim mesmo. O contrato fala da luz. Não fala do mar."'],
  ['"Três anos sem um barco. Hoje veio um homem a pé, seguindo a luz. Pediu água. Achei que era deboche."'],
  ['"Agora são carroças que vêm. Chamo de barcos, no livro, para não estragar as contas."'],
  ['"A luz não escolhe quem chama. Ontem vieram três com faca. Levaram o relógio. Já não servia para nada, mas era meu."'],
  ['"A torre inclinou. Mandei carta. Resposta: que eu inclinasse o livro."', '"Caiu de noite, devagar, como quem deita. Não quebrei nem um copo. Continuo no posto."'],
];

export function criaSalNorte(C) {
  const { G, eu, gente, cidadaos, dist, R, entre, som, balao, abreFala, escolhas, aviso, conta, tira, guarda, coisas } = C;
  const Z = () => G.funda, bolsa = () => eu.corpo.grade, CASA = id => CASAS_FUNDO.find(c => c.id === id), F = PE_FAROL, FAROL = N.farol, PONTA = { x: FAROL.x + 295, y: FAROL.y - 50 };
  const poe = (id, n = 1) => { const s = guarda(bolsa(), id, n); if (s) C.largaChao(id, s); };
  const casa = () => (eu.sub ? C.casaEm(eu.x, eu.y) : null), andar = () => (casa() || {}).mina || 0, noFarol = () => (casa() || {}).id === 'farolD';
  const daqui = l => coisas.filter(l), VEIO = PAREDES.map((_, i) => coisas.find(c => c.funda === i)), LAMP = daqui(c => c.usa === 'lampF'), ENTULHO = coisas.find(c => c.entulho), SOBE3 = coisas.find(c => c.usa === 'sobeM' && c.de === 3);
  const cheia = i => (PAREDES[i][4] ? GRANDE : CARGA[PAREDES[i][1]]);

  const firmino = C.cid('firmino', NOME, 'andarilho', PRESO[0], PRESO[1], { funda: true, sub: true, arte: 'preso_sal', roupa: { camisa: ['#c8a8a0', 1], cabelo: ['#e8e0dc', 1] }, corpo: C.chapeu(null) }); cidadaos.push(firmino); gente.push(firmino);
  const perdidos = [['perdida_a', 'Gente da caravana', 'carregadora', 'zuleica'], ['perdido_b', 'Gente da caravana', 'caravaneiro', 'andarilho']].map(([id, nome, arte, folha]) => C.cid(id, nome, folha, FAROL.x, FAROL.y, { funda: true, perdido: true, oculto: true, arte, corpo: C.chapeu('lenco') })); cidadaos.push(...perdidos); gente.push(...perdidos);
  const nada = C.fera('nadasal', 47900, 132160, { sub: true });

  // ---------- estado (vai no save) ----------
  // oleo: quanto resta no lampião (0 a 1); v: a carga de cada parede; caiu: dia em que cada uma desabou; tampa: dia em que a escada do fundo fechou (0 = aberta);
  // luz: a noite em que a lamparina foi acesa; veio: a noite em que alguém já chegou por causa dela; pres: algo deixado na porta
  const nova = () => ({ oleo: 1, v: PAREDES.map((_, i) => cheia(i)), caiu: PAREDES.map(() => 0), tampa: 0, luz: 0, veio: 0, pres: 0, latasF: 0, latasM: 0, livro: 0, comeu: 0, sabe: 0, limpou: 0 });
  const abalo = PAREDES.map(() => 0);
  let vista = null, cai = null, desde = 0, bando = null, gota = 0, cantaT = 0, roncoT = 0, lento = 0;
  function comeca(d) {
    const n = nova(); G.funda = d ? { ...n, ...JSON.parse(JSON.stringify(d)) } : n; const z = Z();
    for (const [k, v] of Object.entries(n)) if (typeof z[k] !== typeof v || Array.isArray(v) !== Array.isArray(z[k])) z[k] = v;
    for (const k of ['v', 'caiu']) if (z[k].length !== PAREDES.length) z[k] = n[k];
    if (vista) { eu.oculto = false; C.zoom(vista.zoom); } vista = null; cai = null; if (bando && !bando.bom) for (const b of bando.l) b.cobra = false; bando = null; desde = 0; abalo.fill(0); if (!d) eu.oculto = false;
    for (const p of perdidos) p.oculto = true; Object.assign(firmino, { x: PRESO[0], y: PRESO[1], casa: { x: PRESO[0], y: PRESO[1] }, oculto: false, caido: false });
    arruma();
  }
  function arruma() { const z = Z(); VEIO.forEach((c, i) => { c.carga = z.v[i]; }); ENTULHO.oculto = !z.tampa; SOBE3.usa = z.tampa ? null : 'sobeM'; const a = acesa(); for (const c of LAMP) c.oculto = c.acesa !== a; }
  function dia() {
    const z = Z(); z.v = z.v.map((v, i) => (z.caiu[i] && G.dia - z.caiu[i] < 4 ? 0 : G.dia % (PAREDES[i][1] === 'sal' ? 2 : 4) === 0 ? Math.min(cheia(i), v + 1) : v)); z.caiu = z.caiu.map(d => (d && G.dia - d >= 4 ? 0 : d));
    if (z.tampa && G.dia - z.tampa >= 3) { z.tampa = 0; z.limpou = 1; }   // quem mora lá não gosta de porta fechada
    if (z.luz && z.luz === G.dia - 1 && z.veio !== z.luz && !noFarol()) { z.veio = z.luz; if (R() < 0.55) z.pres = 1; else z.latasF = G.dia; }   // acendeu e foi embora: alguém passou por lá mesmo assim
    abalo.fill(0); arruma();
  }

  // ---------- a luz que gasta ----------
  const FORCA = [1, 1, 0.92, 0.84];
  const raio = () => 260 * (andar() ? FORCA[andar()] * (Z().oleo < 0.22 ? 0.5 + Z().oleo * 2.2 : 1) : 1);
  function poeOleo() { if (conta(bolsa(), 'oleo') < 1) return false; tira(bolsa(), 'oleo', 1); Z().oleo = 1; som.bebe(); return true; }
  function acende() {   // chamado ao acender o lampião da mochila: seco, ele pede óleo
    if (Z().oleo > 0.01) return true; if (poeOleo()) { aviso('Uma lata de óleo no lampião. A chama volta inteira.', 2.5); return true; }
    som.nao(); aviso('O lampião está seco. Falta óleo.', 2.5); return false;
  }
  function gasta(dt) {
    const z = Z(), c = eu.corpo; if (!andar() || !c.lampiaoAceso || !C.tem(c, 'lampiao')) return; const antes = z.oleo; z.oleo = Math.max(0, z.oleo - dt / DURA);
    if (antes >= 0.22 && z.oleo < 0.22) C.sinal('fundaLuz', 'A chama encolhe. O óleo está no fim.');
    if (z.oleo <= 0) { if (poeOleo()) aviso('Você vira a última gota e abre outra lata. A luz volta.', 2.5); else { c.lampiaoAceso = false; som.menu(); aviso('O lampião engasga e apaga.', 2.5); } }
  }
  // ---------- a escuridão ----------
  const escuro = () => (noFarol() ? (acesa() ? 0.3 : C.noite() ? 0.72 : 0.2) : [0, 0.86, 0.96, 1][andar()]), breu = () => [1, 1, 1.12, 1.2][andar()];
  const cor = () => (noFarol() ? (C.noite() && !acesa() ? [150, 156, 196] : [240, 226, 204]) : [null, [172, 164, 158], [138, 128, 130], [132, 106, 112]][andar()]);
  function luzes(l) {
    const a = andar(), de = C.dia();   // de: 0 à noite, 1 de dia
    if (a === 1 && de > 0.1) l.push({ x: 44170, y: 131130, r: 420 * de, cor: [220, 226, 236] }); else if (a) l.push({ x: CASA('mina' + a).entra[0], y: CASA('mina' + a).entra[1] - 60, r: 120, cor: [150, 150, 170] });
    if (a === 3) l.push({ x: 45500, y: 134950, r: 60 + 130 * de, cor: [210, 220, 236] });   // o fio de dia que entra pela fresta
    if (noFarol()) { if (acesa()) l.push({ x: F[0] + 468, y: F[1] - 120, r: 900 + 14 * Math.sin(G.t * 5), cor: [255, 214, 130] }); else if (de > 0.1) for (const dx of [-420, -10, 360]) l.push({ x: F[0] + dx, y: F[1] - 60, r: 300 * de, cor: [230, 226, 210] }); }
    if (!eu.sub && acesa()) l.push({ x: PONTA.x, y: PONTA.y - 40, r: 1000 + 24 * Math.sin(G.t * 3), cor: [255, 210, 120] });
  }

  // ---------- subir e descer ----------
  function desce(c) { const p = CASA('mina' + (c.de + 1)); if (c.de === 2 && Z().tampa) { som.nao(); return aviso('A escada termina em pedra. Lá embaixo desabou.', 3); } C.vai(p.id, p.entra); som.range(); }
  function sobe(c) { if (c.de === 1) return C.sai('mina1'); const q = coisas.find(o => o.usa === 'desceM' && o.de === c.de - 1); C.vai('mina' + (c.de - 1), [q.x, q.y + 44]); som.range(); }
  function fresta(c) {
    if (!eu.agachado) { som.nao(); return aviso('Só passa agachado.', 2); }
    if (c.usa === 'frestaM') { C.sai('mina3', FRESTA); if (!Z().sabe) { Z().sabe = 1; C.lembra('Achei uma rachadura que sai da Mina Funda direto no sal.'); } } else C.vai('mina3', [45490, 135060]);
    som.cascalho(1);
  }
  function entulho() {
    if (!C.tem(eu.corpo, 'picareta')) { som.nao(); return aviso('Pedra até o teto. Com as mãos, não. O ar entra por outro lado.', 3.5); }
    C.cava(ENTULHO, 9, () => { Z().tampa = 0; arruma(); som.cascalho(2); aviso('A última pedra rola. A escada está inteira.', 3); }); eu.acao.gesto = 'pica';
  }

  // onde dão as escadas perto de você, para o chão de lá já estar pintado
  const outroLado = () => coisas.filter(c => (c.usa === 'desceM' || c.usa === 'sobeM' && c.de > 1 || c.usa === 'frestaM') && dist(c, eu) < 900).map(c => { if (c.usa === 'desceM') return CASA('mina' + (c.de + 1)).entra; if (c.usa === 'frestaM') return [FRESTA.x, FRESTA.y]; const q = coisas.find(o => o.usa === 'desceM' && o.de === c.de - 1); return [q.x, q.y + 44]; });

  // ---------- cavar, e cavar demais ----------
  // chamado a cada pedaço que sai. Insistir na mesma parede solta a pedra; dar um tempo (ou mudar de parede) acalma
  function cavou(c) {
    if (c.funda === undefined) return; const i = c.funda, z = Z(); z.v[i] = c.carga; abalo[i]++;
    const n = abalo[i]; if (n < 3) return; som.cascalho(n - 2); G.tremor = Math.max(G.tremor, 0.08 * n);
    for (let k = 0; k < 10 * n; k++) G.poeira.push({ x: c.x + entre(-160, 160), y: c.y - entre(60, 190), vx: entre(-14, 14), vy: entre(40, 150), t: 0, v: entre(0.5, 1), tam: 2, c: [190, 160, 156] });
    if (n === 3) C.sinal('fundaPedra', 'A parede estala. Pedrinha rola do teto.');
    if (n >= 4 && !cai) { cai = { i, c, t: 0 }; som.erupcao(); C.solta(); if (!G.avisou.fundaCai) { G.avisou.fundaCai = 1; aviso('O teto cede!', 1.6); } }
  }
  function passoQueda(dt) {
    const q = cai; q.t += dt; G.tremor = Math.max(G.tremor, 0.3);
    for (let k = 0; k < 4; k++) G.poeira.push({ x: q.c.x + entre(-190, 190), y: q.c.y + entre(-150, 60), vx: entre(-30, 30), vy: entre(80, 260), t: 0, v: entre(0.4, 0.8), tam: 3 + (R() * 4 | 0), c: k % 2 ? [150, 120, 118] : [96, 78, 78] });
    if (q.t < 1.5) return; cai = null; const z = Z(), perto = eu.sub && dist(eu, q.c) < 235; abalo[q.i] = 0; z.v[q.i] = 0; z.caiu[q.i] = G.dia; som.erupcao(); G.tremor = 0.6; C.vibra(0.9, 400);
    if (PAREDES[q.i][0] === 3) z.tampa = G.dia; arruma();
    if (perto) { eu.vida -= 0.34; C.machuca('tronco', 0.3); C.machuca('cabeca', 0.18); eu.vx = 0; eu.vy = 260; if (eu.vida <= 0) C.apaga(); }
    aviso(z.tampa === G.dia && PAREDES[q.i][0] === 3 ? (perto ? 'Pedra em cima de você, pedra em cima de tudo. ' : 'A parede vem abaixo inteira. ') + 'Quando a poeira baixa, a escada sumiu.' : 'A parede vem abaixo. Vai levar dias para mostrar sal de novo.', 4.5);
    C.lembra('Cavei demais no mesmo lugar e a mina veio abaixo.'); if (andar() === 3) balao(firmino, 'Eu avisei a parede. Ela não me ouve quando está com gente.', 4, 1.5);
  }

  // ---------- quem ficou ----------
  function fala(c) {
    if (c.perdido) return falaPerdido(c);
    const z = Z(), n = G.conversa.firmino0 || 0, volta = () => fala(c); G.conversa.firmino0 = n + 1; if (!n) C.lembra('Tem um homem no fundo da Mina Funda. Ele não quer subir.');
    const oi = z.limpou ? ['Tirei a pedra da escada. Não por você. É que entrava um vento torto.'] : n ? [['Você de novo. O sal lembra do seu pé.'], ['Fala baixo. Não por mim.'], ['Desceu devagar. Bom. Quem desce devagar sobe.']][G.dia % 3] : ['Não acende na minha cara, por favor.', 'Firmino. Turno da noite. Ainda estou nele, acho.']; z.limpou = 0;
    const da = ['pao', 'carneAssada', 'tamaras', 'carne'].find(id => conta(bolsa(), id) > 0);
    abreFala(NOME, oi, () => escolhas(NOME, [
      { txt: 'O que aconteceu aqui?', f: () => abreFala(NOME, ['Tocaram o sino. Três vezes, todo mundo sobe. Aí tocou a quarta.', 'Aqui embaixo não tem quem toque. Eles correram. Correr é a única coisa que ele ouve.', 'Eu estava sentado. Continuei.'], volta) },
      { txt: 'Vem comigo. Eu te levo para cima.', f: () => abreFala(NOME, [['Para quê? Lá em cima eu era o Firmino das Correntes. Aqui eu sou só o Firmino.'], ['Obrigado. Não. Se eu subir, quem fica?'], ['Você já perguntou. A resposta gostou de mim e ficou.']][Math.min(2, (G.conversa.firminoV = (G.conversa.firminoV || 0) + 1) - 1)], volta) },
      { txt: 'Tem outra saída?', f: () => { z.sabe = 1; abreFala(NOME, ['Ali no canto, para o lado de onde vem o frio. Uma rachadura. De joelho, passa.', 'Eu ponho a mão nela de manhã. É assim que sei que é manhã.'], volta); } },
      da && { txt: 'Dar comida', off: z.comeu === G.dia, porque: 'Ele já comeu hoje.', f: () => { tira(bolsa(), da, 1); z.comeu = G.dia; som.come(); poe('salRosa'); abreFala(NOME, ['Hm. Tinha esquecido que comida tem gosto de coisa.', 'Leva esta pedra. É a mais bonita. Eu acho. Faz tempo que só vejo com o dedo.']); } },
      { txt: 'Conversar', f: () => C.prosa('firmino', NOME, volta) }, { txt: 'Até mais', f: () => {} }].filter(Boolean)));
  }

  // ---------- o farol ----------
  const noiteDe = () => (C.hora() < 12 ? G.dia - 1 : G.dia), acesa = () => !!Z() && !!Z().luz && Z().luz === noiteDe() && (C.hora() >= 17.5 || C.hora() < 6.5);
  function lamparina() {
    const a = acesa(), sol = !C.noite();
    escolhas('A lamparina do farol', [
      { txt: 'Olhar lá de cima', f: olha },
      a ? { txt: 'Apagar a lamparina', f: () => { Z().luz = 0; som.menu(); arruma(); aviso('O escuro volta de uma vez, e o sal some.', 2.5); } }
        : { txt: 'Acender a lamparina (uma lata de óleo)', off: sol || conta(bolsa(), 'oleo') < 1, porque: sol ? 'De dia, ninguém veria.' : 'Falta óleo.', f: () => C.quebra(LAMP[0], 2.4, () => { tira(bolsa(), 'oleo', 1); Z().luz = noiteDe(); desde = 0; som.achou(); arruma(); if (!G.conversa.farol0) { G.conversa.farol0 = 1; C.lembra('Acendi a lamparina do Farol Tombado. Dá para ver de muito longe.'); } aviso('A lente gira sozinha, rangendo. A luz sai andando pelo sal. Quem estiver lá fora está vendo.', 4.5); }) },
      { txt: 'Deixar', f: () => {} }]);
  }
  // da ponta: a câmera se afasta e anda com cada frase; o mapa de papel ganha o que dá para ver dali
  const RUMO = [[-620, -260], [620, -120], [120, 420]];
  function olha() {
    const noite = C.noite(), perto = noite || G.torm > 0.3; C.descobre(FAROL.x, FAROL.y, perto ? 2400 : 6200); if (!perto) C.descobre(N.minafunda.x, N.minafunda.y, 900);
    const l = G.torm > 0.3 ? ['Areia para um lado, areia para o outro. O farol inteiro geme.', 'Nem o chão dá para ver.', 'Você espera um pouco. Não melhora.']
      : noite ? ['Para o oeste, escuro. Lá longe, uma luz miúda: as Fendas, ou alguém com frio.', 'Para o leste o sal guarda um resto de lua. Uma linha se mexe por baixo dele, e para.', 'Para o sul, a torre da mina, preta contra as estrelas. Nenhuma luz nela.']
        : ['Para o oeste, branco. Tanto branco que a conta das léguas desiste.', 'Para o leste o sal acaba numa linha tremida. Pernaltas cor de rosa, paradas numa perna só.', 'Para o sul, uma armação de madeira com uma roda no alto: a mina. A roda não gira.'];
    vista = { x: eu.x, y: eu.y, zoom: C.zoom(1), cx: PONTA.x, cy: PONTA.y }; Object.assign(eu, { sub: false, x: PONTA.x, y: PONTA.y + 90, oculto: true, vx: 0, vy: 0 }); C.camera(PONTA.x, PONTA.y);
    if (!perto && !G.conversa.farolV) { G.conversa.farolV = 1; C.lembra('Do alto do Farol Tombado risquei no mapa meio Sal Branco.'); }
    abreFala('Lá de cima', l, volta);
  }
  function volta() { if (!vista) return; const v = vista; vista = null; Object.assign(eu, { sub: true, x: v.x, y: v.y, oculto: false }); C.zoom(v.zoom); C.camera(eu.x, eu.y); }
  const foco = () => { if (!vista) return null; const r = RUMO[Math.min(2, G.fala ? G.fala.i : 0)]; vista.cx += (PONTA.x + r[0] - vista.cx) * 0.014; vista.cy += (PONTA.y + r[1] - vista.cy) * 0.014; return { x: vista.cx, y: vista.cy }; };
  function latas(c) {
    const k = c.usa === 'latasF' ? 'latasF' : 'latasM', z = Z(); if (z[k] && G.dia - z[k] < LATAS) { som.nao(); return aviso(k === 'latasF' ? 'Latas vazias. Alguém bebeu até o fundo, ou queimou.' : 'Vazio. Só o cheiro de óleo.', 2.5); }
    C.quebra({ x: c.x, y: c.y }, 1.8, () => { z[k] = G.dia; som.achou(); poe('oleo', 2);
      if (k === 'latasM' && !C.tem(eu.corpo, 'lampiao')) { poe('lampiao'); return aviso('Um lampião das Correntes, com vidro e tudo, e duas latas de óleo.', 3); } aviso(k === 'latasF' ? 'Duas latas ainda cheias. O faroleiro era homem de estoque.' : 'Duas latas de óleo, esquecidas na pressa.', 3); });
  }
  const livro = () => abreFala('O livro do faroleiro', LIVRO[Z().livro++ % LIVRO.length]);
  function mapa() { C.descobre(N.minafunda.x, N.minafunda.y, 700); C.descobre(FAROL.x, FAROL.y, 900); abreFala('O mapa na parede', ['Uma costa inteira, com portos e fundura. Não sobrou nem a água.', 'Alguém refez a lápis: onde era fundo, "sal". Onde era porto, "nada". Ao sul, uma cruz: "a mina. não ir depois do quarto toque".']); }

  // ---------- quem vê a luz ----------
  const PORTA = CASA('farolD').porta;
  function chega() {   // caravana perdida acha o caminho; bandido também
    const z = Z(), p = C.lugarAberto(PORTA, 900, 1300); if (!p || !eu.sub && C.naTela(p)) return; const l = C.ladroes().filter(b => b.oculto || b.caido);
    const bom = R() < 0.55 || l.length < 2 || C.ocupado(); z.veio = z.luz;
    if (bom) { perdidos.forEach((o, i) => Object.assign(o, { x: p.x + i * 60, y: p.y + i * 26, oculto: false, caido: false, sub: false, deu: false, chegou: false })); bando = { bom, l: perdidos }; }
    else { bando = { bom, l: l.slice(0, 2 + (R() < 0.4 && l[2] ? 1 : 0)) }; bando.l.forEach((b, i) => { C.ergue(b, p.x + i * 70, p.y + (i % 2) * 40); Object.assign(b, { inimigo: true, cobra: true, irritado: true, nome: 'bandido', casa: { x: PORTA.x + i * 60, y: PORTA.y + 60 }, alvo: { x: PORTA.x + (i - 1) * 70, y: PORTA.y + 70 }, espera: 99 }); b.corpo.eq.arma1 = C.sorteia(['espada', 'porrete', 'arco'][i], 1); }); }
    if (eu.sub && noFarol()) C.sinal('farolVem', 'Lá fora, passos no sal. Alguém viu a luz.');
  }
  function falaPerdido(c) {
    if (c.deu || perdidos.some(o => o.deu)) return abreFala(c.nome, [['A gente descansa e segue quando clarear.'], ['Três noites andando em volta do mesmo pilar. Três.']][perdidos.indexOf(c)]);
    c.deu = true; C.fama('guilda', 0.05); C.fama('peregrinos', 0.03); poe('cunha', entre(16, 30) | 0); poe('moringa'); som.moeda(); C.lembra('Uma caravana perdida chegou pela luz do farol.');
    abreFala(c.nome, ['Foi você que acendeu? A gente achou que o farol era história de velho.', 'Não é muito. Mas estava para ser de ninguém.']);
  }
  function passoVisita(dt) {
    const z = Z();
    if (!bando) { if (!acesa() || z.veio === z.luz || !(noFarol() || !eu.sub && dist(eu, FAROL) < 3200) || G.fala || G.menu || G.torm > 0.4) return; desde += dt; if (desde > 38 && R() < dt * 0.06) chega(); return; }
    const clareou = !acesa();
    if (bando.bom) for (const [i, o] of perdidos.entries()) {
      if (o.oculto) continue; if (Math.hypot(o.x - eu.x, o.y - eu.y) > 2600 && !eu.sub) { o.oculto = true; continue; }
      const t = clareou ? { x: FAROL.x - 2400, y: FAROL.y + 900 + i * 60 } : { x: PORTA.x + 70 + i * 90, y: PORTA.y + 50 + i * 24 }, dx = t.x - o.x, dy = t.y - o.y, d = Math.hypot(dx, dy);
      if (d > 14 && !G.falando(o)) C.anda(o, dx / d * 74, dy / d * 58, dt); else { C.anda(o, 0, 0, dt); if (!o.chegou && !clareou) { o.chegou = true; if (!i) balao(o, 'Tem gente aí?', 2.6, 0); } } C.move(o, dt);
      if (clareou && !C.naTela(o)) o.oculto = true;
    } else if (clareou || !eu.sub && dist(eu, FAROL) > 4200) for (const b of bando.l) if (!b.oculto && !b.caido && !C.naTela(b) && b.ia !== 'luta') { C.saiDaqui(b); b.cobra = false; b.irritado = false; }
    if (bando.l.every(o => o.oculto || o.caido)) { if (!bando.bom) for (const b of bando.l) b.cobra = false; bando = null; }
  }

  // ---------- por quadro ----------
  function passo(dt) {
    if (vista && !G.fala) volta();   // a conversa foi fechada de outro jeito: nunca deixa ninguém pendurado no farol
    const a = andar(); if (cai) passoQueda(dt); passoVisita(dt);
    if ((lento -= dt) < 0) { lento = 1; const n = acesa(); if (LAMP[0].oculto !== (LAMP[0].acesa !== n)) arruma(); for (let i = 0; i < abalo.length; i++) if (!(eu.estado === 'minera' && eu.acao && eu.acao.c.funda === i)) abalo[i] = Math.max(0, abalo[i] - 1 / 25);
      if (Z().pres && noFarol()) { Z().pres = 0; C.largaChao('cunha', entre(12, 26) | 0, null, F[0] - 330, F[1] + 90); C.largaChao('moringa', 1, null, F[0] - 290, F[1] + 100); aviso('Alguém dormiu aqui enquanto você não estava. Deixou a conta paga do lado da porta.', 4); } }
    if (!a) return; gasta(dt);
    if ((gota -= dt) < 0) { gota = entre(5, 14) / a; if (R() < 0.3) som.cascalho(0.4); }
    // no escuro, o som conta: o que nada ronca do lado em que está; o Firmino assobia baixinho, sempre do mesmo canto
    if (a === 2 && !nada.caido && (roncoT -= dt) < 0) { const d = dist(nada, eu); roncoT = entre(3, 6); if (d < 1100) { som.em(nada.x).ronco(); if (d < 420) { G.tremor = Math.max(G.tremor, 0.1); C.vibra(0.15, 120); } C.sinal('fundaBicho', 'Debaixo do sal, alguma coisa se ajeita.'); } }
    if (a === 3 && (cantaT -= dt) < 0) { cantaT = entre(6, 10); if (dist(firmino, eu) < 1300 && !G.fala) som.em(firmino.x).assobio(); }
  }
  // um barulho lá embaixo (picareta, briga) chama o que nada
  function barulho(x, y, r) { if (andar() === 2 && !nada.caido && Math.hypot(nada.x - x, nada.y - y) < r * 1.5) { nada.ouviu = 3; nada.alvoS = eu; } }

  // ---------- usar ----------
  const ROTULO = { lampF: () => 'Mexer na lamparina', camaF: () => 'Dormir no colchão do faroleiro', livroF: () => 'Ler o livro do faroleiro', latasF: () => 'Revirar as latas', mapaF: () => 'Olhar o mapa da parede', latasM: () => 'Revirar o caixote',
    desceM: () => 'Descer', sobeM: c => (c.de === 1 ? 'Subir para o sol' : 'Subir'), frestaM: () => (eu.agachado ? 'Passar pela rachadura' : 'Uma rachadura (só dá para passar agachado)'), frestaF: () => (eu.agachado ? 'Entrar na rachadura' : 'Uma rachadura no sal (só dá para passar agachado)'),
    entulhoM: () => 'Pedra na escada' + (C.tem(eu.corpo, 'picareta') ? ': abrir caminho' : ''), recadoM: c => ({ ferramentas: 'Olhar a picareta', botas: 'Olhar as botas', marmita: 'Olhar as marmitas' }[c.qual] || 'Ler a parede') };
  const rotulo = c => (c.usa === 'entrar' && c.casa === 'farolD' ? 'Entrar pela porta caída' : c.usa === 'entrar' && c.casa === 'mina1' ? 'Descer na mina' : c.usa === 'sair' && c.casa === 'farolD' ? 'Sair para o sal' : ROTULO[c.usa] ? ROTULO[c.usa](c) : null);
  const FAZ = { lampF: lamparina, camaF: () => C.dormir(true), livroF: livro, latasF: latas, latasM: latas, mapaF: mapa, desceM: desce, sobeM: sobe, frestaM: fresta, frestaF: fresta, entulhoM: entulho, recadoM: c => { abreFala('Na parede', RECADO[c.qual][0]); } };
  function usa(c) { const f = FAZ[c.usa]; if (!f) return false; f(c); return true; }
  const boato = () => { const z = Z(), l = [['No norte do Sal tem um farol deitado. Dizem que ainda acende.'], ['As Correntes largaram uma mina inteira, com ferramenta e tudo. As Correntes não largam nem prego.'], ['Sal rosa? Só no fundo da Mina Funda. Leve óleo. E leve calma.']]; if (z.luz && G.dia - z.luz < 4) l.push(['Viram luz no Farol Tombado, noite dessas. Luz girando. Eu não fui ver.']); return l[R() * l.length | 0]; };

  // de noite, a lamparina acesa aparece de muito longe, na beira da tela, e gira
  function desenhaCeu(g, ox, oy, VW, VH) {
    if (eu.sub || !acesa()) return; const dx = PONTA.x - ox - VW / 2, dy = PONTA.y - oy - VH / 2, d = Math.hypot(dx, dy); if (d > 12000) return;
    const gira = 0.55 + 0.45 * Math.sin(G.t * 0.9), dentro = Math.abs(dx) < VW / 2 + 60 && Math.abs(dy) < VH / 2 + 60;
    if (dentro) { const x = VW / 2 + dx, y = VH / 2 + dy - 30, a = G.t * 0.9; for (const s of [0, Math.PI]) { const gr = g.createRadialGradient(x, y, 0, x, y, 900); gr.addColorStop(0, 'rgba(255,226,150,.34)'); gr.addColorStop(1, 'rgba(255,214,130,0)'); g.fillStyle = gr; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a + s - 0.13) * 900, y + Math.sin(a + s - 0.13) * 560); g.lineTo(x + Math.cos(a + s + 0.13) * 900, y + Math.sin(a + s + 0.13) * 560); g.fill(); } return; }
    const k = Math.min(VW / 2 / Math.abs(dx || 1), VH / 2 / Math.abs(dy || 1)), px = VW / 2 + dx * k, py = VH / 2 + dy * k, r = 260 * (1.15 - d / 15000), gr = g.createRadialGradient(px, py, 0, px, py, r); gr.addColorStop(0, `rgba(255,226,150,${0.75 * gira * (1 - d / 12800)})`); gr.addColorStop(1, 'rgba(255,214,130,0)'); g.fillStyle = gr; g.fillRect(px - r, py - r, r * 2, r * 2);
  }
  return { outroLado, comeca, dia, passo, fala, usa, rotulo, boato, luzes, escuro, breu, cor, raio, acende, cavou, barulho, foco, desenhaCeu, olhando: () => !!vista, acesa, andar, noFarol, oleo: () => Z().oleo, dentro: () => andar() > 0 || noFarol(), chega, bando: () => bando, abalo, firmino, perdidos, nada, VEIO, LAMP, ENTULHO, queda: () => cai };
}
