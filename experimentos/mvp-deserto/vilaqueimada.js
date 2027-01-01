// Rahal, mini jogo: a Vila Queimada que se levanta (26/12/2026). As casas voltam uma a uma se deixam a vila em paz, o forno faz aço
// pela cor do fogo, o Forte vem atrás de quem fugiu, e embaixo do Ferro-velho um ímã puxa quem veste ferro.
// Estado que o save guarda: G.reg.cinzas.
import { criaRegiao } from './regiao.js?v=90';
import { dentroDe, some, dicas } from './povoado.js?v=90';
import { viva, sala, F0 } from './salas.js?v=90';
import { QUEI, porta } from './fora.js?v=90';
const L = (dx, dy, ex) => ({ x: QUEI.x + dx, y: QUEI.y + dy, ...ex }), PO = porta('olindaC'), PB = porta('beneditoC'), PZ = porta('zitaC'), O = dentroDe(sala('olindaC'), PO), B = dentroDe(sala('beneditoC'), PB), T = dentroDe(sala('zitaC'), PZ), SINO = L(-770, 150), FORNO = L(842, 232);
const GENTE = [
  ['olinda', 'Olinda', 'a Olinda', 'celeste', 1, [[4, O(360, 110)], [21, some(O(560, 110))]]],
  ['benedito', 'Benedito', 'o Benedito', 'andarilho', 0, [[5.5, { ...SINO, dir: 4 }], [7, L(-300, 90, { ronda: 90 })], [12, O(220, 380)], [14, L(-240, 60, { ronda: 70 })], [18, { ...SINO, dir: 4 }], [19, B(300, 250)], [22, some(PB)]]],
  ['ferrao', 'Ferrão', 'o Ferrão', 'andarilho', 0, [[6, L(200, -20, { ronda: 120 })], [12, O(610, 400)], [14, L(500, 60, { ronda: 60, martela: 1 })], [19, O(610, 400)], [22, some(PO)]]],
  ['zita', 'Zita', 'a Zita', 'zuleica', 1, [[6.5, T(420, 300)], [9, L(300, 60, { ronda: 60 })], [18, T(420, 300)], [22, some(PZ)]]],
  ['caco', 'Caco', 'o Caco', 'andarilho', 0, [[7, L(420, 60, { ronda: 70, martela: 1 })], [12, T(240, 320)], [14, L(420, 60, { ronda: 70, martela: 1 })], [19, T(240, 320)], [22.4, some(PZ)]]],
  ['cisca', 'Vó Cisca', 'a Vó Cisca', 'celeste', 1, [[6, L(-385, 300, { dir: 0, peneira: 1 })], [17, O(150, 400)], [20.5, some(PO)]]],
  ['dalvo', 'Dalvo', 'o Dalvo', 'andarilho', 0, [[5, { ...FORNO, x: FORNO.x + 110, y: FORNO.y + 40, dir: 5, forno: 1 }], [20, O(620, 250)], [22.5, some(PO)]]],
  ['grauna', 'Graúna', 'a Graúna', 'zuleica', 1, [[6, L(740, 330, { ronda: 60 })], [13, O(470, 330)], [15, L(560, 200, { ronda: 90 })], [20, O(470, 330)], [23, some(PO)]]],
];
export const DICA = dicas(GENTE), MERC = { id: 'grauna', nome: 'Graúna', folha: 'zuleica', arma: 'maca', estilo: 'forte', preco: 90, ela: true, x: QUEI.x, y: QUEI.y + 300, cab: null, roupa: {}, lar: 'a Vila Queimada', vida: 1.5, desc: 'Sete anos na corrente, batendo trilho. Agora eu escolho no que bato.' };
export const LUTA = [...[['espada', 1.4], ['lanca', 1.25], ['lanca', 1.25]].map(([arma, vida], i) => ({ arma, x: 820, y: 3200 + i * 60, nome: 'Patrulha do Forte', grupo: 'patrulhaV', vida, roupa: { tronco: 'fardaF', cabeca: 'capaceteF', pernas: 'calca', pes: 'botas' } })),
  { arma: 'maca', x: F0[0] + 2900, y: F0[1] + 1640, dentro: true, nome: 'O Desmanchador', grupo: 'sumido', cacado: 'rebite', vida: 2.3, manha: 2, roupa: { pernas: 'calca' } }];
export const QUADRO = [{ id: 'rebite', nome: 'O Desmanchador', paga: 210, longe: true, onde: 'é um Casco que desmonta Cascos; dizem que mora embaixo de ferro, nas Cinzas' }];
export const PROSA = {
  olinda: [['Pão de cinza é igual a pão. Só que a pessoa agradece antes de morder.'], ['O fogo levou o telhado e deixou o forno. Eu entendi o recado.'], ['Quem foge do Forte chega aqui magro. Quem fica aqui engorda. É assim que eu brigo.'], ['Sovo com raiva e asso com calma. O contrário dá pão ruim.']],
  benedito: [['O sino tem uma rachadura. Por isso ele não toca: ele conta.'], ['Toco de manhã para quem dormiu e de tarde para quem não voltou.'], ['No dia do fogo eu toquei até a corda queimar. Metade ouviu.', 'A outra metade está ali atrás. Eu toco para eles também.']],
  ferrao: [['Eu usei a farda. Eu bati nas portas. Uma noite bateram numa que eu conhecia.'], ['O Tenente Cravo não grita. Quem grita obedece a alguém.'], ['Ainda acordo às quatro. Ainda dobro o cobertor. Leva tempo para desmarchar.']],
  zita: [['Minha dívida era um saco de farinha. Com os juros, virou três anos e o meu irmão.'], ['O Caco ri de tudo. Fui eu que ensinei. Era para uma noite só, ele não parou mais.'], ['Eu sei costurar farda. Olho para uma e sei onde ela rasga.']],
  caco: [['Quebrei tanta pedra que a pedra me conhece. Uma me cumprimentou.'], ['Sabe por que me chamam de Caco? Porque sobrou um pedaço!'], ['Esta casa vai ter janela. Lá não tinha. Eu quero uma janela que não dê para nada.']],
  cisca: [['Peneiro a cinza da vila. Já achei uma aliança, dois dentes e uma chave.', 'A chave abre alguma coisa. Um dia a casa volta e eu descubro qual.'], ['Cinza boa é macia. Cinza de gente é mais macia ainda. Eu separo.'], ['Não tenho pressa. O que queimou não vai a lugar nenhum.']],
  dalvo: [['Vermelho é cedo. Branco é tarde. Entre um e outro tem um amarelo que dura o tempo de um susto.'], ['O Forte paga bem pelo aço azul. Com o mesmo aço se faz a grade e a serra que corta a grade.'], ['Não me pergunta para quem eu vendo. Pergunta se está no ponto.']],
  grauna: [['A marreta é a mesma. O que mudou foi o que está embaixo dela.'], ['Contei cada elo da minha corrente. Noventa e um. Fui embora no noventa e dois.'], ['Não tenho medo do Forte. Tenho medo de sentir falta de saber a hora das coisas.'], ['Quando eu bater, sai da frente. Eu aviso depois.']],
};
const OI = {
  olinda: [['Entra, limpa o pé, se é que adianta. Aqui o chão também é cinza.', 'Olinda. Tem pão, tem cama. O teto é novo, aproveita.'], ['O pão saiu agora. Quer dizer: saiu às quatro. Mas saiu.'], ['Senta. Come. Depois conta.']],
  benedito: [['Bem-vindo à Vila Queimada. Faltam casas. Gente tem.', 'Benedito, do sino.'], ['Contei as casas hoje de novo. Eu conto todo dia, para ver se cresceu.'], ['Se o sino tocar fora de hora, some da rua.']],
  ferrao: [['Você não tem cara de Forte. Eu sei a cara. Eu tive uma.', 'Ferrão.'], ['Está vendo aquela poeira? É vento. Hoje é vento.'], ['Eu durmo de bota. Não é medo. É... é medo.']],
  zita: [['Se perguntarem, eu nasci aqui.', 'Zita. Nasci aqui.'], ['O Caco está rindo? Então está tudo bem.'], ['Tem linha? Eu sempre pergunto. Um dia alguém tem.']],
  caco: [['Opa! Cara nova! Ou velha, não sei, está com cinza!', 'Caco. O irmão bonito.'], ['Pega ali do outro lado. Isso. Agora solta. Ficou torto? Ficou ótimo.'], ['Já tem parede! Ontem era só ideia!']],
  cisca: [['Cuidado onde pisa. Aí era a sala dos Moura.'], ['Hoje achei um botão. Alguém está com a camisa aberta há doze anos.'], ['Shhh. A peneira está falando.']],
  dalvo: [['Não chega na boca do forno com pano solto.', 'Dalvo. Se tem ferro e lenha, o fogo eu empresto. A cor é por sua conta.'], ['O forno está de bom humor. Eu não.'], ['Ouviu? Esse estalo é bom. O outro estalo é que não é.']],
  grauna: [['Está olhando a marca no tornozelo. Pode olhar. Não dói.', 'Graúna. Se precisar que uma coisa pare de ficar de pé, me chama.']],
};
const NOVAS = {
  casa: { olinda: ['Mais um telhado! Faz doze anos que eu não olho para a rua e vejo menos céu.'], benedito: ['Contei de novo. Deu uma a mais. Contei três vezes, para durar.'], caco: ['Fui eu que pus a viga! Eu e mais seis!'], cisca: ['Levantaram em cima da sala dos Moura. Eles iam gostar. Eram barulhentos.'] },
  levou: { olinda: ['Vieram. Levaram gente. Assei pão a mais hoje, de costume.'], benedito: ['Toquei tarde. Eu toquei tarde.'], cisca: ['A peneira não acha gente viva. Se achasse...'], grauna: ['Se eu estivesse na porta, eram eles que iam no carro.'] },
  salvou: { olinda: ['Olharam embaixo da minha mesa! E o senhor soldado ainda levou um pão. Pago!'], ferrao: ['Passaram do meu lado. Um deles foi meu amigo. Ele não olhou, ou olhou e não disse.'], zita: ['Fiquei dentro do forno velho. Apagado! O Caco riu. Lá dentro!'], caco: ['Tinha uma fresta. Eu vi a bota dele. Precisava de graxa.'], benedito: ['Hoje o sino tocou na hora certa. Primeira vez em doze anos.'] },
  brigou: { olinda: ['Correram com o Forte daqui. Eu não vi, eu estava embaixo da mesa. Mas ouvi tudo.'], ferrao: ['Eles vão voltar com mais. Mas vão voltar mais devagar.'], grauna: ['Boa pancada. A segunda. A primeira foi bonita, mas a segunda foi boa.'] },
  traiu: { olinda: ['O pão custa a mesma coisa. Só não senta.'], benedito: ['Eu conto as pessoas também. Hoje deu menos.'], grauna: ['Você não vai andar do meu lado. E é melhor não andar na minha frente.'], cisca: ['Tem gente que a peneira não pega. Passa. É fina.'], dalvo: ['Aço ruim se vê pelo fio. Gente ruim, só depois.'] },
};
const FUGIDOS = ['zita', 'caco', 'ferrao', 'grauna'], ACHA = [['ferro', 4, 'Ferro bom, separado do ruim. Alguém escolheu peça por peça.'], ['cunha', 92, 'O baú do Desmanchador: cunhas, e uma fileira de olhos de vidro, todos virados para baixo.'], ['kitReparo', 1, 'Um estojo de conserto. O nome de quem era dono está riscado.'], ['aco', 3, 'Três barras de aço, embrulhadas em pano de altar.'], ['oleo', 3, 'Óleo, tirado de alguém. Ainda serve.']];
const DE_FERRO = { placas: 5, grevas: 2, capacete: 2, capaceteF: 2, brigantina: 3, escudo: 3 }, PAGA = 40;

export function cria(C) {
  const { G, eu, dist, R, abreFala, escolhas, som, balao, aviso, naTela } = C, FORA = some(L(0, 0));
  const D = { id: 'cinzas', L: QUEI, GENTE, SALAS: ['olindaC', 'beneditoC', 'zitaC'].map(viva), merc: 'grauna', saida: PO, OI, NOVAS, raio: 2600, foi: (c, z) => (z.levou[c.id] || 0) > G.dia || z.escond[c.id] === G.dia && !!PAT.cena(), fora: FORA,
    novo: () => ({ casas: 2, obra: 0, prox: 0, levou: {}, escond: {}, ferro: [0, 0, 0, 0, 0], aco: 0, chave: 0 }),
    troca: (c, q, z) => (z.casas < 3 && (q.sala === sala('zitaC') || q.some && q.x === PZ.x && q.y === PZ.y) ? (q.some ? some(PO) : L(c.id === 'zita' ? 260 : 360, 70, { ronda: 40 })) : q),
    FALA_RUA: { martela: ['Tá. Tá. Tá.', 'Segura aí!', 'Torto. Bonito.'], peneira: ['Fino... fino... opa.', 'Botão. Outro.', 'Não é ouro. Nunca é.'], forno: ['Ainda não.', 'Vermelho...', 'Mais fole!'] },
    PAPO: [['olinda', 'benedito', 'Já comeu?', 'Já toquei.', 'Não foi o que eu perguntei.'], ['zita', 'caco', 'Está torta essa porta.', 'Você que está torta!', '...Está mesmo.'], ['ferrao', 'grauna', 'Poeira no norte.', 'Vento.', 'E se não for?', 'Aí eu levanto.'], ['cisca', 'caco', 'Isto é seu?', 'Meu dente!', 'Guarda. Você perde tudo.'], ['dalvo', 'grauna', 'Mais lenha.', 'Pede direito.', '...Por favor.']],
    FRIO: ['O pão acabou.', 'A gente está ocupado. Levantando casa.', 'Hoje eu não ouvi o sino. Ouvi você.'],
    SERV: { olinda: { loja: 'olinda', cama: 5, camaTxt: 'Dormir no quarto de cima', prato: [3, 0.55, 0.05, 'Comer pão com sopa', ['O pão estala. A sopa é rala e é a melhor coisa do dia.']], boatos: 1 }, dalvo: { bicho: 'mulaferro', bichoTxt: 'Comprar a Mula-de-ferro', comida: ['oleo', 'Comprar uma lata de óleo', 16] } },
    boatos: () => [['Tem um buraco no Ferro-velho. Quem desce de armadura não sobe de armadura.'], ['O Forte conta gente que falta. A conta deles não fecha, e eles sabem onde fica a diferença.'], ['Aço azul. O Dalvo tira um a cada dez. Diz que é a cor, eu digo que é sorte.'], ['Um Casco sumiu na estrada. Acharam as pernas, limpas e enfileiradas.'], ['O Benedito diz que se a vila tiver cinco casas ele conserta o sino. Está em ' + ['uma', 'uma', 'duas', 'três', 'quatro', 'cinco'][Z().casas] + '.']],
    ops(c, z, volta) {
      if (['olinda', 'benedito'].includes(c.id)) return [z.casas < 5 && { txt: 'Dar madeira para a obra (seis)', off: P.tem('madeira') < 6, porque: 'Precisa de seis madeiras.', f: () => { P.tira('madeira', 6); z.obra += 0.5; P.conf(0.12); som.cata(); abreFala(c.nome, [z.obra >= 1 ? 'Com isto fecha o telhado. Amanhã tem casa!' : 'Viga boa. Metade de uma casa, se ninguém queimar a outra metade.'], volta); } }];
      if (c.id === 'dalvo') return [{ txt: 'Perguntar do ponto do aço', f: () => abreFala(c.nome, ['Dois ferros, duas lenhas. Fole até ficar amarelo. Segura no amarelo.', 'Se avermelhar, fole. Se embranquecer, espera. Quando o fogo cantar, tira. Não antes, nem depois.'], volta) }, P.tem('acoAzul') && { txt: 'Pedir para ralar um aço azul (oito cunhas)', off: P.falta(8), porque: 'Faltam cunhas.', f: () => { P.paga(8); P.tira('acoAzul'); P.da('fioAzul', 2); abreFala(c.nome, ['Dá dó. Mas o fio agradece.'], volta); } }];
      if (c.id === 'cisca') return [z.chave === 0 && z.casas >= 5 && { txt: 'Perguntar da chave', f: () => { z.chave = 1; P.conf(0.1); eu.corpo.cunhas += 65; som.moeda(); abreFala(c.nome, ['Abriu! Abriu a despensa dos Moura! Atrás da parede nova.', 'Tinha uma lata com cunhas. Eles não vão precisar. Você carregou viga, leva.'], volta); } }];
      return [];
    },
    antes(c, z) {   // com a patrulha na estrada, só tem um assunto
      if (!PAT.cena() || PAT.cena().f !== 'chega' || !FUGIDOS.includes(c.id) || c.contratado) return false;
      abreFala(c.nome, [{ zita: 'Eles? Agora? Caco! Cadê o Caco?', caco: 'Eu sou rápido. Só não sei para onde.', ferrao: 'Se me acham, não é dívida. É corda.', grauna: 'Eu não me escondo.' }[c.id]], () => escolhas(c.nome, [{ txt: 'Mandar se esconder', f: () => { z.escond[c.id] = G.dia; balao(c, c.id === 'grauna' ? 'Só desta vez.' : 'Estou indo!', 2, 0); c.solto = false; } }, { txt: 'Deixar', f: () => {} }])); return true;
    } };
  const P = criaRegiao(C, D), Z = P.Z;
  const doTipo = k => C.coisas.filter(c => c.rgi === 'cinza' + k), casas = doTipo('casa'), ruinas = doTipo('ruina'), portas = C.coisas.filter(c => c.usa === 'entrar' && c.casa === 'zitaC'), fuligem = C.cidadao('fuligem');
  function poeCasas(ja) { const n = Z().casas; for (const c of casas) if (ja || eu.sub || dist(c, eu) > 1750) { C.liga(c, c.i < n); const r = ruinas.find(q => q.i === c.i); if (r) C.liga(r, c.i >= n); if (c.i === 2) for (const d of portas) d.oculto = c.i >= n; } }
  function dia() {
    const z = Z(); z.obra += z.conf < -0.3 ? 0 : 0.12; if (z.obra >= 1 && z.casas < 5) { z.obra -= 1; z.casas++; P.nova('casa'); } z.obra = Math.min(1.5, z.obra);
    if (!z.prox) z.prox = G.dia + 3; if (G.dia > z.prox) sozinhos(); if (G.dia >= z.prox && !z.prox0) z.prox0 = G.dia; poeCasas();
  }
  const alvos = () => FUGIDOS.filter(id => { const c = P.de(id); return !((Z().levou[id] || 0) > G.dia) && !c.contratado; }), expostos = () => alvos().filter(id => Z().escond[id] !== G.dia);
  function leva(id, dias = 8) { Z().levou[id] = G.dia + dias; const c = P.de(id); if (c) { c.oculto = true; c.qual = null; } P.nova('levou'); }
  const proxima = (n = 6) => { Z().prox = G.dia + n + (R() * 3 | 0); Z().prox0 = 0; };
  function sozinhos() { const l = alvos(); proxima(); if (!l.length) return; if (R() < 0.5) leva(l[R() * l.length | 0]); else P.nova('salvou'); if (R() < 0.3 && Z().casas > 2) Z().casas--; }
  const PAT = P.visita({ grupo: 'patrulhaV', quem: [['Sargento do Forte', 'andarilho', 'soldado'], ['Soldado do Forte', 'andarilho', 'soldado'], ['Soldado do Forte', 'andarilho', 'soldado']], de: L(-1900, -260), ate: () => L(-90, 60), espera: 30,
    olha() { const b = P.de('benedito'); if (fuligem && !fuligem.oculto) balao(fuligem, 'O Forte! Vem gente do Forte!', 3.4, 0); if (b && !b.oculto) balao(b, 'Some da rua!', 3, 1.6); som.sino(); P.de('caco').solto = false; },
    chega: a => { balao(a, 'Contagem! Todo mundo para fora.', 3, 0); },
    sozinho(a) { const l = expostos(); proxima(); if (!l.length) { if (a) balao(a, 'Ninguém. De novo ninguém.', 2.6, 0); P.nova('salvou'); P.conf(0.15); C.lembra('O Forte veio contar os fugidos da Vila Queimada. Não achou nenhum.'); return; } const id = l[R() * l.length | 0]; if (a) balao(a, 'Esse aí. Vem.', 2.6, 0); leva(id); },
    conversa(a) {
      const l = expostos(), fim = () => { proxima(); PAT.vaiEmbora(); };
      if (C.CIN.farda()) return abreFala(a.nome, ['Você é de que turma?', '...Não importa. Já passou por aqui? Alguém?'], () => escolhas(a.nome, [{ txt: '"Já revistei. Limpo."', f: () => { P.conf(0.2); P.nova('salvou'); C.lembra('De farda, mandei a patrulha do Forte embora.'); abreFala(a.nome, ['Então por que me fazem andar? Meia-volta!']); fim(); } }, { txt: 'Não dizer nada', f: () => {} }]));
      abreFala(a.nome, l.length ? ['Faltam ' + ['', 'uma pessoa', 'duas pessoas', 'três pessoas', 'quatro pessoas'][l.length] + ' na minha conta, e eu estou vendo gente demais nesta rua.'] : ['Faltam quatro na minha conta. E aqui só tem velho e padeira.', 'Você viu alguém correndo?'], () => escolhas(a.nome, [
        { txt: 'Pagar a dívida deles (' + C.extenso(PAGA) + ' cunhas)', off: P.falta(PAGA), porque: 'Faltam cunhas.', f: () => { P.paga(PAGA); P.conf(0.15); P.nova('salvou'); abreFala(a.nome, ['Quarenta. Isso paga a caminhada.', 'A dívida continua. Dívida é assim.']); fim(); } },
        { txt: 'Dizer que não viu ninguém', f: () => { if (!l.length || R() < 0.35 + G.fama('ferrugem') * 0.4) { P.conf(0.1); P.nova('salvou'); abreFala(a.nome, ['Hm. Ninguém nunca vê ninguém.']); } else { abreFala(a.nome, ['Não viu. Está do seu lado.']); leva(l[0]); } fim(); } },
        { txt: 'Puxar a arma', f: () => { C.mudaFama('ferrugem', -0.12); P.conf(0.1); proxima(); PAT.briga('Peguem todos!'); } },
        ...l.slice(0, 1).map(id => ({ txt: 'Apontar ' + DICA[id] + ' (recompensa)', f: () => { eu.corpo.cunhas += 95; som.moeda(); C.mudaFama('ferrugem', 0.12); P.conf(-0.7); leva(id, 9999); P.nova('traiu'); C.lembra('Entreguei ' + DICA[id] + ' para o Forte. Noventa e cinco cunhas.'); abreFala(a.nome, ['Está vendo? Não dói.', 'Quer dizer: em você.']); fim(); } })),
        P.tchau]));
    },
    venceu() { P.conf(0.3); P.nova('brigou'); C.lembra('A patrulha do Forte veio buscar os fugidos e voltou carregada.'); }, perdeu() { const l = expostos(); if (l.length) leva(l[0]); if (Z().casas > 2) { Z().casas--; } } });

  // ---------- o forno: a cor diz tudo ----------
  let fogo = null;   // { calor 0..1, bom, ruim, t }
  const noPonto = c => c > 0.58 && c < 0.8, COR = c => (c < 0.3 ? '#7a1c10' : c < 0.58 ? '#d8451c' : c < 0.8 ? '#ffc23c' : '#fffbe8');
  function boca() {
    if (!fogo) { if (P.tem('ferro') < 2 || P.tem('lenha') < 2 && P.tem('madeira') < 1) return abreFala('O forno da vila', ['A boca está morna. Dois ferros e duas lenhas acordam ela.', 'Alguém riscou na pedra: vermelho, amarelo, branco. O amarelo está sublinhado.']); P.tira('ferro', 2); if (P.tem('lenha') >= 2) P.tira('lenha', 2); else P.tira('madeira', 1); fogo = { calor: 0.35, bom: 0, ruim: 0, t: 0 }; som.forja(); return aviso('O ferro entra no fogo. O fole fica do lado.', 2.6); }
    const n = fogo.bom / Math.max(0.1, fogo.bom + fogo.ruim * 1.3), pouco = fogo.bom + fogo.ruim < 12, q = fogo; fogo = null; som.em(QUEI.x + 840).acerto(0.8, false); C.faisca(QUEI.x + 842, QUEI.y + 190, '#ffd070', 20); C.treina('forja', 0.5);
    if (pouco || n < 0.3) { P.da('sucata', 2); return aviso(pouco ? 'Cedo demais. Saiu ferro velho com cara de ferro velho.' : 'Escorreu quase tudo. Sobrou escória.', 3); }
    if (n > 0.68) { P.da('acoAzul', 1); Z().aco++; aviso('Azul de ponta a ponta. O Dalvo olha e não diz nada, que é o elogio dele.', 3.4); } else { P.da('acoFrio', 1); aviso('Aço. Bom. Não é azul, mas é aço.', 3); }
  }
  function fole() { if (!fogo) return aviso('O fole suspira. Não tem nada no fogo.', 2); fogo.calor = Math.min(1.1, fogo.calor + 0.13); som.passo(false, false); eu.estado = 'livre'; fogo.sopro = 0.4; C.faisca(QUEI.x + 842, QUEI.y + 170, '#ff9a40', 5); }

  // ---------- embaixo do Ferro-velho: o ímã ----------
  const IMAS = [[F0[0] + 1660, F0[1] + 1470], [F0[0] + 1600, F0[1] + 370]], im = { t: 0, on: false, corta: 0 }, reb = C.bandidos.find(b => b.cacado === 'rebite');
  const laDentro = () => { const q = eu.sub && C.casaEm(eu.x, eu.y); return !!q && q.id === 'imaC'; };
  const ferroEm = o => { const e = o.corpo && o.corpo.eq; let v = (C.maquinaDe(o) ? 5 : 0) + G.membro.metal(o); if (e) for (const k in e) { const it = e[k]; if (!it) continue; v += DE_FERRO[it.id] || (P.ITENS[it.id].tipo === 'arma' && !['porrete', 'arco', 'zarabatana', 'funda'].includes(it.id) ? P.ITENS[it.id].kg * 0.8 : 0); } return v; };
  function passoIma(dt) {
    if (!laDentro()) { im.on = false; im.t = 0; return; }
    im.corta = Math.max(0, im.corta - dt); im.t += dt; const luta = reb && reb.ia === 'luta' && !reb.caido;
    if (im.corta > 0) im.on = false; else if (im.t > (im.on ? 5.5 : luta ? 4 : 7)) { im.t = 0; im.on = !im.on; som.em(IMAS[0][0]).cascalho(im.on ? 0.9 : 0.3); if (im.on) { C.treme(0.15); if (!Z().imaV) { Z().imaV = 1; aviso('Um ronco embaixo do chão. Tudo que é ferro vira para o mesmo lado.', 3); } } }
    if (!im.on) return;
    for (const o of [eu, ...C.amigos()]) { if (!o.sub || o.caido || o.estado === 'rola') continue; const [ix, iy] = IMAS.slice().sort((a, b) => Math.hypot(a[0] - o.x, a[1] - o.y) - Math.hypot(b[0] - o.x, b[1] - o.y))[0], dx = ix - o.x, dy = iy + 30 - o.y, d = Math.hypot(dx, dy), f = ferroEm(o); if (d > 760 || f < 1) continue;
      const k = Math.min(210, f * 26) * (1 - d / 900) * dt; if (d > 64) { o.x += dx / d * k; o.y += dy / d * k; C.empurra(o); } else if (o === eu && !(im.dor > G.t)) { im.dor = G.t + 1.4; eu.vida = Math.max(0.08, eu.vida - 0.05); C.vibra(0.6, 180); som.em(ix).acerto(0.6, false); aviso('Você bate no ímã e fica. Quem veste menos ferro anda melhor aqui.', 2.4); } }
  }
  function cuida(b, dt) { if (b !== reb || b.caido || b.ia !== 'luta') return false; if (im.on && ferroEm(eu) >= 3 && !(b.falou > G.t)) { b.falou = G.t + 12; balao(b, 'Isso é meu. Tudo que é ferro é meu.', 2.6, 0); } return false; }

  function passo(dt) {
    P.passo(dt); PAT.passo(dt); const z = Z(), h = C.hora();
    if (z.prox && G.dia >= z.prox && h > 9.5 && h < 16 && !PAT.cena() && !eu.sub && !G.fala && !eu.caido && P.perto(1300) && alvos().length) { z.prox = G.dia + 99; PAT.comeca(); }
    if (fogo) { fogo.t += dt; fogo.calor = Math.max(0.12, fogo.calor - dt * 0.055); fogo.sopro = Math.max(0, (fogo.sopro || 0) - dt); if (noPonto(fogo.calor)) fogo.bom += dt; else fogo.ruim += dt * (fogo.calor > 0.8 ? 1.6 : 0.6); if (!fogo.canta && fogo.bom > 14) { fogo.canta = 1; som.sussurro(); if (dist(eu, FORNO) < 500) aviso('O fogo cantou.', 1.6); } if (fogo.t > 90 || dist(eu, FORNO) > 2200 && !eu.sub) fogo = null; }
    passoIma(dt); P.pega('fer', 'achaC');
  }
  const pega0 = P.pega; P.pega = (campo, usa) => { for (const c of C.coisas) if (c.rgi === 'cinzafer') c.usa = Z().ferro[c.i] ? null : usa; }; void pega0;
  function desenha(g) {
    if (fogo && !eu.sub && naTela(FORNO)) { const x = QUEI.x + 842, y = QUEI.y + 158, r = 26 + (fogo.sopro || 0) * 18; g.save(); g.globalCompositeOperation = 'lighter'; const q = g.createRadialGradient(x, y, 2, x, y, r * 2.2); q.addColorStop(0, COR(fogo.calor)); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(x - r * 2.2, y - r * 2.2, r * 4.4, r * 4.4); g.restore(); g.fillStyle = COR(fogo.calor); g.fillRect(x - 13, y - 8, 26, 16); }
    if (im.on && laDentro()) { g.lineWidth = 2; for (const [x, y] of IMAS) for (let i = 0; i < 4; i++) { const r = 700 * (1 - ((G.t * 0.7 + i / 4) % 1)); if (r < 40) continue; g.strokeStyle = `rgba(150,190,255,${0.22 * (1 - r / 700)})`; g.beginPath(); g.ellipse(x, y, r, r * 0.6, 0, 0, 7); g.stroke(); } }
  }
  const luzes = l => { if (fogo && !eu.sub) l.push([QUEI.x + 842, QUEI.y + 160, 260 + fogo.calor * 160, fogo.calor > 0.8 ? '255,250,225' : fogo.calor > 0.58 ? '255,200,90' : '230,90,40', 0.9]); if (im.on && laDentro()) for (const [x, y] of IMAS) l.push([x, y - 120, 240, '150,190,255', 0.7]); };
  const USA = {
    bocaC: [() => (!fogo ? 'Pôr ferro no forno' : 'Tirar do fogo'), boca], foleC: [() => (fogo ? 'Soprar o fole' : null), fole], sinoC: ['Olhar o sino rachado', () => abreFala('O sino', ['Rachado de cima a baixo. A corda é nova.', 'Dentro, riscado a prego, uma contagem de casas. Vai até quarenta e um. Depois, zero. Depois, ' + ['', 'uma', 'duas', 'três', 'quatro', 'cinco'][Z().casas] + '.'])],
    cadernoC: ['Ler o caderno do Benedito', () => abreFala('Caderno', ['"Casas: ' + Z().casas + '. Gente: ' + (P.l.length - Object.values(Z().levou).filter(d => d > G.dia).length) + '. Mortos: os mesmos."', '"Amanhã eu conto de novo."'])], alavancaC: [() => 'Baixar a alavanca', () => { im.corta = 45; im.on = false; som.em(eu.x).cascalho(0.5); aviso('O ronco para. Não vai durar.', 2.4); }], sobeC: ['Subir a escada', () => C.saiCasa('imaC')],
    achaC: ['Procurar aqui', c => C.quebra(c, 1.4, () => { const [id, n, txt] = ACHA[c.i]; Z().ferro[c.i] = G.dia; c.usa = null; som.achou(); if (id === 'cunha') { eu.corpo.cunhas += n; som.moeda(); } else P.da(id, n); aviso(txt, 3.4); })], lapideC: ['Olhar a parede', () => abreFala('Nomes na chapa', ['Placas de Casco, pregadas em fila, cada uma com um número de fábrica.', 'A última placa está em branco. Está polida. Dá para ver a sua cara.'])],
  };
  function comeca(d) { P.comeca(d); for (const k of ['levou', 'escond']) if (!Z()[k] || Array.isArray(Z()[k])) Z()[k] = {}; fogo = null; Object.assign(im, { t: 0, on: false, corta: 0 }); PAT.zera(); if (Z().prox > G.dia + 20) Z().prox = G.dia + 3; poeCasas(true); }
  return { ...P, comeca, passo, dia, cuida, desenha, luzes, USA, visitas: [PAT], poeCasas, im, IMAS, ferroEm, reb, casas, ruinas, PAT, proxima, expostos, NOVAS, OI, fogo: () => fogo, noPonto, boca, fole };
}
