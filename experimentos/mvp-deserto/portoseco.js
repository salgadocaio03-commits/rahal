// Rahal, mini jogo: o Porto seco vivo (26/12/2026): o desmanche dos navios, o Porão da Nhá Maresia, o balde que desce do muro de
// noite, a água do cano entre a Arca e Os de Baixo, e o Almirante por dentro, que deita para um lado ou para o outro.
// De onde vem a água da Arca ninguém sabe dizer: fica sem resposta. Estado que o save guarda: G.reg.baia.
import { criaRegiao } from './regiao.js?v=83';
import { dentroDe, some, dicas } from './povoado.js?v=83';
import { viva, sala, A0 } from './salas.js?v=83';
import { PORTO, DEB, porta } from './fora.js?v=83';
const L = (dx, dy, ex) => ({ x: PORTO.x + dx, y: PORTO.y + dy, ...ex }), PP = porta('poraoB'), PE = porta('estopaB'), PD = porta('diqueB'), P0 = dentroDe(sala('poraoB'), PP), E0 = dentroDe(sala('estopaB'), PE), D0 = dentroDe(sala('diqueB'), PD), CASCO = [PORTO.x - 300, PORTO.y + 700], BALDE = { x: DEB.x + 660, y: DEB.y - 330 }, CANO = { x: DEB.x - 180, y: DEB.y - 395 };
const GENTE = [
  ['estopa', 'Mestra Estopa', 'a Mestra Estopa', 'celeste', 1, [[6, L(-60, 800, { ronda: 60, manda: 1 })], [17.5, P0(150, 390)], [20.5, E0(430, 220)], [22, some(PE)]]],
  ['cabo', 'Cabo', 'o Cabo', 'andarilho', 0, [[6.5, L(140, 760, { dir: 4, bate: 1 })], [18, P0(480, 440)], [23, some(PP)]]],
  ['sarrafo', 'Sarrafo', 'o Sarrafo', 'andarilho', 0, [[6.8, L(250, 720, { dir: 5, bate: 1 })], [18, P0(370, 440)], [23, some(PP)]]],
  ['maresia', 'Nhá Maresia', 'a Nhá Maresia', 'zuleica', 1, [[3, some(PP)], [10, P0(400, 110)]]],
  ['gaivota', 'Gaivota', 'a Gaivota', 'zuleica', 1, [[5, L(-520, 160, { dir: 0, vigia: 1 })], [19, P0(690, 380)], [22.5, some(PP)]]],
  ['lastro', 'Lastro', 'o Lastro', 'andarilho', 0, [[5.6, L(890, 336, { ronda: 40 })], [18.5, P0(800, 420)], [22, some(PP)]]],
  ['dique', 'Seu Dique', 'o Seu Dique', 'andarilho', 0, [[6, { x: DEB.x - 420, y: DEB.y - 330, ronda: 70, ouve: 1 }], [12, D0(400, 250)], [14, { x: DEB.x - 60, y: DEB.y - 340, ronda: 60, ouve: 1 }], [19, D0(400, 250)], [22, some(PD)]]],
  ['nina', 'Nina Fura-Muro', 'a Nina', 'zuleica', 1, [[5, some(PP)], [11, L(-640, 420, { dir: 0 })], [19, P0(230, 380)], [21, { x: BALDE.x - 70, y: BALDE.y + 50, dir: 4 }], [23.6, P0(230, 380)]]],
];
export const DICA = dicas(GENTE), MERC = { id: 'nina', nome: 'Nina Fura-Muro', folha: 'zuleica', arma: 'faca', estilo: 'faca', preco: 60, ela: true, x: PORTO.x, y: PORTO.y + 400, cab: null, roupa: {}, lar: 'o Porto seco', vida: 1.05, desc: 'Todo muro tem um lado de lá. Eu conheço os dois, e conheço o meio.' };
export const LUTA = [...[['espada', 1.4], ['lanca', 1.3]].map(([arma, vida], i) => ({ arma, x: 880, y: 3400 + i * 60, nome: 'Fiscal da Arca', grupo: 'fiscais', vida, roupa: { tronco: 'tunica', cabeca: 'capacete', pernas: 'calcaAzul', pes: 'botas' } })),
  { arma: 'lanca', x: A0[0] + 2600, y: A0[1] + 900, dentro: true, nome: 'O Craca', grupo: 'sumido', cacado: 'craca', vida: 2.2, manha: 2, roupa: { tronco: 'colete', pernas: 'calca' } }];
export const QUADRO = [{ id: 'craca', nome: 'O Craca', paga: 205, longe: true, onde: 'afunda barco que já está em terra; ninguém sai de perto do Almirante com a carga inteira' }];
export const PROSA = {
  estopa: [['Navio não morre. Ele vira telhado, porta, panela. Eu só faço as contas da herança.'], ['Bate onde range. Onde não range, ele ainda está segurando alguém.'], ['Já desmanchei onze. O Almirante eu não toco. O Almirante não terminou.'], ['Prego de navio não enferruja. A gente é que enferruja olhando para ele.']],
  cabo: [['Eu seguro, o Sarrafo bate. Se trocar, dá errado. A gente trocou uma vez.'], ['Isto aqui já foi mar. Eu não vi. Ninguém viu. Mas a ferragem viu.'], ['Dor nas costas é o corpo lembrando que carregou navio.']],
  sarrafo: [['O Cabo diz que eu bato torto. Eu bato torto porque o navio está torto.'], ['Uma vez a chapa caiu do meu lado e escreveu o meu nome no chão. Do jeito dela.'], ['Quando ele range duas vezes, eu já estou longe. O Cabo fica para ver. Um dia ele vê.']],
  maresia: [['Isto aqui era o porão da carga. Agora a carga entra andando e sai carregada.'], ['Cerveja boa eu não tenho. Tenho fria.'], ['Quem senta naquela mesa do fundo não quer ser visto. Por isso todo mundo olha.'], ['Meu avô era marinheiro. Morreu esperando a maré. Eu abri um bar.']],
  gaivota: [['Eu vigio o mar. Eu sei que não tem. É por isso que alguém precisa vigiar.'], ['De cima do mastro o muro da Arca é um risco. De perto é que ele é grande.'], ['Vi água correndo uma vez, de madrugada, atrás do muro. Fez barulho de gente rindo.']],
  lastro: [['Casco-largo anda tão devagar que a areia nem percebe.'], ['Embaixo dele cabe uma família. Já coube a minha.'], ['Não puxa. Não empurra. Vai na frente e finge que não se importa.']],
  dique: [['Água fala. Encosta o ouvido no cano. Ela diz que passa por aqui e não é para nós.'], ['Fui encanador lá dentro doze anos. Nunca me deixaram ver onde o cano começa.', 'Eu perguntei uma vez. Foi o décimo segundo ano.'], ['Um furo do tamanho de um dedo. É só isso entre eles e nós.'], ['A fila do balde começa às quatro. Minha mulher tinha o lugar sete.']],
  nina: [['O guarda conta quarenta passos e vira. Quarenta. Todo dia. Eu dançaria com ele, de tão certo.'], ['Entrei na Arca uma vez pela lavanderia. Saí cheirando a gente rica. Ninguém me reconheceu, nem eu.'], ['Muro é uma pergunta feita de tijolo.'], ['Eu não roubo. Eu mudo de lado.']],
};
const OI = {
  estopa: [['Sai de baixo da chapa. Isso. Agora boa tarde.', 'Estopa. Mando aqui. Quer bater ferro, bate, mas me avisa.'], ['O casco está falando hoje. Fala mais do que os dois juntos.'], ['Já almoçou? Então não chega perto. Pesado cai pior.']],
  cabo: [['Segura isso um instante? Obrigado. Pode soltar. Era só para descansar o braço.', 'Cabo.'], ['Está quente. Chapa quente canta fino.'], ['O Sarrafo está de mau humor. Bateu no dedo. No meu.']],
  sarrafo: [['Se ouvir dois rangidos, corre. Não pergunta para que lado.', 'Sarrafo.'], ['O Cabo mandou dizer que eu estou de bom humor.'], ['Olha essa curva. Alguém dobrou isso no fogo, sem errar, faz cem anos. E eu bato em cima.']],
  maresia: [['Abaixa a cabeça na entrada, que o teto é casco. Bem-vindo ao Porão.', 'Aqui dentro o navio ainda balança. É a cerveja.'], ['O de sempre? Você ainda não tem um de sempre. Vamos arranjar.'], ['Senta longe da âncora. Ela puxa conversa.']],
  gaivota: [['Terra à vista! ...É brincadeira. É só isso que tem.', 'Gaivota.'], ['Hoje o ar está limpo. Dá para ver até o que não existe.'], ['Poeira a leste. Duas pernas. Era você.']],
  lastro: [['Ele está andando. Olha bem. Olha de novo daqui a pouco.', 'Lastro. Crio casco-largo.'], ['Hoje ele chegou até a cerca. Estou orgulhoso.'], ['Bom dia. Ele também disse. Vai demorar para chegar.']],
  dique: [['Shhh. Está ouvindo? Ali. Depois do segundo rebite.', 'Dique. Encanador. Era.'], ['Hoje ela passou mais cheia. Festa lá dentro.'], ['Doze anos do outro lado do muro. Do lado de cá, eu perdi a conta.']],
  nina: [['Você olhou para o muro e depois para as suas mãos. Eu conheço esse olhar.', 'Nina. Quando quiser saber o que tem do outro lado, me paga uma cerveja.']],
};
const NOVAS = {
  corre: { dique: ['Está saindo. Está SAINDO. Encosta a mão. É fria.', 'Doze anos. É fria.'], maresia: ['Hoje lavei o chão. Com água! Nem sei por que fiz isso, ele nunca esteve limpo.'], nina: ['Ninguém na fila hoje. O balde ficou lá, sozinho, sem saber o que fazer.'], gaivota: ['Tem verde lá embaixo. Pequeno. Eu olhei três vezes.'], lastro: ['Ele bebeu até dormir. Dormiu em pé. Ele sempre dorme em pé, mas hoje foi de propósito.'] },
  horta: { dique: ['Nasceu. A primeira folha. Botei o nome da minha mulher.'], maresia: ['Sopa de folha. De FOLHA. Prova antes que eu acabe com ela sozinha.'], estopa: ['Pediram chapa para fazer canteiro. Canteiro! Dei a melhor.'] },
  fechou: { dique: ['Fecharam. Soldaram por cima. Bom trabalho, o deles. Fui eu que ensinei aquele ponto.'], maresia: ['A fila voltou. Às quatro da manhã, igualzinha.'], gaivota: ['O verde ficou marrom. Não olho mais para aquele lado.'] },
  traiu: { dique: ['...'], nina: ['Eu mudo de lado. Mas eu mudo de frente, olhando.'], maresia: ['Para você a cerveja está quente. Vai estar sempre quente.'], estopa: ['Cano, eu desmancho. Gente que entrega gente, eu não sei onde se bate.'], gaivota: ['Eu vi quem foi. Eu vejo tudo. É para isso que eu subo.'] },
  brigou: { nina: ['Você bateu num fiscal da Arca! Eu devia ficar brava. Me conta de novo.'], dique: ['A água continua. Por hoje a água continua.'], maresia: ['Aquela mesa do fundo agora é sua. Ninguém senta. Eu disse que quem senta cai.'] },
};
const ACHA = [['cunha', 74, 'O baú do comissário de bordo. Alguém já tinha passado, mas com pressa.'], ['conserva', 3, 'Latas de antes da Secagem. Uma ainda tem o desenho: um peixe de chapéu.'], ['luneta', 1, 'Uma luneta de latão, no baú do capitão. Aponta para a parede, onde era o horizonte.'], ['graxa', 2, 'Graxa de eixo, ainda mole. Cem anos e ainda mole.'], ['perfume', 2, 'Frascos de perfume, enrolados em cartas. A carga que o Craca não deixou ninguém levar.']];
const GOLPES = 3, POR_DIA = 3;

export function cria(C) {
  const { G, eu, dist, R, entre, abreFala, escolhas, som, balao, aviso, naTela } = C;
  const D = { id: 'baia', L: PORTO, GENTE, SALAS: ['poraoB', 'estopaB', 'diqueB'].map(viva), merc: 'nina', saida: PP, OI, NOVAS, raio: 2600, foi: (c, z) => c.id === 'dique' && z.traiu > 0,
    novo: () => ({ combina: 0, chapas: 0, diaC: 0, cano: 0, horta: 0, desde: 0, traiu: 0, balde: 0, diaB: 0, tomba: 0, alm: ACHA.map(() => 0), suspeita: 0 }),
    FALA_RUA: { bate: ['Tém!', 'Segura!', 'Mais para cá.', 'Tém! Tém!'], manda: ['Olha o pé!', 'Essa não, essa ainda segura.', 'Bate onde range!'], vigia: ['Nada a leste.', 'Nada a oeste.', 'Nada. Muito nada.'], ouve: ['Passa... passa...', 'Escuta.', 'Lá vai ela.'] },
    PAPO: [['cabo', 'sarrafo', 'Está torto.', 'O navio está torto.', 'O navio ESTAVA torto.'], ['maresia', 'gaivota', 'Viu alguma coisa?', 'Areia.', 'E antes?', 'Areia mais velha.'], ['estopa', 'cabo', 'Quantas chapas?', 'Duas e meia.', 'Não existe meia.', 'O Sarrafo achou uma.'], ['maresia', 'lastro', 'Cadê o bicho?', 'Está chegando. Saiu ontem.'], ['nina', 'maresia', 'Desceu alguma coisa?', 'Fala baixo. Desceu.']],
    FRIO: ['Aqui não.', 'O Porão está cheio. De gente que não quer te ver.', '...'],
    SERV: { maresia: { loja: 'maresia', cama: 5, camaTxt: 'Dormir numa rede do porão', prato: [4, 0.5, -0.1, 'Comer o ensopado de lata', ['Você não pergunta o que é. Ela não conta. Está bom.']], boatos: 1 }, lastro: { bicho: 'cascolargo', bichoTxt: 'Comprar o Casco-largo', comida: ['forragem', 'Comprar um fardo de forragem', 14] } },
    boatos: z => [['O Almirante deita para o outro lado de vez em quando. Navio parado na areia faz cem anos. Pensa nisso.'], ['Tem um sujeito morando na carga do Almirante. Tem um gancho no lugar da conversa.'], [z.cano > 0 ? 'A água está correndo na rua de zinco. A Arca ainda não contou os baldes. Vai contar.' : 'O Seu Dique passa o dia com o ouvido no cano. Ou está doido ou está certo. Os dois também acontece.'], ['Meia-noite desce um balde do muro. Não é para você. Mas o balde não sabe.'], ['Perguntei a um guarda de onde vem a água de lá. Ele disse: do cano. Perguntei antes do cano. Ele foi embora.']],
    ops(c, z, volta) {
      if (c.id === 'estopa') return [!z.combina && { txt: 'Combinar o serviço no casco', f: () => { z.combina = 1; abreFala(c.nome, ['Três chapas por dia, no máximo. Mais do que isso o casco se vinga.', 'A chapa é sua. Se quiser vender aqui mesmo, eu pago vinte. Bate onde range, e quando ela balançar, SAI.'], volta); } }, P.tem('chapaNavio') && { txt: 'Vender uma chapa de navio (vinte cunhas)', f: () => { P.tira('chapaNavio'); eu.corpo.cunhas += 20; som.moeda(); P.conf(0.02); abreFala(c.nome, ['Boa curva. Vai virar porta.'], volta); } }];
      if (c.id === 'maresia') return [!z.balde && z.conf >= 0 && { txt: 'Perguntar do balde do muro', f: () => { z.balde = 1; abreFala(c.nome, ['Que balde? ...Está bem. Desce depois das nove da noite, do lado de lá da rua de zinco.', 'O guarda anda em cima com a lanterna. Puxa a corda quando a luz estiver longe. Traz o embrulho fechado e eu pago quarenta e cinco.'], volta); } }, P.tem('embrulho') && { txt: 'Entregar um embrulho do muro (quarenta e cinco cunhas)', f: () => { P.tira('embrulho'); eu.corpo.cunhas += 45; som.moeda(); P.conf(0.05); abreFala(c.nome, ['Fechado. Bom.', 'Tem gente lá dentro que manda açúcar para a irmã que ficou do lado de cá. O resto é para pagar o açúcar.'], volta); } }];
      if (c.id === 'dique') return [z.cano <= 0 && { txt: z.cano < 0 ? 'E se a gente abrisse outra vez?' : 'O que falta para furar o cano?', f: () => abreFala(c.nome, ['Dois ferros para a braçadeira, um cobre para a torneira, e alguém que segure enquanto eu não olho.', 'De noite. O cano passa ali em cima, no aberto. Não precisa ser hoje. Só precisa ser um dia.'], volta) }, z.cano > 0 && { txt: 'Perguntar da água', f: () => abreFala(c.nome, ['De onde ela vem? Eu escuto o cano faz anos. Ele vem descendo. É só o que eu sei.', 'Descendo de onde, num lugar em que tudo é chão?'], volta) }];
      return [];
    } };
  const P = criaRegiao(C, D), Z = P.Z, noite = () => C.hora() >= 21 || C.hora() < 4.5;
  const doTipo = k => C.coisas.filter(c => c.rgi === 'baia' + k), horta = doTipo('horta'), tomba = doTipo('tomba');
  // ---------- a água: o cano, a horta, a Arca ----------
  const poeHorta = ja => { for (const c of horta) if (ja || eu.sub || dist(c, eu) > 1750) C.liga(c, c.i < Z().horta); };
  function fecha() { const z = Z(); if (z.cano <= 0) return; z.cano = -1; z.horta = Math.max(0, z.horta - 3); P.nova('fechou'); }
  function dia() {
    const z = Z(); if (z.cano > 0) { const antes = z.horta; z.horta = Math.min(5, z.horta + 1); if (!antes) P.nova('horta'); z.suspeita += 0.14 + 0.02 * z.horta; if (z.suspeita >= 1.35) { fecha(); z.suspeita = 0; } } else { z.horta = Math.max(0, z.horta - 1); z.suspeita = Math.max(0, z.suspeita - 0.1); }
    poeHorta();
  }
  function cano() {
    const z = Z(); if (z.cano > 0) return C.bebe('Fria. Com gosto de cano e de muro. A melhor água da Baía.');
    if (!z.viu.dique) return abreFala('O cano', ['Grosso, rebitado, quente do sol. Encostando o ouvido, corre alguma coisa lá dentro.', 'Vem da Arca, ou vai para ela.']);
    if (!noite()) return abreFala('O cano', ['De dia, com esse sol, qualquer um no muro vê quem está aqui.']); if (P.tem('ferro') < 2 || !P.tem('cobre')) return abreFala('O cano', ['Dois ferros e um cobre, o Seu Dique disse.']);
    C.quebra(CANO, 4, () => { P.tira('ferro', 2); P.tira('cobre'); Object.assign(z, { cano: 1, desde: G.dia, suspeita: 0 }); P.conf(0.35); P.nova('corre'); som.cata(); C.lembra('Furei o cano da Arca. A água corre na rua de zinco.'); aviso('Um chiado, um jato, e depois um fio que não para mais.', 3.4); });
  }
  const FISC = P.visita({ grupo: 'fiscais', quem: [['Fiscal da Arca', 'andarilho', 'fiscal'], ['Fiscal da Arca', 'andarilho', 'fiscal']], de: { x: DEB.x + 1500, y: DEB.y - 380 }, perto: r => !eu.sub && dist(DEB, eu) < r, espera: 22, ate: () => ({ x: CANO.x + 60, y: CANO.y + 60 }), chega: a => balao(a, 'Falta água na conta. Muita.', 3, 0), sozinho: () => { fecha(); },
    conversa(a) { const z = Z(), fim = () => { z.suspeita = 0; FISC.vaiEmbora(); }; abreFala(a.nome, ['Este cano pertence à Arca. O que sai dele pertence à Arca. Aquela alface ali pertence à Arca.', 'Quem abriu?'], () => escolhas(a.nome, [
      { txt: 'Pagar pela água (sessenta cunhas)', off: P.falta(60), porque: 'Faltam cunhas.', f: () => { P.paga(60); z.suspeita = -1; abreFala(a.nome, ['Sessenta. Vou anotar evaporação.']); FISC.vaiEmbora(); } },
      { txt: '"Já estava assim."', f: () => { if (R() < 0.3 + Math.max(0, G.fama('imperio')) * 0.6 || ['trajeSeda', 'manto'].includes((eu.corpo.eq.tronco || {}).id)) { abreFala(a.nome, ['Cano velho. Sempre digo que o cano está velho. Ninguém me ouve.']); fim(); } else { abreFala(a.nome, ['Claro. E o cano pôs a braçadeira sozinho.', 'Solda isso.']); fecha(); fim(); } } },
      { txt: 'Puxar a arma', f: () => { C.mudaFama('imperio', -0.15); FISC.briga('Guarda! ...Que guarda? Somos nós!'); } },
      { txt: 'Contar que foi o Seu Dique (recompensa)', f: () => { z.traiu = G.dia; eu.corpo.cunhas += 110; som.moeda(); C.mudaFama('imperio', 0.15); P.conf(-0.7); fecha(); P.nova('traiu'); C.lembra('Entreguei o Seu Dique para os fiscais da Arca.'); abreFala(a.nome, ['Dique. Já trabalhou conosco. Perguntava demais.']); fim(); } }, P.tchau])); },
    venceu() { Z().suspeita = 0; P.nova('brigou'); P.conf(0.25); C.lembra('Pus os fiscais da Arca para correr. A água continua.'); }, perdeu() { fecha(); } });

  // ---------- o desmanche: bater onde range, sair antes de cair ----------
  const chapas = C.coisas.filter(c => c.rgi === 'baiachapa'), casco = { qual: 1, t: 0, bate: [0, 0, 0], cai: null };
  function chapa(c) {
    const z = Z(); if (!z.combina) return aviso('O Cabo olha para você e balança a cabeça. Primeiro, a Mestra Estopa.', 2.6);
    if (z.diaC !== G.dia) { z.diaC = G.dia; z.chapas = 0; } if (z.chapas >= POR_DIA) return aviso('Por hoje o casco já deu o que tinha de dar.', 2.4); if (casco.cai) return;
    C.quebra(c, 1.1, () => { som.em(c.x).picareta('ferro'); C.barulho(c.x, c.y, 500); C.faisca(c.x, c.y - 90, '#ffd890', 10); C.treina('mineracao', 0.12); if (c.i !== casco.qual) return aviso('Surdo. Aqui ele ainda segura.', 1.8); if (++casco.bate[c.i] >= GOLPES) { casco.cai = { i: c.i, x: c.x, y: c.y + 44, t: 1.5 }; casco.bate[c.i] = 0; balao({ x: c.x, y: c.y - 60, oculto: false }, 'RRRRREC', 1.4, 0); C.treme(0.2); som.alerta(); } else casco.t = 0; }); eu.acao.gesto = 'pica';
  }
  function passoCasco(dt) {
    if (eu.sub || dist(eu, { x: CASCO[0], y: CASCO[1] }) > 1200) { casco.cai = null; return; }
    if ((casco.t += dt) > 7 && !casco.cai) { casco.t = 0; casco.qual = (casco.qual + 1 + (R() * 2 | 0)) % 3; }
    if (Z().combina && !casco.cai && Math.floor(casco.t / 1.6) !== Math.floor((casco.t - dt) / 1.6)) { const c = chapas[casco.qual]; if (dist(c, eu) < 420) som.em(c.x).range(); }
    const q = casco.cai; if (q && (q.t -= dt) <= 0) { casco.cai = null; Z().chapas++; C.treme(0.4); som.em(q.x).acerto(1, true); for (let i = 0; i < 3; i++) C.faisca(q.x - 40 + i * 40, q.y + 20, '#c8a078', 10); if (dist(q, eu) < 78 && eu.ifr <= 0) { C.machuca('tronco', 0.35); eu.vida -= 0.28; C.vibra(1, 400); aviso('A chapa pega você de quina. Ela avisou.', 2.6); if (eu.vida <= 0) C.apaga(); } C.larga('chapaNavio', 1, q.x, q.y + 6); if (R() < 0.4) C.larga('bronze', 1, q.x + 30, q.y + 16); if (R() < 0.6) C.larga('sucata', 2, q.x - 34, q.y + 16); }
  }
  // ---------- o balde do muro ----------
  const lanterna = () => { const k = (G.t / 26) % 1, u = k < 0.5 ? k * 2 : 2 - k * 2; return { x: BALDE.x - 760 + 1520 * u, y: BALDE.y - 130 }; }, vista = () => Math.abs(lanterna().x - BALDE.x) < 250;
  let puxa = null;
  function balde(c) {
    const z = Z(); if (!noite()) return aviso('Uma corda fina, cor de muro. Está solta e não tem nada na ponta.', 2.6); if (!z.balde) return aviso('Tem um balde lá em cima, esperando alguém que não é você.', 2.6); if (z.diaB === G.dia + (C.hora() < 12 ? -1 : 0)) return aviso('Hoje já desceu.', 2);
    if (vista()) return aviso('A lanterna está em cima. Espera passar.', 2);
    puxa = { v: 0 }; C.quebra(c, 4.5, () => { puxa = null; z.diaB = G.dia + (C.hora() < 12 ? -1 : 0); P.da('embrulho', R() < 0.35 ? 2 : 1); som.cata(); aviso('Um embrulho, amarrado com fita branca. A corda sobe sozinha.', 3); });
  }
  function passoBalde() {
    if (!puxa) return; if (eu.estado !== 'abre') { puxa = null; return; }
    if (vista()) { puxa = null; eu.estado = 'livre'; eu.acao = null; Z().diaB = G.dia + (C.hora() < 12 ? -1 : 0); som.alerta(); C.mudaFama('imperio', -0.05); aviso('"Ei! Você aí embaixo!" A corda some para cima.', 3); }
  }
  // ---------- o Almirante: o navio deita para um lado ou para o outro ----------
  let gira = 0; const craca = C.bandidos.find(b => b.cacado === 'craca'), noNavio = () => { const q = eu.sub && C.casaEm(eu.x, eu.y); return !!q && q.id === 'almiranteB'; };
  function deita() { const z = Z(); z.tomba = z.tomba ? 0 : 1; gira = 1.6; som.em(eu.x).cascalho(1); C.treme(0.5); C.vibra(0.7, 700); for (const c of tomba) C.liga(c, c.lado === z.tomba); }
  function passoNavio(dt) {
    if (gira > 0) { gira -= dt; const s = Z().tomba ? 1 : -1; for (const o of [eu, ...C.amigos(), craca]) if (o && o.sub && !o.caido && noNavio()) { o.x += s * 120 * dt * Math.min(1, gira); C.empurra(o); } }
  }
  function cuida(b, dt) { if (b !== craca || b.caido) return false; if (b.ia === 'luta') { if (!(b.puxouL > G.t) && b.vida < 0.7) { b.puxouL = G.t + 14; balao(b, 'Vira, velho! Vira!', 2.2, 0); deita(); } } return false; }
  function passo(dt) {
    P.passo(dt); FISC.passo(dt); const z = Z(), h = C.hora();
    if (z.cano > 0 && z.suspeita >= 0.9 && h > 8 && h < 18 && !FISC.cena() && !eu.sub && !G.fala && dist(DEB, eu) < 1500) { z.suspeita = 0.9; FISC.comeca(); }
    passoCasco(dt); passoBalde(); passoNavio(dt); for (const c of C.coisas) if (c.rgi === 'baiaalm') c.usa = z.alm[c.i] ? null : 'achaB';
  }
  function desenha(g) {
    if (eu.sub) return;
    if (casco.cai) { const q = casco.cai, k = 1 - q.t / 1.5; g.fillStyle = `rgba(20,10,6,${0.25 + 0.4 * k})`; g.beginPath(); g.ellipse(q.x, q.y + 6, 40 + 44 * k, 18 + 16 * k, 0, 0, 7); g.fill(); }
    else if (Z().combina && dist(eu, { x: CASCO[0], y: CASCO[1] }) < 600) { const c = chapas[casco.qual], k = (casco.t / 1.6) % 1; g.fillStyle = `rgba(200,150,110,${0.5 * (1 - k)})`; for (let i = 0; i < 4; i++) g.fillRect(c.x - 24 + i * 15, c.y - 70 + k * 50 + i * 5, 3, 3); }
    if (Z().cano > 0 && naTela(CANO)) { g.fillStyle = 'rgba(120,190,220,.75)'; for (let i = 0; i < 6; i++) { const k = (G.t * 1.6 + i / 6) % 1; g.fillRect(CANO.x + 20 + k * 22, CANO.y - 40 + k * k * 46, 4, 6); } g.fillStyle = 'rgba(60,110,130,.4)'; g.beginPath(); g.ellipse(CANO.x + 50, CANO.y + 12, 46, 15, 0, 0, 7); g.fill(); }
  }
  const luzes = l => { if (!eu.sub && noite() && dist(eu, BALDE) < 1600) { const q = lanterna(); l.push([q.x, q.y, 190, '255,220,140', 0.8], [q.x, q.y + 150, 130, '255,220,140', 0.4]); } };
  const USA = {
    chapaB: [c => (casco.cai ? null : c.i === casco.qual && Z().combina ? 'Bater onde range' : 'Bater na chapa'), chapa], canoB: [() => (Z().cano > 0 ? 'Beber do cano' : 'Olhar o cano'), cano], hortaB: ['Olhar o canteiro', () => aviso(['Folha pequena, muito verde. Alguém fincou uma plaquinha com um nome.', 'Tomate. Ou vai ser.', 'Terra molhada. Aqui.'][G.dia % 3], 2.6)], baldeB: [() => (noite() ? 'Puxar a corda' : 'Olhar a corda'), balde],
    lastroB: ['Girar o lastro', c => C.quebra(c, 2, deita)], achaB: ['Procurar aqui', c => P.revira(c, 'alm', ACHA)], diarioB: ['Ler o diário de bordo', () => abreFala('Diário de bordo', ['"Dia 212. O mar está mais baixo. O imediato diz que é a lua."', '"Dia 240. Encostamos no fundo. Ninguém desce. Ordens."', '"Dia 241. Ordens de quem? O rádio só conta."'])], janelaB: ['Olhar pela janela', () => abreFala('A janela do capitão', ['O vidro ainda está inteiro. Lá fora, areia até onde a vista vai.', 'No vidro, a lápis, a linha onde ficava a água. Fica acima da sua cabeça.'])],
    plantaB: ['Olhar a planta do navio', () => abreFala('A planta', ['Um navio cortado ao meio, com medidas em letra miúda. A Estopa riscou onze.', 'No Almirante ela escreveu: "ainda não". E a data. São muitas datas.'])], mapaCanoB: ['Olhar o mapa dos canos', () => abreFala('Um mapa de memória', ['Riscos de carvão: a Arca, a fonte, as casas. Tudo sai de um cano só, no meio.', 'O cano do meio desce. Desce até o fim do papel. O Seu Dique colou outra folha. Continua descendo.'])],
  };
  function comeca(d) { P.comeca(d); FISC.zera(); puxa = null; gira = 0; Object.assign(casco, { qual: 1, t: 0, bate: [0, 0, 0], cai: null }); poeHorta(true); for (const c of tomba) C.liga(c, c.lado === Z().tomba); }
  return { ...P, comeca, passo, dia, cuida, desenha, luzes, USA, visitas: [FISC], casco, chapas, FISC, lanterna, vista, deita, craca, horta, tomba, fecha, noite, NOVAS, OI, sombra: () => 0 };
}
