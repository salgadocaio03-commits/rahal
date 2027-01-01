// Quem você é no mundo: de onde veio, por que foi preso, o nome que os próximos usam, a voz e o barbeiro.
// A cara mora em eu.cara (aparencia.js); a tela é criacao.js. Aqui é só o que isso muda no mundo: duas habilidades que começam
// um pouco acima e conversas. Nada disso vira tarefa nem aviso. Estado em G.pes (o que já foi dito, quem já sabe o seu nome).
import * as AP from './aparencia.js?v=91';

// quem lembra do que você fazia: uma vez só, numa conversa qualquer
const LEMBRA = {
  carregador: { odete: ['Espera. Anda até ali e volta.', 'Esse jeito de jogar o ombro na frente... você já carregou para a Guilda.', 'Ninguém desaprende. Só para de receber.'] },
  cacador: { celeste: ['Você olha o vento antes de falar. Caçador, não é?', 'Meu irmão era. Saía de madrugada e voltava com cheiro de bicho e sem uma palavra.', 'Um dia voltou só o cheiro.'] },
  ferreiro: { armeiro: ['Deixa eu ver a mão. Essa marca redonda é de brasa.', 'Quem te ensinou segurava o martelo torto. Dá para ver no seu calo.', 'Torto, mas ensinou.'] },
  soldado: { guardaPF: ['Você parou com os pés na linha. Ninguém para assim sem ter levado grito.', 'Não quero saber de qual lado foi. Aqui fora eu também sou só um homem com sono.'] },
  curandeiro: { joana: ['Você lavou a mão antes de encostar em mim. Quem te ensinou isso?', 'Conheci uma curandeira que batia em ajudante de mão suja.', 'Batia pouco. Salvava muito.'] },
  ladrao: { lua: ['Você contou as saídas quando entrou. Três, não é?', 'São quatro. Mas gostei.', 'Não me conta de onde veio. Nessa profissão isso é falta de educação.'] },
};
const PRESO = {
  divida: { cobrador: ['Seu nome estava num papel meu. Agora está num papel deles.', 'Dívida não some. Só muda de bolso.'], tonha: ['Ouvi que te venderam por uma conta. De quanto era?', 'Só isso? Eu tenho freguês que bebe isso numa noite.'] },
  briga: { tonha: ['Me contaram que você foi preso por causa de uma briga.', 'Aqui dentro, se for brigar, briga lá fora.', 'E ganha, que eu aposto.'] },
  contrabando: { lua: ['Fundo falso, me disseram. Alguém contou onde ficava.', 'Não fui eu. Mas sei que foi alguém que bebe com a mão esquerda.'] },
  engano: { zuleica: ['Pegaram você no lugar de outra pessoa? E ninguém conferiu?', 'Eu perco uma chave de fenda e reviro o ônibus. Eles perdem uma pessoa e levam a primeira que passa.'] },
  nada: { zuleica: ['Não lembra de nada? Nem da carroça?', 'Às vezes a cabeça guarda a chave e esquece a porta. Uma hora ela acha.'] },
};
const PERGUNTA = { zuleica: ['Eu te chamo de "ei" faz dias. Como é o seu nome?', '{n}? Combina. Vou escrever no vidro do ônibus, que é para eu não esquecer.'], celeste: ['Qual o seu nome, criatura? Não gosto de dar água para quem eu não sei o nome.', '{n}. Está bem, {n}. Bebe devagar.'], tonha: ['Freguês que volta três vezes eu chamo pelo nome. Diz aí.', '{n}. Pronto. Agora você existe aqui dentro.'] };
const CHAMA = { joca: ['{n}. Ouve. O vento mudou.', 'Seu nome, {n}, na minha língua não quer dizer nada. Ainda.', '{n}, anda do lado da sombra.'], joca2: ['Ô {n}, a gente já comeu hoje?', '{n}, sabe o que eu queria? Um banco. Só um banco.', 'Se alguém perguntar, {n}, eu estava com você.'] };
const DE_ELA = [[/\brapaz\b/g, 'moça'], [/\bRapaz\b/g, 'Moça'], [/\bmoço\b/g, 'moça'], [/\bMoço\b/g, 'Moça'], [/\bforasteiro\b/g, 'forasteira'], [/\bForasteiro\b/g, 'Forasteira'], [/, amigo\b/g, ', amiga'], [/\bmeu amigo\b/g, 'minha amiga'], [/\bmeu filho\b/g, 'minha filha'], [/, filho\b(?! de)/g, ', filha']];
// a página "Você" do diário, na voz de quem escreve
const FAZIA = { carregador: 'Antes eu carregava o que era dos outros, de um lado do deserto para o outro.', cacador: 'Antes eu caçava. Sabia ficar sem fazer barulho um dia inteiro.', ferreiro: 'Antes eu batia ferro. Ainda escuto o martelo quando durmo.', soldado: 'Antes eu andava em fila e fazia o que gritavam.', curandeiro: 'Antes eu fechava ferida alheia. As minhas ficaram para depois.', ladrao: 'Antes eu abria porta que não era minha.' };
const FOI = { divida: 'Aí veio uma conta pequena, e no papel o que valia era eu.', briga: 'Aí bati em quem não podia. Faria de novo.', contrabando: 'Aí acharam o fundo falso. Alguém contou onde ficava.', engano: 'Aí procuravam outra pessoa. Servi eu.', nada: 'Depois disso lembro de uma festa, um copo, uma carroça no escuro. E da corrente.' };
const FUGA = { humano: 'Fugi da mina com a roupa do corpo.', escamado: 'Me venderam por peso, com a cauda. Fugi com a roupa do corpo.', casco: 'Na mina quebrei, e me jogaram fora com a areia em cima. Religuei por conta própria.' };
export const PRECO_BARBA = 30;

export function criaPessoal(C) {
  const { G, eu } = C, R = Math.random;
  const novo = () => ({ dito: {}, sabe: {} });
  let prox = 200;
  const V = () => G.pes || (G.pes = novo()), cara = () => eu.cara || AP.padrao(eu.raca), nome = () => cara().nome;
  const comeca = d => { G.pes = d ? { ...novo(), ...d } : novo(); prox = 200; };
  // começa com dois níveis a mais em duas coisas (níveis de verdade sobem com o uso: isto é só a mão que já sabe)
  function estreia() { const p = AP.PASSADOS[cara().passado]; if (p) for (const k of p[3]) G.treino[k] = Math.max(G.treino[k] || 1, 3); }
  // antes da conversa de sempre: quem lembra de você, quem soube da prisão, quem pergunta o nome
  function antes(quem) {
    const c = cara(), v = V(); if (c.antiga) return null;
    const conta = !v.velho, p = AP.PASSADOS[c.passado][0], m = AP.MOTIVOS[c.motivo][0], L = (LEMBRA[p] || {})[quem], M = (PRESO[m] || {})[quem], k = quem + G.dia, n = G.conversa[quem] || 0;
    if (v.hoje === k || n < 1) return null;   // a primeira conversa é a de sempre; e uma dessas por dia com cada um
    const diz = (chave, l) => { v.dito[chave] = G.dia; v.hoje = k; return l; };
    if (conta && L && !v.dito.passado) return diz('passado', L);
    if (PERGUNTA[quem] && nome() && !v.sabe[quem] && n >= 2) { v.sabe[quem] = G.dia; return diz('nome', PERGUNTA[quem].map(t => t.replace(/\{n\}/g, nome()))); }
    if (conta && M && !v.dito['motivo' + quem] && n >= 2) return diz('motivo' + quem, M);
    return null;
  }
  // as palavras de quem fala com você combinam com o corpo que você escolheu
  const trata = t => { if (!AP.ela(cara()) || cara().antiga || typeof t !== 'string') return t; for (const [a, b] of DE_ELA) t = t.replace(a, b); return t; };
  function passo(dt) {   // quem anda com você usa o seu nome, de vez em quando
    if ((prox -= dt) > 0) return; prox = 260 + R() * 340; if (!nome() || !C.calmo()) return;
    const l = C.soltos().filter(j => !j.caido && !!j.sub === !!eu.sub && C.dist(j, eu) < 420 && j.modo !== 'espera'), j = l[Math.floor(R() * l.length)];
    if (!j) return; const t = CHAMA[j.nosso]; C.balao(j, t[Math.floor(R() * t.length)].replace(/\{n\}/g, nome()), 4);
  }
  const voz = (c = cara()) => { const v = AP.VOZES[c.voz || 0]; return { tom: v[1], dur: v[2], ar: c.raca === 'escamado' ? v[3] + 0.5 : v[3], cada: 3, lata: c.raca === 'casco' }; };
  // ---------- o barbeiro ----------
  const OFICIO = { humano: ['Cabelo, barba e o resto da cara', 'Senta. Não mexe a orelha.'], escamado: ['Crista, queixo e pintura', 'Senta. Crista eu lixo, não corto. Se doer, avisa antes.'], casco: ['Topo, grade e pintura', 'Encosta aí. Trouxe o maçarico pequeno, não se assuste.'] };
  function barbeiro(quem) {
    const c = cara(), gratis = !!c.gratis, O = OFICIO[c.raca], falta = eu.corpo.cunhas < PRECO_BARBA;
    C.abreFala(quem, V().dito.barba ? ['De novo? Cresce rápido, com esse sol.'] : ['Navalha, tinta, agulha e espelho. O espelho é rachado, mas você também.'], () => C.escolhas(quem, [
      gratis ? { txt: 'Mudar tudo de uma vez', info: 'a primeira é por conta da casa', f: () => C.tela('tudo', () => { V().dito.barba = G.dia; V().velho = true; })   /* save antigo: o passado dele ninguém escolheu, então ninguém comenta */ }
        : { txt: O[0], info: PRECO_BARBA + ' cunhas, só se mudar alguma coisa', off: falta, porque: 'Faltam cunhas.', f: () => C.abreFala(quem, [O[1]], () => C.tela('barbeiro', () => { eu.corpo.cunhas -= PRECO_BARBA; V().dito.barba = G.dia; C.som.moeda(); C.abreFala(quem, ['Pronto. Se alguém perguntar, foi outro que fez.']); })) },
      { txt: 'Só olhando', f: () => {} }]));
  }
  const pagina = () => { const c = cara(); return c.antiga || V().velho ? null : [(c.nome ? c.nome + '. Ninguém. ' : 'Ninguém. ') + FAZIA[AP.PASSADOS[c.passado][0]] + ' ' + FOI[AP.MOTIVOS[c.motivo][0]] + ' ' + FUGA[c.raca], 'Não existe profecia nem escolhido. O que muda o mundo é o que eu faço.']; };
  return { comeca, estreia, pagina, antes, trata, passo, voz, barbeiro, nome, cara };
}
