// Rahal, mini jogo: o segredo do mundo (v68). Ninguém conta a verdade inteira, nem o diário. O que há são pedaços: falas, papéis,
// marcas no cenário e um rádio que fala sozinho. Quem quiser junta. Nada aqui avisa, dá tarefa ou dá prêmio.
// Regra da casa: cada segredo tem três pistas de três tipos, e estas coisas NUNCA são ditas: o que são as cinco ruínas, quem ainda
// respira no rádio, se o Senhor da Ferrugem é herdeiro, por que a água das Fendas canta, que bicho era o da Ossada, qual lado
// está certo sobre a Torre e o que quer dizer "rahal" (há uma pista só, nas camas do Mosteiro, e ela não se explica).

// ---------- as falas novas (entram no fim da lista de cada um) ----------
export const FALAS = {
  anselmo: ['Eu vi o rei, da vez que entrei na Arca. Um menino numa janela. Eu ainda tinha todos os dentes.', 'Outro dia passou um homem de lá e disse que também viu o menino. Menino comprido, esse.'],
  tobias: ['Por que o trilho vai para lá? Lá não tem nada. Nunca teve.', 'Meu avô contava que o avô dele assentava dormente atrás da praia. Chegavam, e ela já tinha saído.'],
  celeste: ['Meu pai marcava a água na parede da cisterna. Um prego por ano.', 'O último prego dele fica acima da minha cabeça. Eu parei de pregar.'],
  osha: ['Você nunca perguntou quem mostrou ao Reino onde furar. Ninguém de cima acha água funda sozinho.', 'Agora varre essa porta para mim. Já falei demais.'],
  cobrador: ['O livro sobe para a Arca quando enche. Tem gente lá que lê os nomes em voz alta, a noite inteira.', 'Para quem? Não perguntei. O meu também está escrito.'],
  vela: ['Ontem o rádio disse "Vela". Fiquei de pé no escuro, com a mala na mão.', 'Depois ele disse mais quatro Velas. Desfiz a mala.'],
  abade: ['Meu mestre dizia que "volta" é promessa. O mestre dele dizia que é volta de torneira.', 'Pediram que ele cuidasse da horta. Foi uma horta muito boa.'],
  novica: ['De madrugada são nomes. De tarde são números. E não é a mesma boca!', 'Escrevi isso no caderno. O Abade pediu a folha emprestada. Faz um mês.'],
  jandira: ['Minha avó chegou aqui com a colher de pedreiro e um apito de latão. Da colher ela falava o dia todo.', 'Do apito, nunca. Meu irmão soprou uma vez. Ela saiu na porta e olhou para o norte.'],
  zinco: ['Encosta a mão naquele muro, do lado do nascente, antes do sol. Molhado.', 'Dizem que a água é feita lá dentro. Engraçado. Pinga do lado de fora.'],
  dimas: ['O Senhor usa a metade dele no pescoço. Atrás tem letra. Perguntei o que estava escrito.', 'Ele disse que era o nome dele. Eu sei ler, andarilho. Não era.'],
  odete: ['Esse selo? Todo mundo acha que é roda de carroça.', 'Roda de carroça não tem friso. Mas passa logo esse fardo, que o Quirino já está gritando.'],
};
// ---------- boatos em par: quem conta tem certeza ----------
export const PARES = [
  ['A Ferrugem botou fogo numa vila inteira, lá nas Cinzas. Meu cunhado viu a bandeira.'],
  ['Para lá do sul, no oeste, tem mato mais alto que gente. A água é doente. Quem bebe cria folha no pulmão.'],
  ['Que Ferrugem, o quê. Foi a Arca, por três Dízimos atrasados. Meu cunhado viu a farda.', 'A Vila Queimada, homem. Do que mais eu estaria falando?'],
  ['Conheço um que foi beber no Verde. Mandou dizer que está gordo.', 'Mandou dizer também que não procurem por ele.'],
];
// ---------- os papéis de cada região (o que se acha na areia combina com o lugar) ----------
export const DAQUI = {
  verde: ['"Não beba a parada. Não beba a parada. Bebi a parada."', '"Deixei a faca no chão ontem. Hoje tem flor."'],
  cinzas: ['"Dia de soldo: ferro. Dia de folga: não teve."', '"Se achar a minha mão, está com o anel. O anel é da Nilza."'],
  canions: ['"Gritei o nome dela no corredor. Voltou o meu."', '"Amarrar a cabra. A cabra me amarrou."'],
  baia: ['"Vendo barco. Motivo: olhe em volta."', '"Meu avô disse que a maré volta em março. Não disse de que ano."'],
  tempestade: ['"Três dias de peito para o vento. Acordei onde comecei, com a barba maior do que devia."'],
  dunas: ['"Se a carroça estiver no mesmo lugar, não é a mesma carroça."', '"Povo de pano azul: seguir. Pano azul sozinho: não seguir."'],
  branco: ['"Andei reto o dia inteiro. Achei pegadas. Eram boas, do meu número."', '"O chão daqui é oco. Bati três vezes. Bateram quatro."'],
};

// ---------- as marcas no cenário ----------
// [id, x, y, alcance, o que aparece na dica, quem "fala" na caixa]
export const sinaisDaqui = L => [
  ['pregos', L.cisterna.x - 92, L.cisterna.y + 44, 62, 'Olhar os pregos', 'Pregos no tanque'],
  ['radio', L.onibus.x - 30, L.onibus.y + 92, 85, 'Escutar o rádio do ônibus', 'O rádio do ônibus'],
  ['caderneta', L.estacao.x - 500 - 150, L.estacao.y + 400 + 84, 95, 'Pegar a caderneta', 'Caderneta de bordo'],
];
export const sinaisDeLonge = N => [
  ['muro', N.arca.x + 1720 + 52, N.arca.y - 900, 120, 'Encostar a mão no muro', 'O muro da Arca'],
  ['janela', N.arca.x + 420, N.arca.y - 1590, 130, 'Olhar a janela do alto', 'Uma janela'],
  ['camas', N.mosteiro.x - 560, N.mosteiro.y - 190, 170, 'Olhar as camas', 'Dez camas'],
  ['chamada', N.mosteiro.x + 400, N.mosteiro.y - 170, 100, 'Olhar dentro da caixa', 'Colado no fundo da caixa'],
  ['garrafa', N.queimada.x + 148, N.queimada.y + 142, 90, 'Abrir a garrafa', 'Garrafa no poço seco'],
  ['riscado', N.almirante.x - 210, N.almirante.y + 74, 120, 'Ler o que está riscado', 'Riscado a prego na madeira'],
];
// as peças que acompanham as marcas: [peça, x, y, extra]
export const pecasDeLonge = N => [
  ...[0, 1, 2, 3, 4].map(i => ['beliche', N.mosteiro.x - 860 + i * 150, N.mosteiro.y - 250, { caixas: [[-84, -60, 168, 70]] }]),
  ['caixote', N.mosteiro.x + 400, N.mosteiro.y - 210, {}],
];
const LETREIRO = {
  pregos: () => ['Pregos, um embaixo do outro, descendo pelo tanque. A fila começa lá no alto.', 'O último fica acima da sua cabeça. A marca da água está bem mais embaixo.'],
  caderneta: () => ['"Sem o cofre cabia mais um vagão de gente. O chefe disse não. Depois sentou no cofre e ficou olhando a plataforma."', 'O resto são horários. O último trem saiu na hora.'],
  muro: C => (C.hora() >= 3 && C.hora() < 8 ? ['A cal está fria e molhada. Do lado de fora.', 'Se encostar o ouvido, dá para escutar correr. Vem de baixo. Vem do leste.'] : ['Cal seca, quente do sol. Mas a mancha desce o muro inteiro, e no pé dela nasceu capim.']),
  janela: () => ['Na pedra da janela, riscos de lápis: a altura de um menino, ano por ano.', 'Os riscos sobem até um certo ponto. Depois recomeçam lá embaixo. Onze vezes.'],
  camas: () => ['Dez camas, feitas, com o lençol esticado. Pó em cima. A noviça troca a roupa delas toda semana.', 'Na cabeceira de cada uma, a mesma palavra, a canivete: RAHAL.', 'Dez pessoas não têm o mesmo nome.'],
  chamada: () => ['"Chamada da rendição. Presentes: nenhum. Repetir amanhã."', 'A mesma folha, com a mesma letra, umas quarenta vezes.'],
  garrafa: () => ['"Levem as panelas e a porta. O resto eu queimo. Ninguém cobra imposto de cinza."'],
  riscado: () => ['"Votamos. 61 ficam, 14 sobem. Quem subiu levou a água. Quem ficou levou a tarde, que estava bonita."'],
};
// ---------- o que o Sarko e o Joca acham (uma vez cada; eles não concordam, e nenhum dos dois sabe) ----------
const COMENTA = {
  pregos: [['joca', 'Água que desce e não volta. Alguém está bebendo.'], ['joca2', 'Ou o tanque está crescendo.']],
  nomes: [['joca', 'Isso não é reza. É lista.'], ['joca2', 'Parece chamada de carga. Quem não responde, fica.']],
  numeros: [['joca2', 'Contagem para trás? Isso é partida de trem.'], ['joca', 'Trem não para no sete.']],
  meu: [['joca2', 'Foi o seu nome. Eu ouvi. Eu não gostei.'], ['joca', 'O capataz também sabia o meu. Não era milagre. Era papel.']],
  muro: [['joca2', 'Cano furado! Eu conheço esse barulho.'], ['joca', 'Se a água nasce lá dentro, por que o cano vem de fora?']],
  janela: [['joca2', 'O menino encolheu?'], ['joca', 'Trocaram o menino.']],
  camas: [['joca2', 'Dez com o mesmo nome? Ou é apelido, ou é serviço.'], ['joca', 'Ou é aviso.']],
  chamada: [['joca', 'Quarenta dias chamando ninguém.'], ['joca2', 'Quarenta folhas. Eu acho que são anos.']],
  garrafa: [['joca2', 'Então foram eles mesmos?'], ['joca', 'Foi quem cobrou. A mão que acendeu é só a mão.']],
  riscado: [['joca', 'Sessenta e um. Eu não vi nenhum osso aqui.'], ['joca2', 'Não fala isso de tarde.']],
  caderneta: [['joca2', 'Carga primeiro, gente depois. Meu pai saiu da linha por causa disso.'], ['joca', 'O que cabe num cofre que vale um vagão?']],
};
const LIVRO = ['Tião.', 'Lucinda.', 'Anselmo.', 'Íris.', 'Bartô.', 'Quirino.', 'Marta.', 'Marta.', 'Severo.', 'Sem nome, filho de Rosa.', 'Abel.', 'Outro Abel.', 'Joana, a velha.', 'Osvaldo do poço.', 'Zilda.', 'Firmino.', 'Celeste, filha.', 'Um menino da vila.'];

// ---------- "o que me contaram" (aba Mundo) ----------
// [página, quem disse, o trecho exato da fala, abre a página?]. Quando a frase passa na tela ou num balão, ela fica anotada.
export const OUVIDO = [
  ['torre', 'Irmã Vela', 'Nós dizemos que é porque lá é melhor.'], ['torre', 'Osha', 'Quem bebeu ainda está de pé, lá no leste, com sede.'], ['torre', 'Joca', 'Meu pai dizia que a Torre é um farol.'], ['torre', 'Sarko', 'A minha mãe dizia que é uma boca.'],
  ['torre', 'Abade Severo', 'A tempestade não é castigo. É porta fechada.'], ['torre', 'Abade Severo', 'Os que foram de peito aberto, o vento devolveu.'], ['torre', 'Ishka', 'Que foi ela que bebeu o mar.'], ['torre', 'Irani', 'Parece um risco no céu. Pisca.'],
  ['secagem', 'Velho Anselmo', 'Antes do sal, isso aqui era mar. Ninguém acredita.'], ['secagem', 'Osha', 'O mar não morreu. Foi bebido.'], ['secagem', 'Tobias', 'Chegavam, e ela já tinha saído.'],
  ['reino', 'Osha', 'Ninguém de cima acha água funda sozinho.'], ['reino', 'Jandira', 'Do apito, nunca. Meu irmão soprou uma vez.'], ['reino', 'Riscado a prego, no Almirante', 'Votamos. 61 ficam, 14 sobem.'],
  ['imperio', 'Cobrador do Dízimo', 'Alguém tem que pagar os canos.'], ['imperio', 'Zinco', 'Dizem que a água é feita lá dentro. Engraçado. Pinga do lado de fora.'], ['imperio', 'A minha mão no muro', 'A cal está fria e molhada. Do lado de fora.'],
  ['rei', 'Velho Anselmo', 'Um menino numa janela. Eu ainda tinha todos os dentes.', 1], ['rei', 'Velho Anselmo', 'Menino comprido, esse.'], ['rei', 'A janela', 'Depois recomeçam lá embaixo. Onze vezes.', 1],
  ['dizimo', 'Cobrador do Dízimo', 'Tem gente lá que lê os nomes em voz alta, a noite inteira.', 1],
  ['peregrinos', 'Irmã Vela', 'Depois ele disse mais quatro Velas. Desfiz a mala.'], ['peregrinos', 'Abade Severo', 'O mestre dele dizia que é volta de torneira.', 1], ['peregrinos', 'Noviça Lúmen', 'De madrugada são nomes. De tarde são números.', 1], ['peregrinos', 'Papel no Mosteiro', 'Chamada da rendição. Presentes: nenhum.', 1], ['peregrinos', 'As camas do Mosteiro', 'Dez pessoas não têm o mesmo nome.', 1],
  ['selo', 'Dimas', 'Ele disse que era o nome dele. Eu sei ler, andarilho. Não era.', 1], ['ferrugem', 'Dimas', 'Quer o que tem embaixo delas: ferro, cobre, trilho velho.', 1],
  ['cisterna', 'Dona Celeste', 'O último prego dele fica acima da minha cabeça.'], ['cisterna', 'Os pregos', 'A marca da água está bem mais embaixo.'],
  ['estacao', 'Tobias', 'Todo mundo sabe o que diz que tinha.'], ['estacao', 'Caderneta de bordo', 'Depois sentou no cofre e ficou olhando a plataforma.'],
  ['guilda', 'Odete', 'Roda de carroça não tem friso.', 1],
  ['queimada', 'Alguém no balcão', 'Meu cunhado viu a bandeira.', 1], ['queimada', 'Outro alguém no balcão', 'Foi a Arca, por três Dízimos atrasados.', 1], ['queimada', 'Garrafa no poço seco', 'Ninguém cobra imposto de cinza.', 1],
  ['verde', 'Alguém no balcão', 'Quem bebe cria folha no pulmão.', 1], ['verde', 'Outro alguém no balcão', 'Mandou dizer que está gordo.', 1], ['verde', 'Carta que não chegou', 'Alguém está lendo antes da senhora.', 1],
  ['secagem', 'Argolas em cima do paredão', 'Ninguém amarra barco no alto de um paredão.'],   // na cidade velha (cobre.js)
];

export function criaSegredo(C) {
  const { G, eu, R, som, abreFala, aviso } = C;
  const novo = () => ({ ouvi: {}, quem: {}, com: {}, li: {}, nome: 0, vela: 0 }), V = () => G.seg;
  let chia = 12;
  // toda frase que aparece passa por aqui: caixa de conversa e balão
  function ouve(linhas) {
    const g = V(); if (!g) return;
    for (const txt of linhas) if (typeof txt === 'string') OUVIDO.forEach(([pag, , trecho, abre], i) => { if (!g.ouvi[i] && txt.includes(trecho)) { g.ouvi[i] = G.dia; if (abre) C.aprende(pag); } });
  }
  const versoes = pag => OUVIDO.map((o, i) => [o, i]).filter(([o, i]) => o[0] === pag && V().ouvi[i]).sort((a, b) => V().ouvi[a[1]] - V().ouvi[b[1]]).map(([o]) => ({ quem: o[1], txt: o[2] }));
  const fonte = p => (p.quando === 'inicio' ? (p.id === 'voce' ? '' : 'O que todo mundo sabe, ou acha que sabe.') : V().quem[p.id] ? 'Quem me contou: ' + V().quem[p.id] + '.' : p.quando === 'lugar' ? 'Do que eu vi, e do que falam de lá.' : 'Ouvi por aí.');
  const contou = (pag, nome) => { if (nome && !V().quem[pag]) V().quem[pag] = nome; };

  function comenta(k) { if (V().com[k] || !COMENTA[k]) return; if (C.diz(COMENTA[k])) V().com[k] = G.dia; }
  // o rádio do ônibus: de madrugada, nomes; de tarde, números; no resto, chiado. Muito raro, o seu
  function radio() {
    const h = C.hora(), g = V(), n = (g.li.radio = (g.li.radio || 0) + 1); som.interferencia();
    if (h < 5.5) {
      if ((n > 3 && !g.nome || g.nome && G.dia - g.nome > 25) && R() < 0.12) { g.nome = G.dia; C.lembra('De madrugada, o rádio do ônibus disse o meu nome. E depois continuou, com outros.', 'nome' + G.dia); return abreFala('O rádio do ônibus', ['(Chiado.)', ...(eu.raca === 'casco' ? ['(Um número de série. O seu.)', '(Sem pressa, como quem lê uma etiqueta.)'] : ['(O seu nome.)', '(Do jeito que o capataz escrevia, com o tanto que faltava pagar do lado.)']), '(Depois outro. E outro.)'], () => comenta('meu')); }
      const l = LIVRO.slice(), v = []; while (v.length < 4) v.push(l.splice(R() * l.length | 0, 1)[0]);
      return abreFala('O rádio do ônibus', ['(Uma voz cansada, sem pressa.)', v.slice(0, 2).join(' '), v.slice(2).join(' '), '(Entre um nome e outro, uma pausa. Do tamanho de uma resposta.)'], () => comenta('nomes'));
    }
    if (h >= 12 && h < 18) return abreFala('O rádio do ônibus', ['(Outra voz, seca.)', 'Dez. Nove. Oito. Sete.', ['(E para. Sempre no sete.)', '(No sete, silêncio. Depois, uma palavra só: "volta".)', '(Silêncio. Alguém espera do outro lado, ou ninguém.)'][n % 3]], () => comenta('numeros'));
    aviso(['Chiado. Só chiado.', 'Chiado. Por um instante, quase uma palavra.', 'Chiado, com um assobio perdido no meio.'][n % 3], 2.5);
  }
  function le(id, quem) {
    if (id === 'radio') return radio();
    const g = V(), novo = !g.li[id]; g.li[id] = g.li[id] || G.dia; som.cata(); const nasceu = id !== 'muro' || C.hora() >= 3 && C.hora() < 8;
    if (novo && ['chamada', 'garrafa', 'riscado', 'caderneta'].includes(id)) C.lembra({ chamada: 'No Mosteiro, uma caixa cheia da mesma folha: uma chamada que ninguém responde.', garrafa: 'Um bilhete no poço seco da Vila Queimada. Não foi quem dizem.', riscado: 'Na madeira do Almirante, uma votação: 61 ficam, 14 sobem.', caderneta: 'Achei a caderneta de bordo do último trem, na Estação Velha.' }[id], 'seg_' + id);
    abreFala(quem, LETREIRO[id](C), () => nasceu && comenta(id));
  }
  const usa = c => { if (c.usa !== 'sinal') return false; le(c.sinal, c.quem); return true; }, rotulo = c => (c.usa === 'sinal' ? c.dica : null);
  // a Vela disse: "se o seu disser o seu, venha falar comigo"
  function antes(quem) {
    if (quem !== 'vela' || !V().nome || V().vela) return null; V().vela = G.dia;
    return ['Disse? O seu?', 'E depois do seu, quantos vieram?', 'Todo mundo que ouve esquece de contar os outros. Eu esqueci.'];
  }
  // o papel que se acha na areia combina com a região
  function bilhete(x, y, padrao) { const r = C.regiao(x, y) || (C.branco(x, y) ? 'branco' : null), l = r && DAQUI[r]; return l ? l[R() * l.length | 0] : padrao(); }
  function passo(dt) {   // de noite, quem passa perto do ônibus escuta o chiado
    if ((chia -= dt) > 0) return; chia = 1; if (eu.sub || C.hora() >= 5.5 || G.fala || G.menu) return;
    const d = Math.hypot(eu.x - C.onibus.x, eu.y - C.onibus.y); if (d < 460) { chia = 26 + R() * 20; som.em(C.onibus.x).interferencia(); }
  }
  const comeca = d => { G.seg = d ? { ...novo(), ...d } : novo(); chia = 12; };
  return { comeca, passo, ouve, versoes, fonte, contou, usa, rotulo, antes, bilhete, le, radio, LETREIRO };
}
