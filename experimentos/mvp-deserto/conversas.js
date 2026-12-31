// Rahal, mini jogo: os textos das conversas vivas (quem usa é o prosa.js). Só dados, nenhuma regra.
// Cada conversa tem um nome (k) e, se for de um momento certo, uma condição (se). Quem fala: joca é o Sarko, joca2 é o Joca.

// ---------- na estrada, os dois juntos: [quem, fala] ----------
export const DUPLA = [
  { k: 'passo', f: [['joca2', 'Você conta os passos, é?'], ['joca', 'Quarenta e dois. Depois começa de novo.'], ['joca2', 'E se passar de quarenta e dois?'], ['joca', 'Nunca passei.']] },
  { k: 'escama', f: [['joca2', 'Escama coça?'], ['joca', 'Quando perguntam, coça.']] },
  { k: 'assobio', f: [['joca', 'Você assobia sempre a mesma.'], ['joca2', 'É a única que eu sei.'], ['joca', 'Dá para notar.']] },
  { k: 'gosto', f: [['joca2', 'O que você comia na fila?'], ['joca', 'Sopa de sal com água de sal.'], ['joca2', 'Tinha pão?'], ['joca', 'Tinha história de pão.']] },
  { k: 'medo', f: [['joca', 'Do que você tem medo, carregador?'], ['joca2', 'De chuva. Nunca vi uma. Vai que machuca.']] },
  { k: 'chifre', f: [['joca2', 'Esse chifre nasce de novo?'], ['joca', 'Nasce. Leva uns vinte anos.'], ['joca2', 'Então dá tempo de achar um chapéu.']] },
  { k: 'andarilho', f: [['joca2', 'Nosso amigo aí anda como quem deve.'], ['joca', 'Anda como quem fugiu. É outro passo.']] },
  { k: 'casa', f: [['joca', 'Onde é a sua casa?'], ['joca2', 'Onde eu tiro a carga das costas.'], ['joca', 'Boa casa. Leve.']] },
  { k: 'torre', se: c => c.nasTerras === null && !c.noite, f: [['joca2', 'Meu pai dizia que a Torre é um farol.'], ['joca', 'A minha mãe dizia que é uma boca.'], ['joca2', 'Pode ser as duas coisas.'], ['joca', 'Pior ainda.']] },
  { k: 'rei', f: [['joca2', 'Dizem que o Senhor da Ferrugem é filho de rei.'], ['joca', 'Todo mundo que manda é filho de alguém.']] },
  { k: 'cansado', se: c => c.pesado('joca2'), f: [['joca', 'Você está afundando na areia.'], ['joca2', 'Isso não sou eu. É a mochila.'], ['joca', 'A mochila não reclama.']] },
  { k: 'cansado2', se: c => c.pesado('joca'), f: [['joca2', 'Me dá metade disso, Sarko.'], ['joca', 'Já puxei coisa que não quis dividir comigo.'], ['joca2', 'Então aproveita. Eu quero.']] },
  { k: 'sol', se: c => c.sol, f: [['joca2', 'Você nem sua!'], ['joca', 'Alguém aqui tem que ficar bonito.']] },
  { k: 'noite', se: c => c.noite, f: [['joca', 'Fala alguma coisa, Joca.'], ['joca2', 'Falar o quê?'], ['joca', 'Tanto faz. O frio me dá sono, e dormir andando dói.']] },
  { k: 'luas', se: c => c.noite, f: [['joca2', 'Duas luas. Para que tanta?'], ['joca', 'Uma ilumina. A outra vigia a primeira.']] },
  { k: 'vento', se: c => c.vento, f: [['joca2', 'Tapa a boca que lá vem areia.'], ['joca', 'Abre os olhos que lá vem gente. Bandido adora areia.']] },
  { k: 'cedo', se: c => c.cedo, f: [['joca2', 'Bom dia, Sarko.'], ['joca', 'Espera o sol chegar no meu pescoço. Depois eu respondo.']] },
  { k: 'briga', se: c => c.brigou, f: [['joca2', 'Você viu aquele golpe que eu dei?'], ['joca', 'Meu lado cego é o esquerdo.'], ['joca2', 'Eu estava na sua direita.'], ['joca', 'Então vi. Já vi melhores.']] },
  { k: 'briga2', se: c => c.brigou, f: [['joca', 'Você fecha os olhos quando bate.'], ['joca2', 'É para não ver o que eu acerto.']] },
  { k: 'ferido', se: c => c.ferido, f: [['joca2', 'Ele está mancando.'], ['joca', 'Eu vi. Não fala alto. Quem manca sabe que manca.']] },
  { k: 'sal', se: c => c.branco, f: [['joca2', 'Bonito, esse branco todo.'], ['joca', 'É bonito para quem vai embora no fim do dia.']] },
  { k: 'sal2', se: c => c.branco, f: [['joca', 'Está ouvindo?'], ['joca2', 'Não ouvi nada.'], ['joca', 'Encosta o pé e não fala. Ela canta embaixo.']] },
  { k: 'fendas', se: c => c.fendas, f: [['joca', 'Minha mãe falava dessa parede. Desse vermelho.'], ['joca2', 'E é como ela dizia?'], ['joca', 'Ela esqueceu de falar do cheiro de pão.']] },
  { k: 'cinzas', se: c => c.reg === 'cinzas', f: [['joca2', 'Isso aqui já foi mato?'], ['joca', 'Isso aqui já foi gente.']] },
  { k: 'cinzas2', se: c => c.reg === 'cinzas', f: [['joca', 'Ferrugem. Pagam em ferro o que tomam em carne.'], ['joca2', 'Pagam melhor que a Guilda.'], ['joca', 'Também pagavam bem pelos meus.']] },
  { k: 'canions', se: c => c.reg === 'canions', f: [['joca2', 'EI!'], ['joca', 'Não faz isso.'], ['joca2', 'Era só para ouvir de volta.'], ['joca', 'Aqui, quem ouve de volta tem dente.']] },
  { k: 'verde', se: c => c.reg === 'verde', f: [['joca2', 'O chão está molhado. De graça.'], ['joca', 'Nada é de graça. Olha onde pisa.']] },
  { k: 'verde2', se: c => c.reg === 'verde' && c.chuva, f: [['joca2', 'Isso é chuva? É isso?'], ['joca', 'É.'], ['joca2', 'Não machuca.'], ['joca', 'Não.']] },
  { k: 'baia', se: c => c.reg === 'baia', f: [['joca', 'Aquilo tudo flutuava?'], ['joca2', 'Flutuava. Carregava mais que mil de mim.'], ['joca', 'E ninguém pagava resgate por ela também.']] },
  { k: 'dunas', se: c => c.reg === 'dunas', f: [['joca2', 'A Guilda diz que essa rota não existe.'], ['joca', 'E a gente está pisando em quê?'], ['joca2', 'Em nada. Oficialmente.']] },
  { k: 'tempestade', se: c => c.reg === 'tempestade', f: [['joca', 'O pelo do seu braço está em pé.'], ['joca2', 'E a sua crista também.'], ['joca', 'Então vamos andar mais depressa.']] },
  { k: 'ossada', se: c => c.perto('ossada', 1200), f: [['joca2', 'Já dormi ali do lado. Range a noite inteira.'], ['joca', 'Osso grande sonha alto.']] },
  { k: 'estacao', se: c => c.perto('estacao', 1400), f: [['joca', 'Debaixo daqui tem jaula.'], ['joca2', 'Como você sabe?'], ['joca', 'O chão cheira a gente parada.']] },
  { k: 'guilda', se: c => c.perto('guilda', 900), f: [['joca2', 'Se perguntarem, eu morri.'], ['joca', 'Você carrega morto melhor que muito vivo.']] },
  { k: 'cidade', se: c => c.perto('cidade', 1700), f: [['joca', 'Muita gente me olhando.'], ['joca2', 'É o chifre.'], ['joca', 'É a falta de corrente.']] },
  // pedaços do segredo do mundo: cada um acha uma coisa, ninguém tem certeza
  { k: 'trilho', se: c => c.perto('vila', 1500), f: [['joca2', 'O trilho vai reto para onde não tem nada.'], ['joca', 'Ninguém gasta ferro para chegar em nada.']] },
  { k: 'roda', f: [['joca2', 'O selo da Guilda não é roda de carroça.'], ['joca', 'É o quê, então?'], ['joca2', 'Perguntei uma vez. Me deram carga em dobro.']] },
  { k: 'agua', f: [['joca', 'De onde vem a água da Arca?'], ['joca2', 'Máquina. Todo mundo sabe.'], ['joca', 'Todo mundo sabe também que eu mordo.']] },
  { k: 'radio', f: [['joca2', 'Se o rádio falar o meu nome, eu não vou.'], ['joca', 'Tem muito Joca no mundo.'], ['joca2', 'É por isso que eu não vou.']] },
];

// ---------- na estrada, um só: ele puxa assunto com você ----------
export const SOZINHO = {
  joca: [
    { k: 'calado', f: ['Você fala pouco.', 'Bom. Na fila, quem falava muito sumia primeiro.'] },
    { k: 'sombra', f: ['Eu ando na sua sombra de propósito.', 'É a primeira que não me bate.'] },
    { k: 'porta', f: ['Ainda acordo procurando a grade.', 'Aí eu vejo o céu e lembro.'] },
    { k: 'nome', f: ['Sarko foi o capataz que me deu. Quer dizer "refugo".', 'Fiquei com ele. Agora quer dizer outra coisa.'] },
    { k: 'mao', f: ['Mão de quem puxa sal racha e não fecha mais.', 'Serve bem no cabo de uma arma.'] },
    { k: 'vila', f: ['Se você achar aquela vila dentro do sal...', 'Não me conta. Só anda para lá sem falar nada.'], se: c => !c.visto('fendas') },
    { k: 'noite', se: c => c.noite, f: ['O frio me deixa burro.', 'Se eu errar o caminho, me vira pelo ombro.'] },
    { k: 'sol', se: c => c.sol, f: ['Agora sim. Esse sol me acorda até os ossos.'] },
    { k: 'vento', se: c => c.vento, f: ['A areia apaga os nossos passos.', 'Hoje ninguém vende a gente.'] },
    { k: 'briga', se: c => c.brigou, f: ['Você bate como quem quer ir embora logo.', 'É um bom jeito de bater.'] },
    { k: 'ferido', se: c => c.ferido, f: ['Encosta em mim se precisar.', 'Já carreguei pior e sem gostar.'] },
    { k: 'branco', se: c => c.branco, f: ['Esse chão eu conheço com os joelhos.'] },
    { k: 'fendas', se: c => c.fendas, f: ['...', 'Era verdade. A minha mãe não estava só me fazendo dormir.'] },
    { k: 'cinzas', se: c => c.reg === 'cinzas', f: ['Respira pela lã. Cinza de gente gruda.'] },
    { k: 'verde', se: c => c.reg === 'verde', f: ['Tanta água e ninguém gritando.', 'Eu não confio.'] },
    { k: 'baia', se: c => c.reg === 'baia', f: ['Nave encalhada é jaula grande.', 'Só que essa o dono abandonou.'] },
    { k: 'dunas', se: c => c.reg === 'dunas', f: ['Alguma coisa anda aqui embaixo.', 'Pisa leve. Eu piso leve faz trinta anos.'] },
    { k: 'peso', se: c => c.pesado('joca'), f: ['Quarenta quilos por carga, na fila.', 'Estou só comentando.'] },
  ],
  joca2: [
    { k: 'carga', f: ['Sabe o que pesa mais que sal?', 'Sal molhado. Pronto, aprendeu alguma coisa hoje.'] },
    { k: 'bota', f: ['Essa bota já deu a volta no deserto.', 'A esquerda. A direita é nova, só deu meia.'] },
    { k: 'sorte', f: ['Eu sempre tive sorte.', 'Fui preso, mas foi numa jaula com sombra.'] },
    { k: 'conversa', f: ['Se eu estiver falando demais, avisa.', 'Não vou parar, mas avisa.'] },
    { k: 'guilda', f: ['Oito anos de Guilda. Sabe quanto eu juntei?', 'Uma boa história para contar numa jaula.'] },
    { k: 'pai', f: ['Meu pai carregava cantando.', 'Dizia que a carga dorme e fica mais leve.'] },
    { k: 'noite', se: c => c.noite, f: ['Não gosto de andar de noite.', 'De dia eu vejo o que vai me morder.'] },
    { k: 'sol', se: c => c.sol, f: ['Se eu derreter, a bota é sua.'] },
    { k: 'vento', se: c => c.vento, f: ['Areia no dente dá sede até em pensamento.'] },
    { k: 'briga', se: c => c.brigou, f: ['Minhas mãos ainda estão tremendo.', 'Não conta para ninguém. Quer dizer, já contei.'] },
    { k: 'ferido', se: c => c.ferido, f: ['Você está sangrando na minha rota de sempre.', 'Senta um pouco, vai.'] },
    { k: 'branco', se: c => c.branco, f: ['Fecha um olho. Depois troca.', 'Assim só fica cego pela metade.'] },
    { k: 'cinzas', se: c => c.reg === 'cinzas', f: ['Trouxe carga para cá uma vez.', 'O chão estava quente. Fazia dez anos do fogo.'] },
    { k: 'canions', se: c => c.reg === 'canions', f: ['Aqui a gente fala baixo.', 'As pedras são fofoqueiras.'] },
    { k: 'verde', se: c => c.reg === 'verde', f: ['Está vendo aquela folha? É maior que a minha cama.', 'E mais limpa.'] },
    { k: 'baia', se: c => c.reg === 'baia', f: ['No porto pagavam a gente em peixe.', 'Peixe seco. De quando tinha peixe.'] },
    { k: 'dunas', se: c => c.reg === 'dunas', f: ['A Odete ia me esfolar se me visse aqui.'] },
    { k: 'peso', se: c => c.pesado('joca2'), f: ['Opa. O joelho falou comigo agora.', 'Ele disse que é muita coisa.'] },
  ],
};

// ---------- o que eles acham do que você faz ----------
// d: quanto muda; m: como aparece no menu dele; b: o balão na hora; p: como ele diz na conversa séria
export const FATOS = {
  entregouVila: { joca: { d: -0.35, m: 'você entregou a Vila na Pedra', b: 'Você contou. Por noventa cunhas.', p: 'Aquela gente escondia ferro para não abaixar a cabeça. Você contou onde.' }, joca2: { d: -0.4, m: 'você entregou a Vila na Pedra', b: 'Eles confiaram na gente...', p: 'Eu fiquei preso com aquele bando. E você foi lá ajudar o bando.' } },
  roubouVila: { joca: { d: -0.12, m: 'você esvaziou o cofre da vila', p: 'Cada saco tinha um nome bordado. Você viu os nomes.' }, joca2: { d: -0.3, m: 'você esvaziou o cofre da vila', b: 'Esse dinheiro é o sossego deles.', p: 'Dinheiro de vila é dinheiro de todo mundo. E quem paga a falta não é você.' } },
  furto: { joca: { d: -0.05 }, joca2: { d: -0.22, m: 'você furta de quem tem pouco', b: 'Ela mal tem o que comer...', p: 'Você mete a mão na caixa de gente que tem pouco. Eu já fui essa gente.' } },
  algema: { joca: { d: -0.3, m: 'você pôs ferro das Correntes no pulso de alguém', b: 'Esse ferro eu conheço.', p: 'Você andou com alguém preso no mesmo ferro que me prendeu. E puxou.' }, joca2: { d: -0.05 } },
  caravana: { joca: { d: -0.12, m: 'você atacou gente que só carregava', b: 'Eles só carregavam.', p: 'Você atacou quem só carregava. Carregar não é crime.' }, joca2: { d: -0.45, m: 'você atacou uma caravana da Guilda', b: 'São carregadores! Eu era um deles!', p: 'Você atacou uma caravana. Eu conheço quem anda ali. Eu era quem andava ali.' } },
  fendas: { joca: { d: -0.28, m: 'você fez mal ao povo das fendas', b: 'Aqui não. Com eles, não.', p: 'O povo das fendas não tem quase nada, e você fez mal a eles. Na minha frente.' }, joca2: { d: -0.08 } },
  presos: { joca: { d: -0.28, m: 'você viu gente na jaula e foi embora', b: 'Eles viram a gente ir embora.', p: 'Tem gente na jaula, debaixo da estação. Você viu. E a gente foi embora.' }, joca2: { d: -0.12, m: 'você viu gente na jaula e foi embora', p: 'Tem gente presa debaixo da estação. Você viu e foi embora. Eu fiquei numa daquelas, sabe?' } },
  largou: { joca: { d: -0.16, m: 'você o deixou caído na areia', p: 'Eu caí, e você continuou andando. Fiquei olhando as suas costas.' }, joca2: { d: -0.16, m: 'você o deixou caído na areia', p: 'Eu caí e você nem olhou para trás. Achei que era a jaula de novo.' } },
  sede: { joca: { d: -0.1, m: 'ele passa sede e fome ao seu lado', p: 'Eu ando seco faz dias. Você bebe na minha frente.' }, joca2: { d: -0.1, m: 'ele passa sede e fome ao seu lado', p: 'Eu ando com a língua colada faz dias, e o cantil está aí na sua cintura.' } },
  peso: { joca: { d: -0.07, m: 'você o carrega demais há dias', p: 'Você põe carga em mim como punham na fila. Sem perguntar.' }, joca2: { d: -0.12, m: 'você o carrega demais há dias', p: 'Faz dias que eu ando dobrado. Carregar eu carrego. Mas bicho a gente descansa.' } },
  divida: { joca2: { d: -0.1, m: 'você deve e não paga', b: 'Dívida cresce de noite, sabia?', p: 'Você deve e não paga. A conta de um homem assim sempre cai em quem está do lado.' }, joca: { d: 0 } },
  // o que eles gostam de ver
  soltou: { joca: { d: 0.35, b: 'Isso. Isso é que é barulho bom.' }, joca2: { d: 0.18, b: 'Vão! Corram! Ninguém vai cobrar!' } },
  jarro: { joca: { d: 0.12, b: 'Água dividida não acaba.' }, joca2: { d: 0.05 } },
  bomba: { joca: { d: 0.4, b: 'Escuta. Parou. ...Ela voltou a cantar.' }, joca2: { d: 0.12 } },
  gole: { joca: { d: 0.05 }, joca2: { d: 0.05 } },
  quitou: { joca2: { d: 0.22, b: 'Conta paga é a melhor cama que existe.' }, joca: { d: 0.02 } },
  ajudou: { joca2: { d: 0.2, b: 'Obrigado. Por eles.' }, joca: { d: 0.08 } },
  fogo: { joca: { d: 0.05 }, joca2: { d: 0.05 } },
  capataz: { joca: { d: 0.3, b: 'Ele não apita mais.' }, joca2: { d: 0.08 } },
  brasa: { joca: { d: 0.12, b: 'Ele queria me vender de volta.' }, joca2: { d: 0.04 } },
  gaiola: { joca: { d: -0.06, b: 'Eu sei o tamanho dela por dentro. Sem entrar.' }, joca2: { d: -0.04, b: 'Ficou... bem-feita. Podia ter ficado um pouco pior.' } },
  duelo_venceu: { joca: { d: 0.1, b: 'Um contra um, e a mão estendida no fim. Assim eu respeito.' }, joca2: { d: 0.06, b: 'Eu não respirei uma vez. Nenhuma!' } },
  duelo_perdeu: { joca: { d: 0.04, b: 'Perdeu em pé. Quase. Conta.' }, joca2: { d: 0.02, b: 'Tá inteiro? Mostra os dedos. Todos.' } },
  roda_venceu: { joca: { d: 0.03, b: 'Dinheiro suado é dinheiro.' }, joca2: { d: 0.04, b: 'Eu gritei o seu nome! Você ouviu?' } },
  unico: { joca: { d: 0.12, b: 'Bicho velho merece silêncio. Fica um pouco.' }, joca2: { d: 0.08, b: 'Ninguém vai acreditar. Ninguém!' } },
  prendeu: { joca: { d: -0.04, b: 'Mãos atadas. Eu conheço esse passo.' }, joca2: { d: 0.02, b: 'Vai devagar com a corda, tá? Machuca.' } },
  prendeuMorador: { joca: { d: -0.4, m: 'você tirou uma pessoa da casa dela', b: 'Foi assim comigo. Igual.', p: 'Você pegou uma pessoa na porta de casa. Foi assim que me levaram.' }, joca2: { d: -0.4, m: 'você tirou uma pessoa da casa dela', b: 'Essa pessoa não fez nada! Você sabe que não fez!', p: 'Aquela pessoa tinha casa. Tinha gente esperando. Você viu e fez assim mesmo.' } },
  vendeu: { joca: { d: -0.7, m: 'você vendeu uma pessoa para as Correntes', b: 'Quanto. Me diz quanto foi.', p: 'Você vendeu uma pessoa. Contou as cunhas na minha frente. Quanto você pediria por mim?' }, joca2: { d: -0.45, m: 'você vendeu uma pessoa para as Correntes', b: 'Você... vendeu. Vendeu gente.', p: 'Eu fico pensando naquela pessoa que você vendeu. No nome dela. Você lembra?' } },
  soltouCativo: { joca: { d: 0.14, b: 'Porta aberta. Assim é melhor.' }, joca2: { d: 0.1, b: 'Viu? Não doeu.' } },
  enfaixou: { joca: { d: 0.03, b: 'Cuidou de quem te bateu. Anotado.' }, joca2: { d: 0.05, b: 'Isso é bonito, sabia?' } },
  deixouFome: { joca: { d: -0.3, m: 'você deixou uma pessoa com sede na gaiola', b: 'A caneca dele está vazia.', p: 'Tem uma pessoa com sede na sua gaiola. Eu já fui essa caneca vazia.' }, joca2: { d: -0.28, m: 'você deixou uma pessoa com sede na gaiola', p: 'Quem prende tem que dar água. Até o Cascalho dava água.' } },
  deixouMorrer: { joca: { d: -0.6, m: 'você deixou uma pessoa morrer na gaiola', p: 'Ele morreu de sede. Com o seu cantil do lado.' }, joca2: { d: -0.5, m: 'você deixou uma pessoa morrer na gaiola', p: 'Eu ajudei a levantar aquelas grades. Não consigo nem olhar.' } },
  acabou: { joca: { d: -0.02 }, joca2: { d: -0.08, m: 'você matou quem já estava no chão', b: 'Ele já estava no chão...', p: 'Eles já estão caídos quando você faz isso. Eu tento não olhar.' } },
  executou: { joca: { d: -0.03, b: 'Ele já tinha largado a arma.' }, joca2: { d: -0.12, m: 'você matou quem tinha se rendido', b: 'Ele estava de joelhos. Ele estava de joelhos!', p: 'Aquele homem tinha se rendido. Eu fico vendo ele de joelhos.' } },
  poupou: { joca: { d: 0.06, b: 'Deixou ir. Vamos ver se ele merece.' }, joca2: { d: 0.06, b: 'Ainda bem. Já vi morte demais essa semana.' } },
};

// ---------- a lembrança: o que aconteceu volta na conversa, uma vez só ----------
export const LEMBRA = {
  largou: { joca: ['Naquele dia eu caí e vi você ficar pequeno.', 'Só queria que você soubesse que eu vi.'], joca2: ['Lembra quando eu caí e você seguiu?', 'Eu lembro.'] },
  esperou: { joca: ['Naquele dia você me esperou levantar.', 'Na fila, passavam por cima.'], joca2: ['Você ficou do meu lado quando eu apaguei.', 'A Guilda teria pego a carga primeiro.'] },
  gole: { joca: ['Aquele gole, no outro dia.', 'Ninguém nunca me deu do próprio cantil.'], joca2: ['Aquela água que você me deu estava quente e com areia.', 'Melhor que eu já bebi.'] },
  brasa: { joca: ['Ainda penso no Brasa caindo.', 'Achei que ia sentir alguma coisa. Só senti fome.'], joca2: ['Todo bar conta a queda do Brasa de um jeito.', 'Eu conto que era eu do seu lado.'] },
  capataz: { joca: ['Acordei hoje e não ouvi o apito.', 'Demorei para entender por quê.'], joca2: ['Derrubar o Capataz... tem mãe que não sabe disso e já dorme melhor.'] },
  soltou: { joca: ['Pensei nos que a gente soltou.', 'Um deles não sabia andar sem contar. Eu sei como é.'], joca2: ['Aquela gente saindo da jaula, tapando o sol com a mão...', 'Eu fiz igualzinho.'] },
  bomba: { joca: ['De noite, encosto o ouvido no chão.', 'Ela ainda canta. Foi a gente.'], joca2: ['Você parou uma máquina com a mão. Uma mão só!', 'Eu conto isso para todo mundo.'] },
  ajudou: { joca: ['Os da caravana iam fugir de mim. Depois me deram pão.'], joca2: ['O pessoal da caravana mandou lembrança.', 'Fazia tempo que me chamavam pelo nome.'] },
  cinzas: { joca: ['Desde as Cinzas eu tusso preto.', 'Aquela vila tinha brinquedo no chão.'], joca2: ['Aquela cinza ainda está na minha orelha.'] },
  canions: { joca: ['Naqueles paredões vermelhos eu dormi bem.', 'Pedra segura o calor. Podia morar lá.'], joca2: ['Lembra do eco nos Cânions?', 'Acho que ele ainda está respondendo.'] },
  verde: { joca: ['No Verde a água caía do alto e ninguém cobrava.', 'Fiquei esperando a conta.'], joca2: ['Contei da chuva para um carregador. Ele riu de mim.', 'Um dia eu levo ele lá.'] },
  baia: { joca: ['Naquelas naves cabia o meu povo inteiro.', 'Ninguém ofereceu.'], joca2: ['Aquele porto sem mar me deixou triste.', 'Deixaram as cordas amarradas, você viu?'] },
  dunas: { joca: ['No Mar de Dunas eu contei os passos errado de propósito.', 'Para ele não me ouvir.'], joca2: ['Se perguntarem, a gente nunca esteve no Mar de Dunas.', 'Mas esteve!'] },
  tempestade: { joca: ['Perto da Torre eu ouvi o meu nome.', 'O de antes. O que a minha mãe usava.'], joca2: ['Aquele trovão perto da Torre vinha de baixo.', 'Trovão vem de cima. Não vem?'] },
  rival: { joca: ['Aquele que voltou atrás de você...', 'Gente que perde o nome volta mesmo.'], joca2: ['Ele andou esse deserto todo só por sua causa.', 'Eu não sei se é ódio ou falta do que fazer.'] },
};

// ---------- cinco noites, uma história de cada um ----------
// l: o que ele conta; r: o que você pode dizer [resposta, quanto muda, o que ele diz]
export const NOITES = {
  joca: [
    { l: ['Na fila a gente andava amarrado de seis em seis. Eu era o terceiro.', 'O quarto se chamava Ixo. Falava o tempo todo, baixinho, sem mexer a boca.', 'Eu nunca vi a cara dele direito. Só a voz, nas minhas costas.'],
      r: [['Do que ele falava?', 0.03, ['De comida. Inventava prato. Lagarto com mel, pão do tamanho de uma porta.', 'A gente ficava com mais fome e andava melhor.']], ['E o que você respondia?', 0.03, ['Nada. Por dois anos, nada.', 'Hoje eu falo mais do que falei a vida toda. Culpa sua.']], ['(Ficar em silêncio.)', 0.02, ['...', 'É. Assim mesmo que a gente ouvia ele.']]] },
    { l: ['Um dia o Ixo falou uma coisa que não era comida.', 'Ele disse: "A grade do ralo é velha. Conta os pregos."', 'Passei quarenta noites contando pregos com o dedo.'],
      r: [['Quantos eram?', 0.03, ['Onze. Nove firmes e dois de enfeite.', 'Eu ainda sei onde fica cada um.']], ['Você confiou nele?', 0.03, ['Confiar era a única coisa que não pesavam no fim do dia.']], ['Era arriscado.', 0.01, ['Era. Ficar também era. Só que ficar demora mais.']]] },
    { l: ['Fomos numa noite fria. Burrice de Escamado: de noite eu mal levanto o braço.', 'O Ixo era magro e passou. Eu fui atrás, e o chifre prendeu.', 'Ele podia ter corrido.'],
      r: [['Ele correu?', 0.02, ['Voltou. Segurou a minha cabeça com as duas mãos e puxou.', 'O chifre quebrou. O barulho acordou todo mundo.']], ['O que você fez?', 0.03, ['Mandei ele ir. Primeira vez que falei com ele.', 'A primeira coisa que o Ixo ouviu de mim foi "vai".']]] },
    { l: ['O capataz queria saber de quem tinha sido a ideia.', 'Perguntou com calma. Calma é o que dá mais medo.', 'Eu disse que foi minha. O olho foi por isso.'],
      r: [['E o Ixo?', 0.03, ['Não sei. Naquela noite ventou.', 'O vento apaga passo. Eu escolho achar que foi sorte.']], ['Você salvou a vida dele.', 0.03, ['Pode ser. Ou ele morreu de sede a uma duna dali.', 'Eu fico com a primeira. Custou um olho, é minha.']], ['Valeu a pena?', 0.01, ['Pergunta para o olho que ficou.', 'Ele está vendo uma fogueira e ninguém amarrado. Vale.']]] },
    { l: ['Tenho pensado no que fazer com esse resto de vida.', 'Na fila você não pensa nisso. O dia de amanhã já vem pronto.', 'Descobri que não quero vingança. Quero uma porta. Que eu abra e feche.'],
      r: [['Pode ser a nossa.', 0.1, ['...', 'Então vou precisar de dobradiça. E você me avisa quando errar o prato do Ixo. Vou tentar o lagarto com mel.']], ['E se o Ixo estiver vivo?', 0.05, ['Aí ele me acha. Eu sou fácil de achar: um chifre só.', 'E dessa vez eu respondo.']], ['Você merece.', 0.05, ['Merecer é palavra de quem pesa as coisas.', 'Eu só vou querer. É mais simples.']]] },
  ],
  joca2: [
    { l: ['Meu pai era carregador. O pai dele também. A gente nasce com a costa larga, diz a minha mãe.', 'Ele me ensinou a pôr a carga no chão antes de cair. Nunca depois.', 'Parece bobagem. Todo carregador que eu vi morrer caiu com a carga em cima.'],
      r: [['Ele ainda carrega?', 0.03, ['Não. O joelho foi embora antes dele.', 'Mas ainda reclama do jeito que eu amarro o nó.']], ['Foi ele que te ensinou a assobiar?', 0.03, ['Foi! Você reparou.', 'É para o da frente saber que você não caiu. Se eu parar de assobiar, olha para trás.']]] },
    { l: ['Entrei na Guilda por causa de uma dívida do meu pai. Uma carga perdida, faz vinte anos.', 'Fardo de vidro. Escorregou, quebrou tudo. Ele chorou mais que a mulher do vidro.', 'A Guilda foi boazinha: deixou o filho pagar.'],
      r: [['Quanto falta?', 0.02, ['Ninguém me diz. Eu pergunto e mostram um livro grosso.', 'Livro grosso é o jeito educado de dizer "muito".']], ['Isso não é justo.', 0.04, ['Não. Mas é organizado.', 'Coisa errada bem anotada parece certa. Já reparou?']]] },
    { l: ['Uma vez eu larguei uma carga de propósito.', 'Tinha um menino na estrada, com febre. Uns seis anos. Sozinho.', 'Ou eu levava o sal, ou levava ele. Os dois não dava.'],
      r: [['Levou o menino.', 0.04, ['Levei. Até a Vila do Trilho. A Joana cuidou dele.', 'Descontaram o sal de mim. Mais um ano no livro grosso.']], ['O que aconteceu com ele?', 0.03, ['Está vivo. Virou um moleque chato que joga pedra em calango.', 'Melhor carga que eu já entreguei.']], ['Era muito sal?', 0.01, ['Trinta quilos. Dei uma volta lá depois, para buscar.', 'Já tinham levado. Aqui nada fica no chão.']]] },
    { l: ['Quando o Cascalho parou a caravana, deu tempo de correr.', 'Todo mundo correu. Eu fiquei desamarrando o Tijolo, o lagarto velho da carga.', 'Se eu deixasse ele amarrado, comiam ele ali mesmo.'],
      r: [['O Tijolo escapou?', 0.04, ['Escapou! Saiu bufando, nem me agradeceu.', 'Fui preso por causa de um lagarto mal-educado.']], ['Você podia ter morrido.', 0.02, ['Podia. Mas eu ia ter que lembrar da cara dele.', 'Prefiro lembrar da jaula.']]] },
    { l: ['Sabe a dívida do meu pai? A Odete me contou uma coisa, antes daquela viagem.', 'Ela achou a folha no livro grosso. Estava paga. Fazia três anos.', 'Três anos carregando de graça, e ninguém me avisou.'],
      r: [['E o que você fez?', 0.03, ['Fui na viagem. Já tinha amarrado a carga.', 'Era a última. Ia pedir as contas na volta. Aí veio o Cascalho.']], ['Agora você está livre.', 0.08, ['Estou, né?', 'Engraçado. Continuo carregando peso. Mas agora, quando dói, é porque eu quis.']], ['Vamos cobrar da Guilda.', 0.05, ['Ha! Um dia. Com juros.', 'Quero em peixe. Só para ver a cara deles procurando.']]] },
  ],
};
// depois da história, e nas noites em que não há mais o que contar
export const FOGO = {
  joca: [['Lagarto com mel ainda não deu certo.', 'Falta o mel. E o lagarto não ajudou.'], ['Fogo é o único bicho que morde e a gente chama para perto.'], ['Hoje foi um dia bom. Ninguém contou a gente.'], ['Dorme você. Eu fico olhando. Aprendi a gostar de vigiar para fora.'], ['A minha mãe dizia que o sal guarda tudo o que ouve.', 'Então cuidado com o que você ronca.']],
  joca2: [['Se eu tivesse uma cunha para cada passo...', 'Teria gastado tudo em bota.'], ['Vi uma estrela cair. Pedi um joelho novo.'], ['Esse fogo está bom. Quem fez? Fui eu. Obrigado.'], ['Meu pai ia gostar de você.', 'Ia reclamar do seu nó, mas ia gostar.'], ['Escuta esse silêncio.', 'Pronto, já escutou. Agora deixa eu te contar uma coisa...']],
};
export const FOGO_DUPLA = [
  [['joca', 'Lagarto com mel. Quem prova primeiro?'], ['joca2', 'Isso aqui é lagarto?'], ['joca', 'É.'], ['joca2', 'E isso é mel?'], ['joca', 'Não.']],
  [['joca2', 'Quando a gente parar de andar, vou abrir um bar.'], ['joca', 'Você ia beber o estoque.'], ['joca2', 'Por isso eu preciso de um sócio que não bebe cerveja.'], ['joca', 'Eu bebo cerveja.'], ['joca2', 'Então vamos falir com alegria.']],
  [['joca', 'Você ronca.'], ['joca2', 'Eu ronco, você chia.'], ['joca', 'Um dia alguém vai achar que é uma máquina e vai tentar consertar.']],
  [['joca2', 'Ele salvou nós dois. Reparou?'], ['joca', 'Reparei.'], ['joca2', 'E a gente nunca falou nada.'], ['joca', 'Ele está sentado aqui, Joca. Está ouvindo.']],
];

// ---------- quando ele não está contente ----------
export const EMBURRADO = {
  joca: { curto: ['Hm.', 'Fala logo.', 'Estou ouvindo. Não quer dizer que concordo.'], resmunga: ['...', 'Quarenta e um. Quarenta e dois.', 'Eu ando com você. Hoje, só isso.'], nao: 'Hoje não tenho história para você.', longe: 'Prefiro andar daqui de trás.' },
  joca2: { curto: ['Que foi.', 'Diz.', 'Hoje eu não estou para conversa. Eu. Imagina.'], resmunga: ['(Ele parou de assobiar.)', 'Não é nada. É sim.', 'Vai indo. Eu vou no meu passo.'], nao: 'Não. Hoje eu só quero ver o fogo.', longe: 'Vou andar aqui atrás, tá?' },
};
export const SERIO = {
  joca: { chama: 'Para um pouco. Quero falar.', abre: ['Eu te devo uma porta, então vou dizer na sua cara.'], um: ['Se isso continuar, eu sigo sozinho.'], dois: ['Já falei disso uma vez. Não vou falar três.', 'Na próxima, eu só vou embora.'],
    sim: ['Certo. Eu vou olhar as suas mãos, não a sua boca.'], nao: ['Eu sei. É por isso que estou avisando.'], vai: ['Chegou a hora.', 'Você abriu uma jaula para mim. Eu não esqueço. Mas não vou andar atrás disso.', 'Vou procurar aquela vila dentro do sal que a minha mãe falava.'], fica: ['...', 'Uma vez. Eu fico mais uma vez. Não por mim: por aquela porta.'], naoFica: ['Não. Você já teve a sua vez.'] },
  joca2: { chama: 'Ei. Dá para parar um instante?', abre: ['Eu não sou bom em ficar bravo, então presta atenção, que é raro.'], um: ['Eu gosto de andar com você. Mas desse jeito eu não consigo.'], dois: ['É a segunda vez que eu falo. Meu pai dizia que a terceira é com as costas.'],
    sim: ['Tá bom. Tá. Eu acredito. Não me faz de bobo.'], nao: ['Então tá. Mas eu falei, hein. Falei.'], vai: ['Bom... eu arrumei as minhas coisas.', 'Você me tirou da jaula quando ninguém quis pagar. Isso não some. Mas eu não consigo mais.', 'Vou pedir serviço para a Odete. Se um dia passar por lá...'], fica: ['Ah... não faz essa cara.', 'Tá. Mais uma chance. A última, viu? Dessa vez é a última mesmo.'], naoFica: ['Não dá. Desculpa. Eu já fiquei uma vez.'] },
};
// longe de você, onde ele foi parar
export const FORA = {
  joca: { oi: ['Você me achou. Ou achou o lugar e eu estava nele.', 'Aqui me chamam pelo nome que eu tinha antes. Não, não vou te dizer qual é.'], ainda: ['Ainda estou com aquilo atravessado.'], deixa: 'Faz alguma coisa boa por esse povo. Eles me contam tudo.', volta: ['Ouvi dizer que você mudou. Aqui o sal fala.', 'A porta é a mesma. Vamos.'], pede: 'Pedir para o Sarko voltar', errei: 'Dizer que você errou' },
  joca2: { oi: ['Olha só quem é! Quer dizer... oi. Eu ainda estou bravo.', 'A Odete me deu serviço de contar fardo. Sentado! Imagina.'], ainda: ['Mas eu não esqueci.'], deixa: 'Paga o que deve, ajuda uma caravana. Aqui a notícia chega antes da carga.', volta: ['A Odete diz que falam bem de você na estrada.', 'E eu não aguento mais contar fardo. Bora!'], pede: 'Pedir para o Joca voltar', errei: 'Dizer que você errou' },
};

// ---------- na rua: dois moradores conversam quando você passa ----------
export const RUA = [
  { k: 'preco', f: ['Trinta cunhas num pão!', 'Era de ontem, por isso o desconto.'] }, { k: 'telhado', f: ['Consertou o telhado?', 'Consertei. Agora a areia entra só pela porta.'] },
  { k: 'poco', f: ['A água do poço baixou.', 'Baixou nada. A corda é que esticou.', 'Corda não estica assim.'] }, { k: 'filho', f: ['Seu menino cresceu.', 'Cresceu. Agora derruba coisa mais alta.'] },
  { k: 'dizimo', f: ['Já separou o Dízimo?', 'Separei. Separei bem longe do Cobrador.'] }, { k: 'sonho', f: ['Sonhei com o mar.', 'Como era?', 'Molhado.'] },
  { k: 'radio', f: ['Meu rádio falou a noite toda.', 'E disse o quê?', 'Nome. Um monte. Nenhum meu, graças a Deus.'] }, { k: 'bicho', f: ['Ouviu as hienas?', 'Ouvi. Uma delas ri igual a você.'] },
  { k: 'velho', f: ['No meu tempo tinha trem.', 'No seu tempo tinha dente também.'] }, { k: 'noite', se: c => c.noite, f: ['Já é tarde. Entra.', 'Estou esperando esfriar.', 'Já esfriou. Você é que é teimosa.'] },
  { k: 'cedo', se: c => c.cedo, f: ['Dormiu bem?', 'Dormi. Acordei foi mal.'] }, { k: 'vento', se: c => c.vento, f: ['Fecha a janela!', 'Que janela? Ela foi embora com o vento.'] }, { k: 'sol', se: c => c.sol, f: ['Que calor.', 'Sempre foi assim.', 'Não perguntei. Só falei.'] },
  { k: 'brasa', se: c => c.G.donos.brasaCaiu, f: ['Diz que o Brasa caiu.', 'Diz que foi um só.', 'Um só nada. Foram dez, meu primo viu.'] }, { k: 'capataz', se: c => c.G.q.capataz, f: ['Os túneis ficaram quietos.', 'Quieto é bom?', 'É a primeira vez que eu durmo sem trancar a porta.'] },
  { k: 'canta', se: c => c.G.fendas.canta, f: ['O sal está cantando de novo, lá no leste.', 'Sal não canta.', 'Vai lá dizer isso para ele.'] },
  // sobre você
  { k: 'bom', voce: true, se: c => c.fama('moradores') > 0.45, f: ['É aquele ali, ó.', 'Mais baixo do que eu imaginava.', 'Fala baixo. Mas é boa gente.'] },
  { k: 'bom2', voce: true, se: c => c.fama('moradores') > 0.3, f: ['Foi quem ajudou a Celeste com a bomba.', 'E a Zuleica. Isso ainda acontece?'] },
  { k: 'forte', voce: true, se: c => c.forte, f: ['Os da estrada saem da frente quando esse aí passa.', 'E você?', 'Eu já estava saindo.'] }, { k: 'forte2', voce: true, se: c => c.forte, f: ['Faz uma semana que não assaltam meu primo.', 'É por causa daquele ali.', 'Então dá bom dia. Anda, dá bom dia.'] },
  { k: 'mau', voce: true, se: c => c.fama('moradores') < -0.15, f: ['Não olha. Está passando.', 'Já escondi a galinha.', 'Você não tem galinha.', 'É. Alguém levou.'] },
  { k: 'ferrugem', voce: true, se: c => c.fama('ferrugem') > 0.45, f: ['Esse anda com a Ferrugem.', 'Então sorri. Sorri e não fala do ferro no quintal.'] },
  { k: 'imperio', voce: true, se: c => c.fama('imperio') < -0.5, f: ['O nome dele está no livro preto.', 'O meu também estaria, se soubessem.'] },
  { k: 'casco', voce: true, se: c => c.raca === 'casco', f: ['Aquilo respira?', 'Não. Mas ouviu você.'] }, { k: 'escamado', voce: true, se: c => c.raca === 'escamado', f: ['Um Escamado sem corrente.', 'E daí?', 'E daí que eu achei bonito.'] },
  { k: 'dupla', voce: true, se: c => c.comigo('joca') && c.comigo('joca2'), f: ['Um Escamado, um carregador e aquele ali.', 'Parece começo de piada.', 'Parece fim de bandido.'] },
  { k: 'sarko', voce: true, se: c => c.comigo('joca'), f: ['O Escamado tem um chifre só.', 'O outro ele deve ter usado.'] },
  { k: 'mascara', mascara: true, f: ['Quem é, de rosto coberto?', 'Quem cobre o rosto não quer que pergunte.'] }, { k: 'mascara2', mascara: true, f: ['Mais um de pano na cara.', 'Ou é areia, ou é dívida.'] },
  { k: 'sangue', voce: true, se: c => c.ferido, f: ['Esse está sangrando na rua.', 'Deixa. A benzedeira também precisa comer.'] },
];

// ---------- perguntas suas para quem mais fala ----------
// t: a pergunta; r: a resposta, que pode depender do que você fez; se: só quando faz sentido
const ha = (c, sim, nao) => (c ? sim : nao);
export const PERGUNTAS = {
  tonha: [
    { k: 'pai', t: 'Seu pai abriu o bar com um barril. De quê?', r: ['De água.', 'Ele vendia água como se fosse cerveja. Funcionou uns dois anos.'] },
    { k: 'mal', t: 'Quem você não deixa entrar aqui?', r: c => ha(c.fama('moradores') < -0.15, ['Por enquanto? Você está quase na lista.', 'Paga a cerveja e se comporta.'], ['Quem vende gente. O resto eu aguento.', 'Uma vez entrou um das Correntes. Saiu pela janela. Não estava aberta.']) },
    { k: 'casa', se: c => !!c.G.casa, t: 'Como era o seu falecido?', r: ['Consertava tudo, menos o telhado. "Amanhã", ele dizia.', 'Se ouvir martelo de noite, não se assuste. É ele, atrasado.'] },
    { k: 'capataz', se: c => c.G.q.capataz, t: 'Contar que o Capataz caiu', r: ['...', 'Senta. Hoje é por conta da casa. E eu não digo isso desde que o trem parou.'] },
  ],
  celeste: [
    { k: 'sozinha', t: 'Você cuida daqui sozinha?', r: ['A torneira cuida de mim, isso sim. Quem tem água nunca fica só.', 'Às vezes eu queria.'] },
    { k: 'pai', t: 'Como era o seu pai?', r: ['Quieto. Media a água todo dia, como quem mede febre de filho.', 'No último ano ele media duas vezes.'] },
    { k: 'bomba', se: c => c.G.q.eng === 2, t: 'A bomba está girando bem?', r: ['Que é uma beleza. Você ouve de noite? Parece um bicho mastigando.', 'Durmo melhor com ela do que sem.'] },
    { k: 'agua', se: c => c.G.fendas.canta, t: 'Contar que a água das fendas voltou', r: ['Então é por isso. Subiu meio dedo na semana passada.', 'Achei que era eu ficando velha.'] },
  ],
  zuleica: [
    { k: 'onibus', t: 'Para onde ia esse ônibus?', r: ['Da estação até a praia. Meu pai dizia "praia" e ficava olhando a areia.', 'Última viagem foi com ele e mais ninguém. Parou aqui. Fiquei.'] },
    { k: 'medo', t: 'Não tem medo, sozinha na estrada?', r: c => ha(c.G.donos.brasaCaiu, ['Tinha. Agora que o Brasa caiu, tenho só o hábito.', 'Ainda durmo com a chave de roda. Não por medo. Por companhia.'], ['Tenho. Medo é que nem óleo: na medida, a máquina anda.', 'Demais, ela patina.']) },
    { k: 'caixa', se: c => c.G.q.ferr === 2, t: 'As ferramentas ainda servem?', r: ['Servem tanto que consertei a porta. Agora ela fecha.', 'Passei vinte anos com ela aberta. Senti falta do vento, acredita?'] },
    { k: 'radio', t: 'Esse rádio do ônibus funciona?', r: ['Funciona quando quer. De madrugada fala nome, de tarde fala número.', 'Meu pai anotava os números. Achava que era loteria.'] },
  ],
  bento: [
    { k: 'ferro', t: 'Onde você aprendeu?', r: ['Com a minha tia. Ela batia de um jeito que o ferro pedia desculpa.', 'Eu só bato.'] },
    { k: 'arma', t: 'Você sabe o que fazem com as suas lâminas?', r: ['Sei. Também sei o que fazem sem elas.', 'Não durmo pior por isso. Também não durmo melhor.'] },
    { k: 'ceu', se: c => c.tem('ferroCeu'), t: 'Já bateu ferro do céu?', r: ['Uma vez. Ele não esquenta igual. Fica olhando para você.', 'Se tiver, traz. Eu paro tudo.'] },
    { k: 'ruco', se: c => c.visto('ferrugem'), t: 'Conhece o Mestre Ruço?', r: ['Fomos aprendizes no mesmo fole. Ele escolheu a Ferrugem, eu escolhi a praça.', 'Ele ficou com o melhor carvão. Eu, com os vizinhos.'] },
  ],
  anselmo: [
    { k: 'rei', t: 'Você viu mesmo a Arca por dentro?', r: c => ha(c.visto('arca'), ['Você também já viu de perto, pela sua cara.', 'Então me diz: ainda tem flor na fonte? Eu nunca sei se sonhei a flor.'], ['Vi. Entrei pela porta dos fundos, saí pela janela.', 'Fiquei lá dentro o tempo de uma sopa. Conto isso faz quarenta anos.']) },
    { k: 'passe', t: 'Como se arranja um passe?', r: ['Comprado, custa caro. Ganho, custa a vergonha. Falso, custa sorte.', 'O melhor falsificador mora encostado no muro. Procura quem não tem nada para esconder: é ele.'] },
    { k: 'velho', t: 'Quantos anos você tem?', r: ['Mais que o balcão, menos que a sede.'] },
  ],
  vela: [
    { k: 'fe', t: 'Por que alguém iria até a Torre?', r: ['Por que alguém fica aqui?', 'Eu perguntei isso para trinta pessoas. Só uma respondeu, e respondeu dormindo.'] },
    { k: 'medo', t: 'E se não houver nada lá?', r: ['Então alguém está há cem anos falando sozinho no escuro.', 'Isso também merece uma visita.'] },
    { k: 'mosteiro', se: c => c.visto('mosteiro'), t: 'Contar que você esteve no Mosteiro', r: ['Contou as camas? Ninguém conta. São mais camas do que monges.', 'Sempre foram. Arrumadas, todo dia, com lençol limpo.'] },
    { k: 'nome', t: 'O rádio já disse o meu nome?', r: ['Não sei como você se chama. Ninguém sabe.', 'Curioso, não é? Um dia ele vai dizer, e você vai ser o único a não estranhar.'] },
  ],
  kesh: [
    { k: 'guia', t: 'Você ainda leva gente pelo sal?', r: ['Levo quem escuta. Quem fala muito, eu levo até a metade.'] },
    { k: 'povo', t: 'Por que saiu das fendas?', r: c => ha(c.G.fendas.canta, ['Porque a água parou de cantar, e eu não aguentei o silêncio.', 'Dizem que voltou. Se foi você... que o sal te guarde. Acho que vou para casa.'], ['A água estava parando de cantar. Uns ficaram para ouvir o fim.', 'Eu não tive coragem.']) },
    { k: 'sarko', se: c => c.comigo('joca'), t: 'Você conhece o Sarko?', r: ['Pela marca no pulso, conheço todos eles.', 'Ele anda atrás de você e não na frente de alguém. Já é outra vida.'] },
  ],
  lua: [
    { k: 'nome', t: 'Lua é seu nome mesmo?', r: ['É o nome que eu uso de noite.', 'De dia ninguém me chama.'] },
    { k: 'regra', t: 'Tem alguma coisa que você não vende?', r: ['Gente. E notícia velha.', 'A primeira por princípio. A segunda porque estraga o nome da casa.'] },
    { k: 'divida', se: c => c.G.din.divida, t: 'E se eu não pagar?', r: ['Você vai pagar.', 'Não é ameaça. Eu escolho bem para quem eu empresto.'] },
    { k: 'covil', se: c => c.visto('covil'), t: 'O que você sabe do Cascalho?', r: ['Que ele guarda troco. Bandido que guarda troco pensa no mês que vem.', 'É com esse que se negocia. E é desse que se tem medo.'] },
  ],
  dimas: [
    { k: 'fugiu', t: 'Por que você largou a Ferrugem?', r: ['Mandaram a gente cobrar uma vila. A vila não tinha.', 'O capitão disse: "então cobra a vila". Eu entendi o que ele queria dizer.'] },
    { k: 'volta', t: 'Eles ainda te procuram?', r: c => ha(c.fama('ferrugem') > 0.45, ['Você é que me diga. Falam bem de você lá.', 'Se perguntarem...', 'Eu sei. Você nunca me viu.'], ['Procuram um homem de barba. Eu tirei a barba.', 'Não é muito, mas eles também não.']) },
    { k: 'forte', se: c => c.visto('forte'), t: 'Contar que você viu o Forte', r: ['Viu o pátio? De manhã todo mundo canta, e ninguém sabe a letra inteira.', 'Eu sabia. É o que me dá mais vergonha.'] },
  ],
  joana: [
    { k: 'trem', t: 'Por que ninguém foi embora daqui?', r: ['Para ir embora precisa de um lugar. Aqui já é um.'] },
    { k: 'marido', t: 'Você também acha que o trem volta?', r: ['Não. Mas varro a plataforma toda manhã.', 'Se voltar, não vai encontrar a casa suja.'] },
    { k: 'meninos', se: c => c.G.q.escamados === 2, t: 'Como estão o Sesh e o Varo?', r: ['O Varo riu ontem. Um riso feio, enferrujado.', 'Fiquei lavando o mesmo prato meia hora para ninguém ver a minha cara.'] },
    { k: 'joca', se: c => c.comigo('joca2'), t: 'Você conhece o Joca?', r: ['Conheço! Chegou aqui com um menino nas costas, faz anos. Largou o menino na minha cama e dormiu no chão, em pé quase.', 'Ainda me deve um cobertor.'] },
  ],
  osha: [
    { k: 'agua', t: 'Há quanto tempo vocês moram aqui?', r: ['Antes da areia. Antes da água também. A água foi visita.'] },
    { k: 'gente', t: 'Por que me deixou entrar?', r: c => ha(c.raca === 'escamado', ['Porque você demorou. A gente já estava esperando.', 'Não você. Alguém. Mas serve.'], ['Eu não deixei. Eu não impedi.', 'Quando você entender a diferença, varre o outro lado também.']) },
    { k: 'canta', se: c => c.G.fendas.canta, t: 'Agora que ela voltou a cantar, você dorme?', r: ['Menos. Fico ouvindo.', 'Gasto a noite com o que me devolveram. É um bom gasto.'] },
    { k: 'sarko', se: c => c.comigo('joca'), t: 'Mostrar o Sarko para ela', r: ['Vira para a luz, menino.', 'Esse queixo eu conheço. A mãe dele cantava desafinado. Não fala nada para ele. Deixa que eu falo, um dia.'] },
  ],
  odete: [
    { k: 'guilda', t: 'Você gosta de trabalhar para a Guilda?', r: ['Gosto de conta que fecha. A Guilda é o que tem.', 'Quando a conta não fecha, eu durmo mal e bebo café.'] },
    { k: 'joca', se: c => c.solto('joca2'), t: 'Por que não pagaram o resgate do Joca?', r: ['Eu mandei o papel com o selo. Três vezes. Voltou com um saco de sal vazio.', 'Você trouxe ele de volta de graça. Não sei como lançar isso no livro.'] },
    { k: 'rota', se: c => c.visto('abandonado') || c.visto('perdida'), t: 'E a rota do Mar de Dunas?', r: ['Não existe essa rota.', 'E se existisse, eu te diria para andar em cima da pedra.'] },
    { k: 'caravana', se: c => c.fama('guilda') > 0.3, t: 'O que dizem de mim na estrada?', r: ['Que quando você está por perto, a carga chega.', 'Nesse ofício não tem elogio maior.'] },
  ],
};
