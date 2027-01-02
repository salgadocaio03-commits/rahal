// Rahal, mini jogo: Beira-Funda, a aldeia em cima do lago do Verde (26/12/2026). Nove pessoas com casa e hora para tudo, o ofício de
// colher e misturar, a mata que recua ou volta em redor da serraria e o hospital alagado. Nada avisa nem vira lista.
// Estado que o save guarda: G.reg.verde.
import { criaRegiao } from './regiao.js?v=93';
import { dentroDe, some, dicas } from './povoado.js?v=93';
import { viva, sala, ALAGADO, H0 } from './salas.js?v=93';
import { LAG, SERR, ENG, HOSPITAL, MATA, PLANTAS, porta, naPrancha } from './fora.js?v=93';
const L = (dx, dy, ex) => ({ x: LAG.x + dx, y: LAG.y + dy, ...ex }), PB = porta('piabaV'), PC = porta('cumbucaV'), PN = porta('canicoV'), B = dentroDe(sala('piabaV'), PB), M = dentroDe(sala('cumbucaV'), PC), N = dentroDe(sala('canicoV'), PN), CURR = L(-620, 780);
const GENTE = [
  ['piaba', 'Dona Piaba', 'a Dona Piaba', 'celeste', 1, [[5, B(400, 250)], [15, L(-300, 24, { ronda: 40, chato: 0.2 })], [17, B(400, 250)], [23, some(B(400, 150))]]],
  ['cumbuca', 'Mestre Cumbuca', 'o Mestre Cumbuca', 'andarilho', 0, [[6.5, M(330, 214)], [21.5, some(M(500, 170))]]],
  ['moema', 'Moema', 'a Moema', 'zuleica', 1, [[5.5, L(-180, 34, { dir: 4 })], [19, B(200, 380)], [22, some(PB)]]],
  ['canico', 'Caniço', 'o Caniço', 'andarilho', 0, [[5, L(470, 36, { dir: 4, pesca: 1 })], [11.5, N(200, 330)], [14, L(300, 30, { ronda: 30, chato: 0.2 })], [18.5, N(200, 330)], [22, some(PN)]]],
  ['tainha', 'Tainha', 'o Tainha', 'andarilho', 0, [[5.5, { x: SERR.x - 330, y: SERR.y + 250, ronda: 60, corta: 1 }], [18, N(420, 330)], [21.6, some(PN)]]],
  ['garca', 'Vó Garça', 'a Vó Garça', 'celeste', 1, [[6, L(110, 20, { dir: 4, remenda: 1 })], [18, B(560, 250)], [20.5, some(PB)]]],
  ['pitu', 'Pitu', 'Pitu', 'andarilho', 0, [[7, L(-15, 300, { ronda: 60, chato: 2 })], [12, L(-90, 668, { ronda: 60 })], [18, B(300, 330)], [20, some(PB)]]],
  ['barreiro', 'Zé do Barreiro', 'o Zé do Barreiro', 'andarilho', 0, [[5.5, { x: CURR.x + 20, y: CURR.y + 6, ronda: 40 }], [18.6, B(620, 380)], [22, some(PB)]]],
  ['jurema', 'Jurema Pé-Mole', 'a Jurema', 'zuleica', 1, [[6, L(-160, 640, { dir: 0 })], [13, L(520, 30, { dir: 0 })], [18, B(120, 390)], [23, some(PB)]]],
];
export const DICA = dicas(GENTE), MERC = { id: 'jurema', nome: 'Jurema Pé-Mole', folha: 'zuleica', arma: 'faca', estilo: 'faca', preco: 55, ela: true, x: LAG.x, y: LAG.y + 700, cab: null, roupa: {}, lar: 'Beira-Funda', vida: 1.1, desc: 'Eu ando no mato e o mato não conta. Quem anda atrás de mim, ele também não conta.' };
export const LUTA = [...['lanca', 'faca', 'arcoCipo'].map((arma, i) => ({ arma, x: 760, y: 3000 + i * 60, nome: 'Folheiro', grupo: 'folheiros', vida: 1.2, roupa: { tronco: 'mantoF', cabeca: 'capuz' } })),
  { arma: 'faca', x: H0[0] + 2920, y: H0[1] + 500, dentro: true, nome: 'Sangrador', grupo: 'sumido', cacado: 'sangrador', vida: 1.95, manha: 3, roupa: { tronco: 'sobretudo', cabeca: 'lenco', pernas: 'calca' } }];
export const QUADRO = [{ id: 'sangrador', nome: 'Sangrador', paga: 200, longe: true, onde: 'era médico; opera quem não pediu, em algum lugar com água no chão, na Cidade engolida' }];
export const PROSA = {
  piaba: [['Aqui embaixo é fundo. Quão fundo? Meu pai soltou uma corda com pedra e a corda acabou.'], ['Rede balança com a água. Quem dorme aqui sonha que está indo embora. Acorda e não foi.'], ['Todo dia eu cozinho para nove e aparecem onze. A panela já sabe.'], ['O Caniço e o Tainha brigam por árvore. Dormem na mesma rede. Vai entender gente.']],
  cumbuca: [['Remédio é veneno com paciência.'], ['Planta não cura ninguém. Ela tem os assuntos dela. A gente é que se mete.'], ['Errei uma mistura em toda a minha vida. As outras foram aprendizado.'], ['A flor só abre de noite porque de dia todo mundo olha. Eu também seria assim.']],
  moema: [['Remo não empurra a água. Ele pede licença.'], ['Já levei gente que não voltou. A canoa voltou. Eu não pergunto para ela.'], ['A Cidade engolida não foi engolida. Ela se deitou. O mato só cobriu.']],
  canico: [['Peixe não morde anzol. Peixe morde a curiosidade.'], ['Cada tora que passa boiando aqui embaixo, eu sei quem cortou. E de noite ele me pergunta o que tem para jantar.'], ['A Folha não fala com a gente. Fala perto da gente. Já é muito.']],
  tainha: [['Eu corto o que cai na mão. Se eu não cortar, a Dona Serra põe outro, e o outro não planta depois.', 'Eu planto. Não conta para ela.'], ['Ele acha que árvore é gente. Eu acho que gente é gente. A janta sai fria do mesmo jeito.'], ['O machado pesa mais na volta.']],
  garca: [['Buraco de rede é porta de peixe. Eu fecho porta o dia inteiro.'], ['Fui nova na serraria, sabia? Quando a serra ainda era de mão e a mata encostava no galpão.'], ['Ouço pouco. O que eu ouço, eu guardo. O que eu guardo, esqueço. É assim que se vive muito.']],
  pitu: [['Eu sei andar embaixo da tábua! Tem um bicho lá que tem cara de gente cansada!'], ['Se você jogar uma pedra no meio do lago, demora sete para fazer barulho no fundo. Eu contei até sete. Eu só sei até sete.'], ['A Vó Garça disse que eu nasci dentro de um pote. É por isso que eu ando com um.']],
  barreiro: [['Capivarão é um bicho que já entendeu tudo e resolveu ficar deitado.'], ['Onça passa, vê o capivarão, senta. Não sei o que ele diz para ela.'], ['Eu crio, mas quem me criou foi a avó deste aqui.']],
  jurema: [['Mato não esconde quem tem pressa.'], ['Aprendi a andar com uma onça. Ela não sabia que estava ensinando. Ou sabia.'], ['Piso de lado, primeiro o dedo mínimo. Tenta. Agora tenta sem rir.'], ['Os da Folha me conhecem. Eu passo, eles olham para o outro lado. É o jeito deles de dizer bom dia.']],
};
const OI = {
  piaba: [['Olha a cabeça na rede, olha o pé na tábua solta. Pronto, chegou em Beira-Funda.', 'Eu sou a Piaba. Tem peixe, tem rede e tem conversa. O peixe é o melhor dos três.'], ['Entra. O caldo está no fogo desde ontem.'], ['Pisa leve, que a tábua ouve.']],
  cumbuca: [['Não encoste em nada. Isso cura. Isso mata. Isso ali eu ainda não sei.', 'Cumbuca. A mesa é minha, mas mistura quem quiser. Só limpa depois.'], ['Trouxe flor? Trouxe raiz? Então trouxe dúvida. Também serve.'], ['Hm. Você está com cara de quem precisa de um chá e de um conselho. Só tenho o chá.']],
  moema: [['Para a Cidade engolida é por aqui. Por terra também dá, se você gosta de lama no joelho.'], ['A água hoje está lisa. Bom dia para ir, ruim para se esconder.'], ['Senta no meio. Não balança.']],
  canico: [['Psiu. ...Ah, foi embora. Tudo bem. Ele volta, eu fico.', 'Caniço.'], ['Está mordendo pouco. Muita serragem na água.'], ['Chega para lá, sua sombra está em cima do peixe.']],
  tainha: [['Se veio falar de árvore, entra na fila. O primeiro da fila mora comigo.', 'Tainha.'], ['Dia comprido. O tronco era mais velho do que a minha avó.'], ['Cuidado com o machado. Ele não distingue.']],
  garca: [['Hein? Ah. Senta aí, segura esta ponta.'], ['Voltou? Eu nunca me lembro se a pessoa foi.'], ['Segura a ponta. Isso. Quem segura a ponta é da casa.']],
  pitu: [['Você é grande! Você é de onde? Lá tem água? Por que você não tem um pote?'], ['Oi de novo! Eu cresci!'], ['Eu vi um peixe do meu tamanho! Ele também me viu!']],
  barreiro: [['Encosta devagar. Isso. Ele deixa. Ele deixa tudo.', 'Zé do Barreiro. Crio capivarão. Quer dizer: moro perto deles.'], ['Este aqui hoje deu dois passos. Estava agitado.'], ['Fala baixo que ele está pensando.']],
  jurema: [['Você fez barulho três vezes da estrada até aqui. Contei.', 'Jurema. Se for entrar no mato, me chama antes.']],
};
const NOVAS = {
  recuou: { piaba: ['Olhei para o lado da serraria hoje e vi o céu. Ali nunca teve céu.'], canico: ['Não estou falando com ele. Diz para ele que a janta está na panela.'], tainha: ['Eu sei o que você vai dizer. Ele já disse. Duas vezes, dormindo.'], garca: ['Está ventando aqui dentro. Antes não ventava.'], cumbuca: ['A raiz-funda está ficando rasa. Entendeu o problema?'] },
  voltou: { piaba: ['O mato chegou de novo na cerca da serraria. A Dona Serra jogou um balde nele. Um balde!'], canico: ['Escuta. Sapo. Fazia dois anos que não tinha sapo daquele lado.'], tainha: ['Hoje cortei nada. Fiquei sentado. Foi bom. Não conta para ela.'], jurema: ['O mato cresceu para o lado certo. Alguém ajudou. O mato reparou.'] },
  serra: { tainha: ['Quebraram a serra. Ganhei uns dias em casa. Eu devia estar bravo, não devia?'], canico: ['Que silêncio. Foi você? Não responde.'], piaba: ['Diz que a serra parou. Diz que foi sozinha. Serra não para sozinha.'] },
  traiu: { piaba: ['Contaram da escada. Alguém daqui contou, ou alguém que passou por aqui.'], canico: ['Eu mostrei a escada para uma pessoa só. Uma.'], jurema: ['Os da Folha olharam para mim hoje. Fazia dez anos que não olhavam.'], cumbuca: ['Tem veneno que não se mistura. Já vem pronto.'], garca: ['Hoje eu estou ouvindo pouco. Hoje eu não estou ouvindo nada.'] },
  limite: { piaba: ['Fincaram estaca azul. De um lado corta, do outro não. Demorou só a minha vida inteira.'], canico: ['Ele chegou em casa e disse: até a estaca. Só isso. Eu servi a janta.'], tainha: ['Até a estaca. Depois da estaca, o machado fica no ombro. Dá para viver assim. Dava desde sempre.'], garca: ['Estaca azul? No meu tempo era vermelha.'], jurema: ['A Folha tirou uma estaca do lugar. Um palmo. Para o lado deles não: para o lado da serra. Acho que é um agradecimento.'] },
};
const MISTURA = { 'florNoite+raizFunda': 'balsamo', 'florNoite+lodoAzul': 'olhoCoruja', 'lodoAzul+raizFunda': 'cheiroMato' }, NOME = { florNoite: 'flor-da-noite', raizFunda: 'raiz-funda', lodoAzul: 'lodo-azul', erva: 'erva', remedio: 'casca-amarga' };
const ACHA = [['remedio', 3, 'Casca-amarga, em vidros com o nome de gente. Três ainda prestam.'], ['cunha', 46, 'No fundo do baú, dentro de uma luva de borracha: cunhas, contadas em maços.'], ['agulhaLinha', 1, 'Agulha curva e linha. Alguém costurava bem aqui.'], ['balsamo', 2, 'Dois potes de bálsamo, selados com cera. Do Mestre Cumbuca, pela letra.'], ['cunha', 84, 'O cofre da farmácia do hospital. A água nunca chegou nele. Você chegou.'], ['olhoCoruja', 2, 'Colírio. O rótulo diz "para o turno da noite".']];
const VOLTA = 3;   // dias até a planta nascer de novo

export function cria(C) {
  const { G, eu, dist, R, entre, abreFala, escolhas, som, balao, aviso, naTela } = C, nos = () => C.bandidos.filter(b => b.grupo === 'serra');
  const D = { id: 'verde', L: LAG, GENTE, SALAS: ['piabaV', 'cumbucaV', 'canicoV'].map(viva), merc: 'jurema', saida: PB, OI, NOVAS, raio: 2600,
    novo: () => ({ mata: 9, fase: 9, lim: 0, serra: 0, plantou: 0, tora: 0, traiu: 0, plantas: PLANTAS.map(() => 0), hosp: ACHA.map(() => 0), pitu: 0, raide: 0 }),
    FALA_RUA: { pesca: ['Vem... vem...', 'Quase.', 'Hm.'], corta: ['Tóc. Tóc.', 'Madeira!', 'Este é o último. De hoje.'], remenda: ['Fecha a porta, peixe.', 'Onde eu estava?', 'Um nó, dois nós...'] },
    PAPO: [['canico', 'tainha', 'Quantas hoje?', 'Duas.', 'Duas o quê?', '...Três.'], ['piaba', 'moema', 'Levou alguém?', 'Levei. Trouxe o remo.'], ['garca', 'pitu', 'Não corre na tábua!', 'Eu não estou correndo! Eu estou caindo para a frente!'], ['piaba', 'barreiro', 'O bicho comeu a minha horta.', 'Ele achou ela bonita.'], ['piaba', 'garca', 'Quer caldo?', 'Hein?', 'CALDO!', 'Não precisa gritar.'], ['jurema', 'piaba', 'Tem peixe?', 'Você entrou e eu não ouvi. De novo.']],
    FRIO: ['Hoje a tábua está cheia.', 'Hm.', 'A escada. Você contou da escada.'],
    SERV: { piaba: { cama: 6, camaTxt: 'Dormir numa rede', prato: [3, 0.5, -0.3, 'Comer o caldo de peixe', ['Quente, grosso, com espinha. Você come tudo e fica olhando a tigela.']], boatos: 1 }, cumbuca: { loja: 'cumbuca', cura: [9, 0.7, ['Folha mascada, pano, um nó. "Não molha." Lá fora só tem água.']] }, barreiro: { bicho: 'capivarao', bichoTxt: 'Comprar o Capivarão', comida: ['forragem', 'Comprar um fardo de forragem', 14] } },
    boatos: z => [['Tem um hospital na Cidade engolida. A água entrou, os doentes saíram, o médico ficou.'], ['A flor-da-noite abre quando o Pitu dorme. Ninguém consegue mostrar para o coitado.'], [z.mata < 6 ? 'A mata em volta da serraria está sumindo. Um toco novo por dia. A Folha não vai olhar para sempre.' : 'A mata está empatando com a serra. Por enquanto.'], ['Lá na Cidade tem uma bomba velha. Se ela rodar, dizem que a água escorre até dos lugares onde ninguém pediu.'], ['O capivarão atravessa o lago. Não nada: anda. O fundo respeita ele.']],
    ops(c, z, volta) {
      const T = P.tem;
      if (c.id === 'cumbuca') return [G.membro.servico('cumbuca', c, volta), z.conf >= 0 && { txt: 'Perguntar o que mistura com o quê', f: () => abreFala(c.nome, [['Flor e raiz fecham ferida. O resto você descobre. Eu descobri.'], ['A flor com o lodo faz enxergar no escuro. Já fez outra coisa, quando eu errei a mão. Foi um mês ruim.'], ['Raiz com lodo tira o cheiro de gente. Bicho não acha, namorado também não.']][G.dia % 3], volta) }];
      if (c.id === 'moema') return [{ txt: 'Ir de canoa até a Cidade engolida (seis cunhas)', off: P.falta(6), porque: 'Faltam cunhas.', f: () => { P.paga(6); C.leva(HOSPITAL.x - 60, HOSPITAL.y + 190, 1.5); aviso('A canoa encosta sem barulho. A Moema já está virando o remo.', 3); } }];
      if (c.id === 'garca') return [{ txt: 'Segurar a ponta da rede (uma hora)', off: z.rede === G.dia, porque: 'Por hoje a rede está pronta.', f: () => { z.rede = G.dia; C.passaHoras(1); P.conf(0.06); P.da('peixeAssado'); abreFala(c.nome, ['Pronto. Leva este peixe. Não é pagamento, é que sobrou.', 'Sobrou porque eu fiz a mais. Fiz a mais porque você ia segurar a ponta.'], volta); } }];
      if (c.id === 'pitu') return [{ txt: 'Pedir para mostrar uma coisa', f: () => { z.pitu = 1; abreFala('Pitu', ['Está bem! Mas é segredo! Atrás do lago, para lá, tem um botão feio no chão.', 'De noite ele acende! Eu nunca vi, a Dona Piaba me põe para dormir. Se você vir, me conta a cor!'], volta); } }, z.pitu === 1 && T('florNoite') && { txt: 'Mostrar a flor-da-noite', f: () => { z.pitu = 2; P.conf(0.1); P.tira('florNoite'); abreFala('Pitu', ['...', 'Ela é AZUL! Não. Ela é da cor de quando a gente fecha o olho!', 'Toma. É meu pote de reserva. Tem coisa dentro.'], () => { P.da('madreperola'); volta(); }); } }];
      if (c.id === 'canico') return [z.lim === 0 && (z.plantou || z.serra) && { txt: 'E se a serra parasse numa linha?', f: () => { z.lim = 1; abreFala(c.nome, ['Uma linha. De um lado corta, do outro não.', 'A Folha aceita linha. Ela gosta de linha. Quem não gosta é a Dona Serra.', 'Fala com ele. Comigo ele não conversa de serviço.'], volta); } }];
      if (c.id === 'tainha') return [
        { txt: 'Vender madeira para a serraria (quatro, por trinta cunhas)', off: T('madeira') < 4, porque: 'Precisa de quatro madeiras.', f: () => { P.tira('madeira', 4); eu.corpo.cunhas += 30; som.moeda(); z.tora++; z.mata = Math.max(0, z.mata - 0.35); abreFala(c.nome, ['Tronco bom. Vai para o carro de hoje.', 'Se ele perguntar, foi vento que derrubou.'], volta); } },
        z.lim === 1 && { txt: 'O Caniço aceita uma linha. E vocês?', f: () => { z.lim = 2; abreFala(c.nome, ['Ele disse isso? Com essas palavras?', '...A Dona Serra conta tora, não conta árvore. Se a conta fechar, ela não olha para onde.', 'Me traz dez madeiras de outro lugar, para cobrir o mês. O resto eu falo.'], volta); } },
        z.lim === 2 && { txt: 'Entregar as dez madeiras do acordo', off: T('madeira') < 10, porque: 'Precisa de dez madeiras.', f: () => { P.tira('madeira', 10); z.lim = 3; P.conf(0.4); C.lembra('Ajudei a pôr uma linha entre a mata e a serra.'); abreFala(c.nome, ['Fechou a conta. Fechou.', 'Amanhã a gente finca. Azul, que é a cor que os dois lados enxergam.'], volta); } },
        !z.traiu && z.lim < 3 && { txt: 'Contar onde fica a escada da Folha', f: () => abreFala(c.nome, ['Você tem certeza? Se eu souber, a Dona Serra sabe. É assim que funciona trabalhar para alguém.'], () => escolhas(c.nome, [{ txt: 'Contar', f: () => { z.traiu = G.dia; z.lim = 0; P.conf(-0.7); G.verde.conf = Math.max(-1, (G.verde.conf || 0) - 0.5); eu.corpo.cunhas += 120; som.moeda(); P.nova('traiu'); C.lembra('Contei para a serraria onde fica a escada da Folha. Pagaram cento e vinte.'); abreFala(c.nome, ['...', 'A Dona Serra mandou isto. Cento e vinte. Eu queria não ter perguntado.']); } }, { txt: 'Deixar para lá', f: volta }])) }];
      return [];
    } };
  const P = criaRegiao(C, D), Z = P.Z;
  // ---------- a mata em redor da serraria: árvore por árvore ----------
  const doTipo = k => C.coisas.filter(c => c.rgi === 'verde' + k), mata = doTipo('mata'), toco = doTipo('toco'), estacas = doTipo('limite'), plantas = doTipo('planta'), porao = C.coisas.filter(c => c.rgi === 'verdefundo'), mesa = C.coisas.find(c => c.nome === 'mesa_serra');
  const longe = c => eu.sub || dist(c, eu) > 1750;
  function poeMata(ja = false) { const n = Math.round(Z().mata); MATA.forEach((q, i) => { if (!ja && !longe(q)) return; const de = mata.find(c => c.i === i), t = toco.find(c => c.i === i); if (de) C.liga(de, i < n); if (t) C.liga(t, i >= n); }); for (const e of estacas) C.liga(e, Z().lim >= 4); }
  const quebrada = () => Z().serra > G.dia;
  function dia() {
    const z = Z(); if (z.lim === 3) { z.lim = 4; z.mata = Math.max(z.mata, 9); P.nova('limite'); }
    const semDona = nos().length && nos()[0].caido;   // a serraria sem a Dona Serra não corta
    z.mata += z.lim >= 4 ? (z.mata < 11 ? 0.2 : 0) : quebrada() || semDona ? 0.5 : z.traiu ? -0.9 : -0.3; z.mata = Math.max(0, Math.min(14, z.mata));
    if (z.fase > 5 && z.mata <= 5) { z.fase = 5; P.nova('recuou'); } else if (z.fase < 12 && z.mata >= 12) { z.fase = 12; P.nova('voltou'); } else if (z.mata > 7 && z.mata < 11) z.fase = 9;
    if (z.mata <= 4 && !quebrada() && z.raide < G.dia && !semDona && z.lim < 4) { z.raide = G.dia + 9; z.vem = 1; }
    poeMata();
  }
  // a Folha perde a paciência: de noite, três deles vêm quebrar a serra
  const RAIDE = P.visita({ grupo: 'folheiros', quem: [['Folheiro', 'andarilho', 'folheiro'], ['Folheiro', 'andarilho', 'folheiro'], ['Folheiro', 'andarilho', 'folheiro']], de: { x: SERR.x - 1500, y: SERR.y + 420 }, perto: r => !eu.sub && dist(SERR, eu) < r, espera: 10, ate: () => (mesa ? { x: mesa.x - 90, y: mesa.y + 70 } : SERR),
    chega: a => balao(a, 'Chega.', 2.4, 0), sozinho: () => { Z().serra = G.dia + 8; P.nova('serra'); if (mesa && dist(mesa, eu) < 1400) som.em(mesa.x).cascalho(1); },
    conversa(a, q) { abreFala('Folheiro', ['Sai da frente. A árvore não pode vir, então viemos nós.'], () => escolhas('Folheiro', [{ txt: 'Sair da frente', f: () => { P.conf(0.05); G.verde.conf = Math.min(1, (G.verde.conf || 0) + 0.05); } }, { txt: 'Defender a serra', f: () => { P.conf(-0.2); G.verde.conf = Math.max(-1, (G.verde.conf || 0) - 0.3); RAIDE.briga('Então você também.'); } }])); }, venceu() { C.lembra('Os da Folha vieram quebrar a serra de noite. Eu não deixei.'); }, perdeu() { Z().serra = G.dia + 8; } });

  // ---------- colher, misturar ----------
  const noite = () => C.hora() >= 19 || C.hora() < 5.5, pronta = c => { const d = Z().plantas[c.i]; return (!d || G.dia - d >= VOLTA) && (PLANTAS[c.i][0] !== 'florNoite' || noite()); };
  function colhe(c) { const id = PLANTAS[c.i][0]; C.quebra(c, id === 'raizFunda' ? 1.8 : 1, () => { Z().plantas[c.i] = G.dia; som.cata(); P.da(id, 2); C.treina('coleta', 0.15); if (Math.random() < 0.02) P.da(id); aviso({ florNoite: 'Você corta duas flores. Elas continuam acesas na mão.', raizFunda: 'A raiz sai comprida, com terra e tudo.', lodoAzul: 'Frio. Os dedos ficam dormentes.' }[id], 2.4); }); if (id === 'raizFunda') eu.acao.gesto = 'terra'; }
  function mesaV() {
    const l = ['florNoite', 'raizFunda', 'lodoAzul', 'erva', 'remedio'].filter(id => P.tem(id)), S = 'A mesa do Mestre Cumbuca';
    if (!l.length) return abreFala(S, ['Potes, um pilão, uma colher que já foi reta. Falta o que misturar.', 'Mato, raiz, coisa da beira da água: tudo que ele usa nasce aqui em volta.']);
    escolhas(S, [...l.map(a => ({ txt: 'Pôr no pilão: ' + NOME[a], f: () => escolhas('E junto com ' + NOME[a], [...l.filter(b => b !== a).map(b => ({ txt: NOME[b][0].toUpperCase() + NOME[b].slice(1), f: () => mistura(a, b) })), { txt: 'Tirar do pilão', f: mesaV }]) })), P.tchau]);
  }
  function mistura(a, b) { const k = [a, b].sort().join('+'), sai = MISTURA[k] || 'caldoRuim'; P.tira(a); P.tira(b); C.quebra({ x: eu.x, y: eu.y - 30 }, 2.2, () => { P.da(sai); C.treina('cura', 0.25); som.achou(); aviso(sai === 'caldoRuim' ? 'Ficou marrom, com um cheiro que não se esquece. Caldo ruim.' : 'Ficou do jeito certo: ' + P.ITENS[sai].nome.toLowerCase() + '.', 3); }); }
  function planta(c) {
    const op = [['muda', 'Plantar uma muda'], ['raizFunda', 'Fincar uma raiz-funda']].filter(([id]) => P.tem(id)); if (!op.length) return abreFala('O toco', ['Fresco ainda. A seiva escorre devagar, como quem não entendeu.', 'Uma muda, ou uma raiz boa, e daqui a uns dias ninguém diria.']);
    escolhas('O toco', [...op.map(([id, txt]) => ({ txt, f: () => { C.quebra(c, 2, () => { P.tira(id); const z = Z(); z.plantou++; z.mata = Math.min(14, z.mata + 1); P.conf(0.05); G.verde.conf = Math.min(1, (G.verde.conf || 0) + 0.04); som.cata(); C.liga(c, false); aviso('A terra fecha em volta. Amanhã tem uma folha aqui, se ninguém pisar.', 3); }); eu.acao.gesto = 'terra'; } })), { txt: 'Deixar', f: () => {} }]);
  }
  function quebraSerra(c) {
    if (quebrada()) return aviso('Quebrada. Um dente sim, um dente não.', 2.4);
    if (nos().some(b => !b.caido && !b.oculto && !b.dorme && dist(b, eu) < 700)) { som.nao(); return aviso('Tem gente da serraria olhando.', 2.2); }
    C.quebra(c, 4, () => { Z().serra = G.dia + 8; som.em(c.x).cascalho(1); C.barulho(c.x, c.y, 700); P.conf(0.1); G.verde.conf = Math.min(1, (G.verde.conf || 0) + 0.12); P.nova('serra'); C.lembra('Quebrei a serra da serraria.'); aviso('O dente grande salta e some na serragem. Vai levar uma semana para consertar.', 3.4); }); eu.acao.gesto = 'pica';
  }
  // ---------- o hospital ----------
  const seca = () => !!G.verde.bomba, naAgua = o => !seca() && ALAGADO.some(([x, y, w, h]) => o.x > x - 30 && o.x < x + w + 30 && o.y > y && o.y < y + h + 40), noHosp = () => { const q = eu.sub && C.casaEm(eu.x, eu.y); return !!q && q.id === 'hospitalV'; };
  const sang = C.bandidos.find(b => b.cacado === 'sangrador'); let pinga = 0, fugiu = 0, ondas = [];
  function cuida(b, dt) {
    if (b !== sang || b.caido) return false;
    if (b.ia !== 'luta') { fugiu = 0; if (noHosp() && eu.correndo && naAgua(eu) && dist(b, eu) < 2400 && !b.ouviu) { b.ouviu = 6; b.dorme = false; balao(b, 'Paciente novo.', 2.4, 0); som.sussurro(); b.ang = Math.atan2(eu.y - b.y, eu.x - b.x); } if (b.ouviu) { b.ouviu -= dt; if (b.ouviu <= 0) b.ouviu = 0; if (dist(b, eu) > 90 && dist(b, eu) < 2400) { P.vai(b, eu.x, eu.y, 118, dt, 60); return true; } } return false; }
    if (!fugiu && b.vida < 0.4) { fugiu = 6; b.sangra = 0; balao(b, 'Um momento. Só dois pontos.', 2.2, 0); }
    if (fugiu > 1) { fugiu -= dt; if (dist(b, eu) > 150) { C.anda(b, 0, 0, dt); b.vida = Math.min(0.65, b.vida + dt * 0.07); return true; } const d = dist(b, eu) || 1; C.anda(b, (b.x - eu.x) / d * 190, (b.y - eu.y) / d * 140, dt); C.move(b, dt); return true; }
    return false;
  }
  function passo(dt) {
    P.passo(dt); RAIDE.passo(dt); const z = Z();
    if (z.vem && C.hora() >= 22) { z.vem = 0; if (!eu.sub && dist(SERR, eu) < 2200) RAIDE.comeca(); else { z.serra = G.dia + 8; P.nova('serra'); } }
    for (const c of porao) C.liga(c, !seca()); P.pega('hosp', 'achaH');
    if (noHosp() && naAgua(eu) && Math.hypot(eu.vx, eu.vy) > 30 && (pinga -= dt) < 0) { pinga = eu.correndo ? 0.2 : 0.42; ondas.push({ x: eu.x, y: eu.y, t: 0 }); if (ondas.length > 14) ondas.shift(); som.passo(eu.correndo, false); if (eu.correndo) C.barulho(eu.x, eu.y, 900); }
    for (const o of ondas) o.t += dt; if (ondas.length && ondas[0].t > 1.2) ondas.shift();
  }
  // o que cresce no chão, desenhado em baixo de quem passa
  function desenha(g) {
    if (!eu.sub) for (const c of plantas) { if (!naTela(c) || Z().plantas[c.i] && G.dia - Z().plantas[c.i] < VOLTA) continue; const id = PLANTAS[c.i][0], im = C.ICONE[id]; if (id === 'florNoite' && !noite()) { g.fillStyle = '#3e5a34'; g.fillRect(c.x - 5, c.y - 10, 10, 10); g.fillStyle = '#5a7a44'; g.fillRect(c.x - 3, c.y - 13, 6, 6); continue; } g.drawImage(im, c.x - 17, c.y - 30, 34, 34); }
    if (eu.sub && ondas.length && noHosp()) { g.lineWidth = 2; for (const o of ondas) { g.strokeStyle = `rgba(210,244,236,${0.4 * (1 - o.t / 1.2)})`; g.beginPath(); g.ellipse(o.x, o.y + 2, 12 + o.t * 34, 5 + o.t * 14, 0, 0, 7); g.stroke(); } }
  }
  const luzes = l => { if (!eu.sub && noite()) for (const c of plantas) if (PLANTAS[c.i][0] === 'florNoite' && pronta(c) && naTela(c)) l.push([c.x, c.y - 14, 70, '170,160,255', 0.5]); };
  const USA = {
    colheV: [c => (pronta(c) ? 'Colher ' + NOME[PLANTAS[c.i][0]] : Z().plantas[c.i] && G.dia - Z().plantas[c.i] < VOLTA ? null : 'Olhar o botão fechado'), c => (pronta(c) ? colhe(c) : abreFala('Um botão', ['Verde, fechado, feio. Parece esperar alguma coisa.']))], mesaV: ['Usar a mesa de misturas', mesaV], tocoV: ['Olhar o toco', planta], serraQ: [() => (quebrada() ? 'Olhar a serra quebrada' : 'Quebrar a serra'), quebraSerra], canoaV: ['Olhar a canoa', () => aviso('Presa por um nó. A Moema leva, se você falar com ela.', 2.4)],
    bilheteV: ['Ler o bilhete na mesa', () => abreFala('Bilhete, duas letras', Z().lim >= 4 ? ['"Até a estaca. Fiz peixe."', '"Até a estaca. Volto cedo."'] : ['"Tem peixe na panela. Não quero saber quantas foram."', 'Embaixo, em letra maior: "Foram duas. Plantei quatro."'])],
    achaH: ['Procurar aqui', c => P.revira(c, 'hosp', ACHA)], escalaV2: ['Ler o quadro de chaves', () => abreFala('O quadro de chaves', ['Trinta ganchos, vinte e nove chaves. Falta a do centro cirúrgico.', 'Embaixo, a escala do plantão: o mesmo nome em todos os dias, até acabar o papel.'])], paredeH: ['Ler a parede', () => abreFala('Riscos na parede', ['A altura da água, marcada dia por dia. Sobe, sobe, sobe.', seca() ? 'O último risco é o seu tornozelo seco.' : 'O último risco está abaixo do seu joelho. Ela desceu um pouco. Ou alguém parou de marcar.'])],
    fichaH: ['Ler a ficha na cama', () => abreFala('Ficha do paciente', ['Nome: (em branco). Queixa: (em branco). Operado: sim.', 'Operado: sim. Operado: sim. Operado: sim.'])],
  };
  function comeca(d) { P.comeca(d); fugiu = 0; ondas = []; RAIDE.zera(); poeMata(true); }
  return { ...P, comeca, passo, dia, cuida, desenha, luzes, USA, visitas: [RAIDE], naAgua, noHosp, mata, toco, sang, poeMata, quebrada, mistura, pronta, plantas, NOVAS, OI, guia: () => !!P.comigo(), secou: seca };
}
