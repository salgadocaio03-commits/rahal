// Rahal, mini jogo: o Mosteiro do Rádio vivo e as Máquinas paradas por dentro (26/12/2026). À meia-noite todos se sentam em volta do
// rádio; o vidro sai do raio; o Irmão Eco quer responder à Torre. A voz do rádio fica sem resposta, e a Torre espera a entrega dela.
// Estado que o save guarda: G.reg.tempestade.
import { criaRegiao } from './regiao.js?v=83';
import { dentroDe, some, dicas } from './povoado.js?v=83';
import { viva, sala, Q0 } from './salas.js?v=83';
import { MOST, MAQ, porta } from './fora.js?v=83';
const L = (dx, dy, ex) => ({ x: MOST.x + dx, y: MOST.y + dy, ...ex }), PV = porta('vigiliaT'), PW = porta('vidroT'), PC = porta('celasT'), V = dentroDe(sala('vigiliaT'), PV), W = dentroDe(sala('vidroT'), PW), S = dentroDe(sala('celasT'), PC), ANT = L(-480, 610);
const VIG = (dx, dy) => V(dx, dy, { dir: 4, vela: 1 }), CAMA = i => some(S(90 + i * 170, 170));
const GENTE = [
  ['eco', 'Irmão Eco', 'o Irmão Eco', 'andarilho', 0, [[1, CAMA(0)], [7, { ...ANT, ronda: 50, fio: 1 }], [13, S(220, 370)], [15, { ...ANT, ronda: 50, fio: 1 }], [20, S(300, 370)], [23.4, VIG(270, 330)]]],
  ['panela', 'Irmão Panela', 'o Irmão Panela', 'andarilho', 0, [[1, CAMA(1)], [5, L(120, 130, { ronda: 60 })], [12, S(420, 250)], [14, L(120, 130, { ronda: 60 })], [21, S(420, 250)], [23.4, VIG(340, 390)]]],
  ['vidro', 'Irmã Vidro', 'a Irmã Vidro', 'celeste', 1, [[1, CAMA(2)], [7.5, W(340, 270)], [21, S(560, 250)], [23.4, VIG(480, 390)]]],
  ['surdo', 'Irmão Surdo', 'o Irmão Surdo', 'andarilho', 0, [[1, CAMA(3)], [6, L(300, 240, { dir: 0 })], [12, V(200, 260)], [23.3, VIG(410, 420)]]],
  ['la', 'Irmã Lã', 'a Irmã Lã', 'zuleica', 1, [[1, CAMA(1)], [5.5, { x: MOST.x - 910, y: MOST.y + 430, ronda: 44 }], [19, S(120, 340)], [23.4, VIG(550, 330)]]],
  ['teo', 'Téo', 'o Téo', 'andarilho', 0, [[1, CAMA(2)], [8, L(560, 120, { ronda: 90 })], [13, S(260, 260)], [15, L(-120, 360, { ronda: 90 })], [20, S(260, 260)], [23.4, VIG(620, 260)]]],
  ['pedra', 'Irmão Pedra', 'o Irmão Pedra', 'andarilho', 0, [[1, CAMA(0)], [6, L(-250, 300, { dir: 0 })], [13, L(420, 420, { dir: 0 })], [20, V(120, 250)], [23.4, VIG(200, 260)]]],
];
export const DICA = dicas(GENTE), MERC = { id: 'pedra', nome: 'Irmão Pedra', folha: 'andarilho', arma: 'porrete', estilo: 'guarda', preco: 65, x: MOST.x, y: MOST.y + 400, cab: null, roupa: {}, lar: 'o Mosteiro', vida: 1.6, desc: '(Ele não fala. Põe a mão no peito, depois aponta para você, depois para a estrada.)' };
export const LUTA = [{ arma: 'maca', x: Q0[0] + 3400, y: Q0[1] + 820, dentro: true, nome: 'Corisca', grupo: 'sumido', cacado: 'corisca', ela: true, vida: 2.1, manha: 3, roupa: { tronco: 'jaqueta', pernas: 'calca', pes: 'botas' } }];
export const QUADRO = [{ id: 'corisca', ela: true, nome: 'Corisca', paga: 230, longe: true, onde: 'levou um raio e gostou; acende sozinha as máquinas da Tempestade, e quem foi ver não voltou' }];
export const PROSA = {
  eco: [['Cem anos escutando. Se alguém escutasse a sua porta cem anos sem bater, o que você acharia?'], ['A antena não é pecado. É uma mão levantada.'], ['Quando chia, é ela respirando. Quando não chia, é ela esperando a gente.'], ['O Abade tem medo de que respondam. Eu tenho medo de que não.']],
  panela: [['Sopa se faz com o que tem. Fé também.'], ['Os irmãos escutam o rádio. Eu escuto a panela. Ela sempre diz a mesma coisa e nunca mente.'], ['Quem chora na vigília ganha o fundo da panela. É a melhor parte. Não conta, senão todo mundo chora.']],
  vidro: [['O raio faz metade. Eu só convenço a outra metade.'], ['Vidro quente é mole como gente às três da manhã. Tem de soprar nessa hora.'], ['Tira enquanto está vermelho. Depois que esfria, ele já decidiu o que é.']],
  surdo: [['Hein? Não. Não escuto nada desde os trinta. Sou o melhor na vigília.'], ['Eles ouvem palavras. Eu ponho a mão na madeira. A madeira não inventa.'], ['Já fui Abade. Cansa. Ficar quieto é mais difícil quando todo mundo olha.']],
  la: [['Lanudo tosquiado fica com vergonha. Eu tosquio de noite e não falo nada.'], ['Raio cai, ele nem pisca. Já caiu um em cima. A lã ficou em pé uma semana.'], ['Dorme encostado nele uma vez. Depois tenta dormir numa cama.']],
  teo: [['Meu pai consertava máquina. Veio consertar as daqui. Mandou três cartas, e depois mandou nenhuma.'], ['Eu escuto a vigília para ver se é a voz dele. Não é. Eu escuto de novo.'], ['Sei o nome de todas as peças. Ele me ensinou. Eu podia ter vindo junto. Eu tinha prova na escola.']],
  pedra: [['...'], ['(Ele aponta o céu, fecha a mão, abre. Vai chover pedra ou vai ficar bonito.)'], ['(Ele risca um círculo na areia, põe uma pedra no meio e olha para você. Depois tira a pedra. O círculo fica.)']],
};
const OI = {
  eco: [['Segura esta ponta do fio. Não, a outra. Essa dá choque.', 'Irmão Eco. Os outros escutam. Eu quero responder.'], ['Falta pouco. Falta sempre pouco.'], ['Hoje ela chiou diferente. Curto, curto, longo. Pode ser nada. Pode ser bom dia.']],
  panela: [['Já comeu? Não importa. Senta.', 'Irmão Panela. Reza é ali, comida é aqui.'], ['Hoje é sopa. Amanhã é a sopa de hoje.'], ['Come devagar. O raio não vai a lugar nenhum.']],
  vidro: [['Não encosta. Nem naquilo. Aquilo parece frio.', 'Irmã Vidro. Se achar vidro de raio, me traz quente que eu te mostro o que ele queria ser.'], ['O forno está no ponto. Eu nunca estou.'], ['Escuta este copo. Não bebe. Escuta.']],
  surdo: [['Não precisa gritar. Não adianta. Fala de frente.', 'Me chamam de Irmão Surdo. É verdade, então não me importo.'], ['Bom dia. Vi que você disse bom dia.'], ['Está frio, não está? Eu vejo o frio na boca dos outros.']],
  la: [['Este é o Trovoada. Aquele também. Todos são. Assim eu não erro.', 'Irmã Lã.'], ['Ele gostou de você. Ele gosta de todo mundo. Mas de você ele gostou hoje.'], ['Tira a mão de dentro da lã, senão ele dorme em cima.']],
  teo: [['Você veio do oeste? Viu um homem alto, com uma caixa de ferramentas, que assobia quando pensa?', '...Tudo bem. Ninguém nunca viu. Téo.'], ['Fui até a porta das Máquinas de novo. Não entrei de novo.'], ['Hoje sonhei com o assobio. Acordei antes do fim.']],
  pedra: [['...', '(Ele inclina a cabeça. É um homem grande. O chão parece mais firme em volta dele.)']],
};
const NOVAS = {
  sobe: { eco: ['Está de pé! De PÉ! Esta noite eu falo com ela.'], panela: ['Subiram um ferro de cinco metros num lugar onde cai raio. Eu fiz mais sopa.'], surdo: ['Senti a antena antes de ver. O chão ficou curioso.'], vidro: ['Já caíram quatro raios ali desde ontem. Nunca tive tanto vidro.'], la: ['Os lanudos viraram todos para a antena. Todos. Ao mesmo tempo.'] },
  respondeu: { eco: ['Ela respondeu. Você ouviu? Eu disse "quem é" e ela disse "quem é".', 'Era a minha voz? Não sei. Eu não sei.'], surdo: ['A madeira tremeu diferente. Como quando alguém ri baixo.'], panela: ['Ninguém dormiu. Ninguém comeu. Nunca aconteceu de ninguém comer.'], teo: ['Tinha um assobio. No fim, embaixo do chiado. Ninguém mais ouviu.'] },
  desceu: { eco: ['Desceram. Está bem. Cem anos escutando. Mais cem.', '...Guardei o fio.'], surdo: ['Às vezes a porta está fechada por um motivo. Às vezes não. Eu escolhi. Cansa igual.'], panela: ['Está todo mundo quieto. Mais quieto do que de costume, quero dizer.'], la: ['Os bichos voltaram a olhar para o capim.'] },
  pai: { teo: ['Eu li todas as noites. Já sei de cor. Vou ficar mais um pouco.', 'Alguém precisa saber consertar aquilo. Ele ia gostar que fosse eu.'], panela: ['O Téo comeu hoje. Repetiu. Você não sabe o que é isso.'], surdo: ['O menino parou de escutar a porta. Obrigado.'] },
};
const PEDACO = [['(Chiado. Embaixo do chiado, alguém arruma cadeiras.)', '(Uma voz conta: sete, sete, sete.)'], ['(Nada, por muito tempo. Depois uma porta que se abre, longe.)', '(Ninguém entra.)'], ['(A voz lê uma lista de nomes. São nomes de lugares. Um deles é este.)'], ['(Uma criança pergunta que horas são.)', '(A voz responde certo.)'], ['(Água. Muita. Batendo em alguma coisa grande.)', '(O Irmão Surdo é o único que sorri.)'], ['(O seu nome. Não: uma palavra parecida com o seu nome.)', '(Quando você se inclina, já é chiado.)']];
const RESPOSTA = [['(O Irmão Eco aperta o botão: "Aqui é o Mosteiro. Quem está aí?")', '(Chiado. E depois, bem claro: "Aqui é o Mosteiro. Quem está aí?")'], ['("Vocês estão bem?", pergunta o Eco.)', '(A voz demora. "Ainda não.")'], ['(O Eco pergunta o que é a Torre.)', '(Do outro lado, alguém desliga devagar, como quem não quer acordar uma pessoa.)']];
const CARTA = ['"Téo, liguei uma. Uma só, por quatro segundos. Você precisava ter visto: tudo andou junto, como se nunca tivesse parado."', '"O raio está perto. Vou ficar mais um pouco, para ver de novo. Não vem me buscar antes da prova."'];
const ACHA = [['cobre', 4, 'Bobina de cobre. Desenrolando, dá para fazer muita coisa.'], ['carta', 1, ''], ['caixaF', 1, 'A caixa está arrumada por tamanho. Tem um lugar vazio, com a forma de uma chave.'], ['cunha', 140, 'Cunhas derretidas umas nas outras. As de dentro ainda prestam.'], ['vidroRaio', 2, 'Vidro de raio, em fila na prateleira. Do menor para o maior.']];

export function cria(C) {
  const { G, eu, dist, R, entre, abreFala, escolhas, som, balao, aviso, naTela } = C;
  const D = { id: 'tempestade', L: MOST, GENTE, SALAS: ['vigiliaT', 'vidroT', 'celasT'].map(viva), merc: 'pedra', saida: PV, OI, NOVAS, raio: 2600,
    novo: () => ({ ant: 0, sobe: 0, voto: 0, fala: 0, ped: 0, vig: 0, carta: 0, pai: 0, vara: null0(), mach: ACHA.map(() => 0), carga: 0 }),
    FALA_RUA: { fio: ['Curto, curto, longo...', 'Alô? ...Não. Ainda não.', 'Mais um palmo.'], vela: ['...', 'Shh.', '...'] },
    PAPO: [['panela', 'eco', 'Come.', 'Depois.', 'Depois é ontem.'], ['la', 'panela', 'Um deles comeu o seu avental.', 'Qual?', 'O Trovoada.'], ['vidro', 'surdo', 'Está bonito este?', 'Está calado. É bom.'], ['teo', 'panela', 'Meu pai gostava de sopa?', 'Repetia.'], ['eco', 'surdo', 'O senhor nunca quis responder?', 'Hein?', '...Nada.']],
    FRIO: ['...', 'Shh. Aqui só entra quem escuta.', 'Hoje não.'],
    SERV: { panela: { cama: 3, camaTxt: 'Dormir numa cela', prato: [2, 0.55, -0.2, 'Tomar a sopa', ['Quente, rala, com um osso que já fez muitas sopas. Você sente os dedos de novo.']], boatos: 1 }, vidro: { loja: 'vidro' }, la: { bicho: 'lanudo', bichoTxt: 'Comprar um Lanudo', comida: ['forragem', 'Comprar um fardo de forragem', 14] } },
    boatos: () => [['Raio nas Máquinas não é raio. É tomada.'], ['Tem uma mulher lá dentro das Máquinas que brilha no escuro. Dizem que ela conta os segundos em voz alta.'], ['À meia-noite, quem fica quieto até o fim dorme sem dormir. Quem espirra ganha olhar feio e sopa.'], ['Vareta de ferro, areia e paciência. É assim que se pesca raio.'], ['O homem das ferramentas entrou nas Máquinas assobiando. Faz dois anos. O menino chegou no mês passado.']],
    ops(c, z, volta) {
      if (c.id === 'eco') return [z.ant === 0 && { txt: 'Dar cobre para a antena (quatro)', off: P.tem('cobre') < 4, porque: 'Precisa de quatro cobres.', f: () => { P.tira('cobre', 4); z.ant = 1; z.sobe = G.dia; P.conf(0.15); poeAntena(true); P.nova('sobe'); C.lembra('Dei o cobre que faltava para a antena do Irmão Eco.'); abreFala(c.nome, ['Quatro voltas. É o que faltava. Quatro!', 'Hoje, depois da vigília, eu aperto o botão. Vem. Não quero ser o único a ouvir se for nada.'], volta); } }, z.ant === 1 && { txt: 'Perguntar o que você vai dizer a ela', f: () => abreFala(c.nome, ['"Quem está aí." Ensaiei outras. Tinha uma comprida, bonita.', 'Mas se alguém bate na sua porta depois de cem anos, você não quer discurso.'], volta) }];
      if (c.id === 'surdo') return [z.ant === 1 && { txt: 'Falar da antena', f: () => abreFala(c.nome, ['O Abade me pediu para decidir. Ele acha que eu não escuto nenhum dos dois lados.', 'Você, que é de fora. Fica de pé ou desce?'], () => escolhas(c.nome, [{ txt: '"Deixa ele responder."', f: () => { z.voto = 1; P.conf(0.1); abreFala(c.nome, ['Hm. Fica.', 'Se ela responder, eu ponho a mão na madeira e te conto.']); } }, { txt: '"Manda descer."', f: () => { z.voto = -1; z.ant = -1; poeAntena(true); P.nova('desceu'); C.lembra('Pedi que a antena descesse. O Mosteiro continua só escutando.'); abreFala(c.nome, ['Hm. Desce.', 'Ele vai ficar triste. Triste passa. Resposta, não sei se passa.']); } }, { txt: 'Não sei', f: volta }])) }];
      if (c.id === 'vidro') return [P.tem('vidroRaio') && { txt: 'Pedir para soprar uma lente (um vidro de raio e nove cunhas)', off: P.falta(9), porque: 'Faltam cunhas.', f: () => { P.paga(9); P.tira('vidroRaio'); P.da('lenteRaio'); C.passaHoras(1); abreFala(c.nome, ['Olha por ela. Agora olha para mim. Não? Fica torto? Ótimo, é longe que ela enxerga.'], volta); } }, P.tem('vidroRaio') && { txt: 'Pedir um frasco de raio (um vidro de raio e seis cunhas)', off: P.falta(6), porque: 'Faltam cunhas.', f: () => { P.paga(6); P.tira('vidroRaio'); P.da('frascoRaio', 2); C.passaHoras(1); abreFala(c.nome, ['Prendi um restinho dele aí dentro. Não sacode.'], volta); } }, { txt: 'Perguntar como se pega vidro de raio', f: () => abreFala(c.nome, ['Ferro na areia, perto de onde já caiu. Sai de perto. Espera.', 'Quando cair, corre: vermelho ele sai inteiro. Escuro, sai pela metade.'], volta) }];
      if (c.id === 'teo') return [z.carta === 1 && { txt: 'Entregar a carta que estava nas Máquinas', f: () => { z.carta = 2; z.pai = 1; P.conf(0.3); P.nova('pai'); Z().disse.teo = 1; C.lembra('Achei a última carta do pai do Téo, dentro das Máquinas.'); abreFala(c.nome, ['Onde... É a letra dele. É a letra dele.', '"Antes da prova." Eu passei na prova.', 'Toma. Era para ele, quando eu achasse. É para quem achou.'], () => { P.da('luneta'); volta(); }); } }];
      return [];
    } };
  const P = criaRegiao(C, D), Z = P.Z, ant = C.coisas.filter(c => c.rgi === 'tempantena'), portas = C.coisas.filter(c => c.rgi === 'tempporta');
  const poeAntena = ja => { for (const c of ant) if (ja || eu.sub || dist(c, eu) > 1750) C.liga(c, Z().ant === 1); };
  function dia() { const z = Z(); if (z.ant === 1 && z.voto === 0 && G.dia - z.sobe >= 5) { z.ant = -1; P.nova('desceu'); } poeAntena(); }
  // ---------- a vigília ----------
  let vig = null; const naHora = () => C.hora() >= 23.4 || C.hora() < 0.8;
  function radio() {
    const z = Z(), noite = G.dia + (C.hora() < 12 ? -1 : 0); if (vig) return; if (!naHora()) { som.interferencia(); return abreFala('O rádio da vigília', ['Do tamanho de um altar. As válvulas estão mornas.', 'À meia-noite eles se sentam em volta. Agora ele só chia, baixo, para si mesmo.']); }
    if (z.vig === noite) return aviso('A vigília de hoje já foi.', 2); vig = { t: 0, noite, x: eu.x, y: eu.y }; eu.vx = eu.vy = 0; C.senta(true); som.interferencia(); aviso('Você se senta com eles. Ninguém fala.', 2.6);
  }
  function passoVigilia(dt) {
    if (!vig) return; vig.t += dt; if (Math.random() < dt * 0.12) som.interferencia();
    if (eu.caido || Math.hypot(eu.x - vig.x, eu.y - vig.y) > 26 || eu.estado === 'golpe' || eu.estado === 'rola') { vig = null; C.senta(false); aviso('A tábua range. Todas as cabeças viram para você, e o pedaço se perde.', 3); return; }
    if (vig.t < 26) return; const z = Z(), n = vig.noite; vig = null; C.senta(false); z.vig = n; eu.need.sono = 0; P.conf(0.08);
    if (z.ant === 1 && z.fala < RESPOSTA.length) { abreFala('O rádio', RESPOSTA[z.fala++]); if (z.fala === 1) { P.nova('respondeu'); C.lembra('O Irmão Eco respondeu à Torre. Alguma coisa respondeu de volta.'); } } else { abreFala('O rádio', PEDACO[z.ped++ % PEDACO.length]); if (z.ped === 1) C.lembra('Fiquei até o fim da vigília. Dormi sem dormir.'); }
  }
  // ---------- pescar raio: a vareta, a espera, o vidro quente ----------
  let vara = null, raios = [], cai = entre(12, 30); const PERTO = C.coisas.filter(c => (!c.oculto || c.rgi === 'tempantena') && ['vidro_raio', 'para_raio', 'antena'].includes(c.nome));
  const naTempestade = () => !eu.sub && C.regiao() === 'tempestade', pontoV = { tipo: 'ponto', usa: 'varaT', alcance: 90, x: 0, y: 0, dinamico: true };
  function interativos() { if (eu.sub) return []; if (vara) { Object.assign(pontoV, { x: vara.x, y: vara.y }); return dist(vara, eu) < 160 ? [pontoV] : []; } if (!naTempestade() || !P.tem('ferro') || !Z().viu.vidro) return []; const q = PERTO.find(c => !c.oculto && Math.abs(c.x - eu.x) < 260 && Math.abs(c.y - eu.y) < 220); if (!q) return []; Object.assign(pontoV, { x: eu.x + Math.cos(eu.ang) * 30, y: eu.y + Math.sin(eu.ang) * 20 }); return [pontoV]; }
  function vareta() {
    if (!vara) { const x = eu.x, y = eu.y - 26; return C.quebra({ x, y }, 1.4, () => { P.tira('ferro'); vara = { x, y, f: 'espera', t: entre(14, 34) }; som.em(x).acerto(0.4, false); aviso('A vareta canta baixinho no vento. Melhor não ficar do lado.', 2.6); }); }
    if (vara.f === 'espera') return aviso('Ela está zumbindo. Sai de perto.', 2); const q = vara, bom = q.t < 14; C.quebra(q, 1.2, () => { vara = null; P.da('vidroRaio', bom ? 2 : 1); C.treina('coleta', 0.2); som.achou(); if (bom) { eu.vida = Math.max(0.1, eu.vida - 0.02); aviso('Vermelho ainda. Sai inteiro, e leva um pouco da sua mão.', 2.8); } else aviso('Já esfriou. Quebra no meio quando você puxa.', 2.8); });
  }
  function raio(x, y) { raios.push({ x, y, t: 0, z: Array.from({ length: 9 }, () => entre(-34, 34)) }); som.em(x).erupcao(); C.clarao(0.5); C.treme(0.16); if (!eu.sub && Math.hypot(eu.x - x, eu.y - y) < 74 && eu.ifr <= 0) { eu.vida -= 0.4; C.vibra(1, 500); aviso('O raio não erra duas vezes. Você estava do lado do ferro.', 3); if (eu.vida <= 0) C.apaga(); } }
  function passoRaio(dt) {
    for (const r of raios) r.t += dt; raios = raios.filter(r => r.t < 0.45);
    if (vara) { vara.t += vara.f === 'espera' ? -dt : dt; if (vara.f === 'espera' && vara.t <= 0) { raio(vara.x, vara.y); vara.f = 'quente'; vara.t = 0; } else if (vara.f === 'quente' && vara.t > 240) vara = null; }
    if (naTempestade() && (cai -= dt) <= 0) { cai = entre(16, 48); const l = PERTO.filter(c => !c.oculto && dist(c, eu) < 1500 && dist(c, eu) > 130); if (l.length) { const c = l[R() * l.length | 0]; raio(c.x, c.y - 20); } }
  }
  // ---------- as Máquinas por dentro: cada raio lá fora liga tudo por uns segundos ----------
  const mq = { liga: 0, prox: 6, dor: 0 }, cor = C.bandidos.find(b => b.cacado === 'corisca'), noMaq = () => { const q = eu.sub && C.casaEm(eu.x, eu.y); return !!q && q.id === 'maquinasT'; };
  const FAIXA = [[Q0[0] + 1850, Q0[1] + 1000, 80, 440], [Q0[0] + 2520, Q0[1] + 1710, 300, 34], [Q0[0] + 1700, Q0[1] + 820, 420, 40], [Q0[0] + 3150, Q0[1] + 1100, 110, 34]];
  function acende(s = 4.2) { mq.liga = s; mq.prox = s + entre(6, 10); C.clarao(0.35); som.em(eu.x).erupcao(); C.treme(0.2); if (!Z().maqV) { Z().maqV = 1; aviso('Tudo acende de uma vez. As portas correm. Você tem uns segundos.', 3); } for (const c of portas) C.liga(c, false); }
  function passoMaquina(dt) {
    if (!noMaq()) { if (mq.liga > 0) mq.liga = 0; return; }
    if (mq.liga > 0) { mq.liga -= dt; mq.dor -= dt; if (mq.dor <= 0 && !eu.caido && eu.ifr <= 0 && FAIXA.some(([x, y, w, h], i) => ((G.t * 1.4 + i * 0.5) % 2 < 1) && eu.x > x && eu.x < x + w && eu.y > y && eu.y < y + h)) { mq.dor = 0.9; eu.vida -= 0.09; C.vibra(0.7, 160); som.em(eu.x).chia(); if (eu.vida <= 0) C.apaga(); } if (mq.liga <= 0) { som.em(eu.x).cascalho(0.4); for (const c of portas) if (Math.hypot(c.x - eu.x, c.y - eu.y) > 130) C.liga(c, true); } }
    else { for (const c of portas) if (c.oculto && Math.hypot(c.x - eu.x, c.y - eu.y) > 130) C.liga(c, true); if ((mq.prox -= dt) <= 0) acende(); }
  }
  function cuida(b, dt) { if (b !== cor || b.caido) return false; if (b.ia === 'luta') { if (mq.liga > 0) { b.fol = 1; b.equil = Math.max(b.equil, 0.6); if (!(b.disseT > G.t)) { b.disseT = G.t + 9; balao(b, ['Um! Dois! Três!', 'Sente? SENTE?', 'De novo! De novo!'][R() * 3 | 0], 2, 0); } b.cd = Math.min(b.cd || 0, 0.7); } else if (mq.prox < 0.4 && b.vida < 0.5) mq.prox = 0; } return false; }
  function gerador() { const z = Z(); if (P.tem('vidroRaio')) return escolhas('O gerador', [{ txt: 'Encaixar um vidro de raio', f: () => { P.tira('vidroRaio'); acende(48); aviso('O vidro acende por dentro. Desta vez a luz fica.', 3); } }, { txt: 'Bater na chapa', f: () => { mq.prox = 0.2; } }, P.tchau]); void z; mq.prox = Math.min(mq.prox, 0.5); som.em(eu.x).acerto(0.5, false); }
  function passo(dt) { P.passo(dt); passoVigilia(dt); passoRaio(dt); passoMaquina(dt); const z = Z(); for (const c of C.coisas) if (c.rgi === "tempmaq") c.usa = z.mach[c.i] ? null : 'achaT'; }
  function desenha(g) {
    if (vara && !eu.sub && naTela(vara)) { g.fillStyle = '#2a2620'; g.fillRect(vara.x - 3, vara.y - 52, 6, 54); g.fillStyle = '#8a8478'; g.fillRect(vara.x - 1, vara.y - 52, 2, 52); if (vara.f === 'quente') { const k = Math.max(0, 1 - vara.t / 14); g.fillStyle = k > 0 ? `rgb(${190 + 65 * k | 0},${90 + 60 * k | 0},50)` : '#5a6a70'; g.fillRect(vara.x - 12, vara.y - 10, 24, 12); g.fillRect(vara.x - 7, vara.y - 18, 14, 10); } }
    if (noMaq() && mq.liga > 0) for (const [i, [x, y, w, h]] of FAIXA.entries()) { const on = (G.t * 1.4 + i * 0.5) % 2 < 1; g.fillStyle = on ? 'rgba(180,220,255,.5)' : 'rgba(90,120,170,.22)'; g.fillRect(x, y, w, h); if (on) { g.fillStyle = '#f4fbff'; for (let k = 0; k < 7; k++) g.fillRect(x + ((k * 53 + G.t * 900) % w), y + ((k * 37 + G.t * 300) % h), 5, 3); } }
  }
  function ceu(g, ox, oy) { for (const r of raios) { const x = r.x - ox, y = r.y - oy, a = 1 - r.t / 0.45; for (const [w, c] of [[9, `rgba(140,170,255,${0.4 * a})`], [3, `rgba(255,255,240,${a})`]]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(x + r.z[0], y - 900); for (let i = 1; i < 9; i++) g.lineTo(x + r.z[i] * (1 - i / 9), y - 900 + i * 100); g.lineTo(x, y); g.stroke(); } } }
  const luzes = l => { for (const r of raios) l.push([r.x, r.y, 620, '200,215,255', 1 - r.t / 0.45]); if (vara && vara.f === 'quente' && vara.t < 14) l.push([vara.x, vara.y, 130, '255,140,60', 0.8]); if (noMaq() && mq.liga > 0) l.push([Q0[0] + 1900, Q0[1] + 1700, 900, '190,215,255', 0.8], [Q0[0] + 1900, Q0[1] + 760, 800, '190,215,255', 0.8], [Q0[0] + 3200, Q0[1] + 1750, 760, '190,215,255', 0.8], [Q0[0] + 3300, Q0[1] + 800, 760, '190,215,255', 0.8]); };
  const USA = {
    radioT: [() => (vig ? null : naHora() && Z().vig !== G.dia + (C.hora() < 12 ? -1 : 0) ? 'Sentar para a vigília' : 'Encostar no rádio'), radio], varaT: [() => (!vara ? 'Fincar uma vareta de ferro' : vara.f === 'espera' ? 'Olhar a vareta' : 'Tirar o vidro de raio'), vareta], antenaT: ['Olhar a antena', () => aviso(Z().fala ? 'Ela zumbe mesmo sem vento.' : 'Cobre, corda e teimosia. Cada raio que passa, ela se inclina um pouco.', 2.8)],
    cartaT: ['Ler os papéis na mesa', () => abreFala('Papéis do Mosteiro', ['Páginas e páginas de traços: curto, curto, longo. Datas de cem anos.', 'Numa margem, letra de criança: "e se for só saudade?"'])], geradorT: ['Mexer no gerador', gerador], painelT: ['Olhar o painel', () => abreFala('O painel', ['Quarenta luzes apagadas e uma etiqueta em cada: ÁGUA, LUZ, ELEVADOR, VOZ.', 'A da VOZ está gasta de tanto dedo.'])],
    achaT: ['Procurar aqui', c => { if (ACHA[c.i][0] === 'carta') return C.quebra(c, 1.4, () => { Z().mach[c.i] = G.dia; c.usa = null; Z().carta = 1; som.achou(); abreFala('Uma carta que não foi mandada', CARTA); }); if (ACHA[c.i][0] === 'caixaF') return C.quebra(c, 1.4, () => { Z().mach[c.i] = G.dia; c.usa = null; P.da('kitReparo'); som.achou(); aviso(ACHA[c.i][2], 3.2); }); P.revira(c, 'mach', ACHA); }],
  };
  function comeca(d) { P.comeca(d); vig = null; vara = null; raios = []; cai = 20; Object.assign(mq, { liga: 0, prox: 6, dor: 0 }); for (const c of portas) C.liga(c, true); poeAntena(true); }
  return { ...P, comeca, passo, dia, cuida, desenha, ceu, luzes, USA, interativos, clareia: (id, e) => (id === 'maquinasT' && mq.liga > 0 ? 0.15 : e), mq, acende, portas, cor2: cor, vig: () => vig, vara: () => vara, raio, poeAntena, NOVAS, OI, corisca: cor, FAIXA };
}
function null0() { return 0; }
