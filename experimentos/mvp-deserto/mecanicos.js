// Rahal, mini jogo: o que se fala sobre braço e perna que faltam (01/01/2027). Quem instala (OFICIO_M), as falas soltas (FALA_M) e os
// cinco moradores com peça mecânica (GENTE_M). A regra está em membros.js. Nenhum deles explica os segredos do mundo.

// o que cada um sabe pôr
export const OFICIO_M = {
  ruco: { faz: ['pau', 'sucata'], pronto: ['Aperta. Range. Anda. Pronto.', 'Óleo toda semana, senão ela te deixa na mão.'] },
  bento: { faz: ['pau', 'sucata'], pronto: ['Lâmina eu faço de olho fechado. Isso aí eu fiz com os dois abertos.', 'Se ranger é porque está viva. Óleo nela.'] },
  odete: { faz: ['pau', 'sucata', 'oficina'], pronto: ['Firme. Dá uma volta no pátio antes de sair por aí.', 'A Guilda já pôs peça até em bicho. Você deu menos trabalho.'] },
  tenaz: { faz: ['oficina'], mul: 0.92, pronto: ['Trilho de trem. Dobra antes de quebrar.', 'Isso aí me deu orgulho. Não conta para o Cravo.'] },
  alva: { faz: ['pau', 'sucata', 'oficina', 'arca'], troca: true, pronto: ['Mexa. De novo. Devagar.', 'Você vai sonhar com o antigo por um tempo. Todos sonham.'] },
};

export const FALA_M = {
  fio: {
    braco: ['O braço está frio e escuro. Está por um fio.', 'Os dedos não fecham mais. O braço está por um fio.'],
    perna: ['A perna está escura do joelho para baixo. Está por um fio.', 'Você belisca a perna e não sente. Está por um fio.'] },
  fim: { braco: 'O braço já não dói. Isso é pior do que doer.', perna: 'A perna já não dói. Isso é pior do que doer.' },
  deles: {
    joca: { braco: 'Cauda cresce de novo. Braço, não. Eu conferi.', perna: 'Na fila, quem não andava ficava. Não me deixa.' },
    joca2: { braco: 'Meu braço... Era o bom. Era o de carregar.', perna: 'Carregador sem perna. Olha que piada besta.' } },
  vendo: {
    joca: { braco: 'Vi muito braço perdido na fila do sal. Os que viviam eram os teimosos. Você é teimoso.', perna: 'Não corre. Ninguém está contando os seus passos agora.' },
    joca2: { braco: 'O que pedir duas mãos, pede as minhas.', perna: 'Eu carrego fardo desde menino. Você pesa menos que sal. Só pedir.' } },
  leva: { joca: 'Sobe. Já carreguei pior, e de corrente.', joca2: 'Segura no meu pescoço. Não aperta.' },
  trouxe: ['Peça de Casco, inteira. Onde é que você achou isso?', 'Não precisa responder. Serviu como luva.'],
  fiado: ['Sem cunha? Eu ponho. Quem cobre é a Lua, do bar, e ela não esquece de ninguém.', 'Atrasou, ela manda lembrar. Com gente.'],
  troca1: ['Um membro bom. Inteiro. E você quer que eu tire.', 'Eu faço. Gente daqui pede isso mais do que você imagina. Só ouça: não tem volta.'],
  troca2: ['Vou dizer de novo, porque é a minha obrigação. O que eu tirar, eu não devolvo.', 'Não tem volta. Nem por dinheiro, nem por arrependimento. Tem certeza?'],
  troca3: ['Acabou. Não olhe para o balde.', 'O novo é melhor em tudo. Menos em uma coisa, e essa você vai descobrir sozinho.'],
  servico: {
    sucata: { txt: 'Pedir um serviço que se faça sentado', desc: 'Separar sucata numa bacia, até a tarde cair. Treze cunhas.', fim: [['Parafuso com parafuso, lata com lata. Boa mão.', 'Toma, treze. Amanhã tem mais bacia.'], ['Outra bacia inteira? Toma. E vai comer alguma coisa.']] },
    cumbuca: { txt: 'Ajudar na cozinha, sentado', desc: 'Descascar raiz até a panela encher. Treze cunhas.', fim: [['Casca fininha. Alguém te ensinou direito.', 'Treze cunhas, e a raspa do tacho é sua.'], ['Você descasca mais do que eu cozinho. Toma.']] },
    fogo: { noite: true, txt: 'Vigiar o fogo por um pagamento', desc: 'Ficar acordado perto da brasa enquanto os outros dormem. Treze cunhas.', fim: [['Não apagou nenhuma vez. Toma as treze.', 'Da última vez o vigia dormiu e a gente acordou no frio.'], ['De novo inteiro, esse fogo. Você leva jeito.']] } },
};

// ---------- os cinco moradores ----------
// oi: a primeira conversa e as de depois; viu: a primeira vez que reparam no que você perdeu (o resto só quem também perdeu escuta)
const tambem = v => !!v;
export const GENTE_M = {
  // Ponto Final: perna de sucata
  custodia: {
    oi: [['Esse barulho sou eu. Clec, clec. Pode olhar, todo mundo olha.', 'Custódia. Carreguei fardo por dezoito anos com duas pernas, e faz seis que carrego com uma e meia.'], ['Clec. Hoje está seco, ela range menos.'], ['Quando eu paro de fazer barulho, o povo estranha. Acha que eu morri.'], ['Trouxe óleo? Não? Todo mundo pergunta da perna, ninguém traz óleo.']],
    viu: { perna: ['Ah. Você também.', 'Não vou dizer que melhora. Vou dizer que acostuma, e que o chão é mais duro do que parece.', 'O Mestre Ruço faz uma igual à minha. Se faltar cunha, pede fiado e anda rápido. Quando puder andar.'], braco: ['Braço, é? O meu irmão perdeu um. Aprendeu a amarrar saco com os dentes.', 'Você vai derrubar muita coisa esta semana. Deixa cair.'], dois: ['Um de cada! Você não faz nada pela metade.', 'Ou faz. Desculpa. Eu rio disso desde que aconteceu comigo. Ajuda.'] },
    perguntas: [
      { txt: 'Como foi que aconteceu?', diz: ['Fardo de sal. Duzentos quilos. A corda estava gasta e eu sabia.', 'O dono do fardo perguntou se o sal tinha molhado.'] },
      { txt: 'Dói?', diz: ['A de ferro, não. Dói a que não está aqui. De noite ela coça, e eu coço o ar.'] },
      { txt: 'Como se aguenta os primeiros dias?', se: tambem, diz: ['Dorme com a muleta amarrada no pulso. Se ela rolar, você não precisa se arrastar atrás.', 'E separa sucata com o Seu Lauro. É sentado, ele paga no dia e não pergunta nada.'] },
      { txt: 'Dá para correr com isso?', diz: v => v === 'perna' || v === 'dois' ? ['Com a de pau, não a fundo. Com a de sucata, dá, e a cidade inteira te ouve chegar.', 'Ladrão nunca me pegou de surpresa. Eu também nunca peguei ninguém.'] : ['Dá. Ninguém diz que é bonito.'] }],
    da: { txt: 'Tem alguma coisa que ajude?', itens: [['oleo', 1], ['trapos', 2]], diz: ['Toma. Óleo e pano. Foi o que me deram quando foi a minha vez.', 'Um dia você passa para outro. É assim que se paga.'] } },
  // Posto da Guilda: perna de pau, e anda mais que todo mundo
  legua: {
    oi: [['Meia-Légua, carteiro da Guilda. O apelido é velho. A perna é que é nova.', 'Essa aqui eu mesmo torneei. É a quarta. As outras três, o cupim comeu.'], ['Toc, toc. Quem é? Sou eu. Essa piada eu faço em toda porta.'], ['Uma carta de trezentos dias atrás. A pessoa mudou, a casa caiu. Eu entrego assim mesmo.'], ['Madeira do Verde é a melhor. Molhada, incha e aperta no lugar certo.']],
    viu: { perna: ['Opa. Opa, opa. Senta. Não, você já está sentado. Desculpa.', 'Escuta quem sabe: dois galhos secos e um trapo. O trapo vai em cima, no sovaco, senão em um dia você não mexe o ombro.', 'Depois, uma bancada e quatro lenhas. Madeira não pede óleo, não pede licença e não enferruja.'], braco: ['Braço. Rapaz. Carta eu entrego sem perna, mas sem braço eu não bato na porta.', 'Um gancho resolve mais do que parece. Abre garrafa, inclusive.'], dois: ['Você me ganhou. E olha que eu ganho de todo mundo nessa conversa.'] },
    perguntas: [
      { txt: 'O que houve com a perna?', diz: ['Escorpião-rei. Pequenininho. Eu estava olhando a paisagem.', 'A moral é não olhar a paisagem. Mas eu olho. Não aprendi nada.'] },
      { txt: 'Por que não compra uma de ferro?', diz: ['Já me ofereceram. Aí eu teria uma perna que vale mais do que eu, no meio da estrada.', 'De pau ninguém rouba. Uma vez roubaram, devolveram no dia seguinte.'] },
      { txt: 'Dá para viver disso, na estrada?', se: tambem, diz: ['Dá. Eu faço quatro postos por semana.', 'Só muda uma coisa: você passa a escolher onde pisa. Devia ser assim para todo mundo.'] }],
    da: { txt: 'Me ensina a fazer uma muleta?', itens: [['lenha', 2], ['trapos', 1]], diz: ['Melhor: leva a madeira. Dois galhos retos e um pano limpo. Mais ou menos limpo.', 'O galho maior embaixo, o menor atravessado. O resto é xingar.'] } },
  // Forja dos Trilhos, nas Cinzas: braço de oficina
  zulmira: {
    oi: [['Não aperta essa mão. A outra. Essa aqui já quebrou três dedos de gente educada.', 'Zulmira. Bato malho para o Tenaz. Ele fez o braço, eu faço o resto.'], ['Ferro com ferro não cansa. Quem cansa é o ombro.'], ['Os de farda vieram perguntar quanto custa um desses. Eu disse: um braço.'], ['Escuta o estalo. Está vendo? Não, escuta. Isso é mola boa.']],
    viu: { braco: ['Qual foi, o da arma? ...Aprende com o outro. Em uns dias ele para de ser burro.', 'Arco, esquece até pôr um de verdade. Gancho não solta corda. Eu tentei e quase perdi o nariz.'], perna: ['Perna eu não sei consertar. Mas sei ficar em pé com um lado pesando mais que o outro.', 'Pisa primeiro com o que é seu. Depois com o que é dele.'], dois: ['Meia pessoa, meia bigorna. Igual a mim, só que ao contrário.'] },
    perguntas: [
      { txt: 'Como perdeu o braço?', diz: ['Malho de queda. Eu puxei o ferro, não puxei a mão.', 'O Tenaz não dormiu por duas noites. Na terceira ele apareceu com esse aqui embrulhado num avental. Não falou nada. Nem eu.'] },
      { txt: 'É melhor que o de carne?', diz: v => v ? ['Bate mais. Segura mais. Não cansa.', 'E não sente se a água está quente ou fria. Você vai entender. Ou já entendeu.'] : ['Bate mais, segura mais, não cansa. E não sente se a água está quente ou fria.', 'Fica com o seu.'] },
      { txt: 'Chuva estraga?', diz: ['Chuva do Verde come mola. Óleo antes, óleo depois. E passa longe do ímã do Ferro-velho: eu fiquei uma tarde grudada naquilo.'] }],
    da: { txt: 'Sobrou alguma peça na oficina?', itens: [['kitReparo', 1], ['oleo', 1]], diz: ['Kit de reparo e uma lata. Diz que caiu do comboio.', 'Não é pena. É que eu sei quanto custa.'] } },
  // Arca: trocou um braço bom, porque quis
  heloisa: {
    oi: [['Bonito, não é? Todo mundo fica olhando a luzinha.', 'Heloísa. Foi presente de aniversário. Meu. Para mim.'], ['Está na moda. No ano que vem vão inventar outra coisa, e eu já dei o braço.'], ['Ele não treme. Nunca. Nem quando eu tremo.'], ['A Alva avisa duas vezes que não tem volta. Eu ouvi as duas. Eu estava escolhendo a cor.']],
    viu: { braco: ['Você... não escolheu, não é? Foi lá fora.', 'Eu paguei por isso. Que coisa horrível de dizer para você.'], perna: ['Sente aqui. Ninguém vai reclamar, eu digo que você está comigo.', 'A Alva faz a perna também. Não faz barulho nenhum. Às vezes eu queria que o meu fizesse.'], dois: ['Aqui dentro isso seria elegante. Lá fora foi... foi o quê? Não, não conte.'] },
    perguntas: [
      { txt: 'O seu braço estava bom?', diz: ['Estava ótimo. Tinha uma pinta aqui, perto do cotovelo.', 'Eu perguntei o que fizeram com ele. Trocaram de assunto com muita educação.'] },
      { txt: 'Você trocaria de novo?', diz: ['Pergunte de manhã e eu digo que sim. De noite, pergunte outra coisa.'] },
      { txt: 'Vale o preço?', se: tambem, diz: ['Para quem perdeu, vale. Ele devolve tudo e ainda dá troco.', 'Para quem tinha, eu não sei. Ninguém aqui fala disso. Você é a primeira pessoa que pergunta sem olhar para a luz.'] }] },
  // Porto Seco: Escamado, braço de gancho, desmancha navio
  issk: {
    oi: [['Gancho. Não é apelido, é descrição. O nome é Issk, mas ninguém usa.', 'Casco de navio fecha sem avisar. Este aqui avisou. Eu é que não ouvi.'], ['Segura a lata para mim? Brincadeira. Eu furo ela.'], ['Cauda volta. Eu já perdi a ponta duas vezes. Esperei o braço um ano inteiro, por via das dúvidas.'], ['Onde o casco range, a chapa está solta. Onde não range, sai de baixo.']],
    viu: { braco: ['Ssss. Mostra. Foi limpo. O meu não foi.', 'Gancho custa vinte e cinco cunhas e um dia de raiva. Com ele você segura faca, balde e parede.', 'Eu sei que você está procurando a mão para coçar o outro braço. Encosta na quina. Isso. De nada.'], perna: ['Perna. Aqui no porto quem perde perna vira vigia: senta alto e grita.', 'O pagamento é ruim, mas ninguém cai de onde já está sentado.'], dois: ['Você vai dar um bom navio. Metade já é ferro.'] },
    perguntas: [
      { txt: 'Como se vive com um gancho?', diz: ['Devagar na primeira semana. Depois as coisas aprendem a ficar paradas.', 'Arma de duas mãos, não. Arco, não. Bater na mesa para pedir silêncio, muito bem.'] },
      { txt: 'Nunca quis um braço de verdade?', diz: ['Juntei para um de sucata. Aí o telhado da vizinha caiu.', 'O gancho ajudou a levantar. Ficou por isso mesmo.'] },
      { txt: 'O outro braço aprende?', se: v => v === 'braco' || v === 'dois', diz: ['Aprende. Uma semana errando, e um dia você nota que já fez.', 'Briga com ele, se quer que ele aprenda rápido. Foi como o meu aprendeu.'] }],
    da: { txt: 'Tem um gancho sobrando?', itens: [['couro', 1], ['lenha', 4], ['trapos', 1]], diz: ['Gancho, não. Mas tem o copo de couro do meu antigo, a haste e o pano. Numa bancada, isso vira um braço.', 'A parte de aprender eu não consigo te dar.'] } },
};
