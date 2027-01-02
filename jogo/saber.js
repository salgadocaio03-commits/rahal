// Rahal: o jogo se explica (02/01/2027, pedido do Caio; plano em docs/design/2027-01-02-mais-intuitivo.md).
// 1) "Como funciona", no menu de pausa: o que dá para fazer, como começa e onde. 2) a linha "para que serve" de cada item.
// 3) o que fazer quando faltam cunhas. 4) quem anda com você e quem vende ensinam, uma vez cada coisa.
// 5) a ajuda da primeira vez, que se desliga nas Opções (OPC.ajuda).
// Regras: nada aqui vira tarefa, lista para cumprir ou marca no mapa. Mistério do mundo e marco do Treino não aprendido ficam de fora.
// ASSUNTO NOVO: uma linha em TEMAS. Os botões entram como {nome}, de TECLA. O que já foi dito fica em G.ens (ens_, dica_), no save.
import { E, A, AP , letra } from './entrada.js?v=96';
import { ICONE, ITENS } from './itens.js?v=96';
import { onde, poeConhece } from './guia.js?v=96';

const TECLA = { golpe: ['J', 'A'], forte: ['K', 'X'], bloqueia: ['L', 'RB'], mira: ['Q', 'R3'], troca: ['F', 'L3'], quem: ['C', 'L3'], rola: ['Espaço', 'B'], corre: ['Shift', 'segurar B'], agacha: ['C', 'LB'], usar: ['E', 'Y'], menu: ['Tab', 'Select'], usaItem: ['U', 'X'], larga: ['G', 'Y'],
  ordens: ['O', 'segurar Select'], construir: ['B', 'segurar Select'], mapa: ['M', 'RT'], pausa: ['Esc', 'Start'], marca: ['Enter', 'A'], zoom: ['Z', 'LT'] };
const bot = (t, p) => `<b class="botao${E.usaPad && p.length < 3 ? ' pad' : ''}">${letra(E.usaPad ? p : t, E.usaPad)}</b>`;
export const comTecla = txt => txt.replace(/\{(\w+)\}/g, (_, k) => bot(...TECLA[k]));

// ---------- 1. como funciona ----------
export const ABAS = ['Corpo', 'Luta', 'Gente', 'Dinheiro', 'Mundo'];
// a: aba; n: nome; i: ícone (item); q: o que é; c: como começa; o: onde
export const TEMAS = [
  { a: 0, n: 'Ferida e sangue', i: 'trapos', q: 'Golpe abre corte, e corte aberto sangra até você cair. Cada parte do corpo se machuca sozinha: perna ferida manca, braço ferido bate menos.', c: ['Abra a mochila com {menu}, ponha o cursor nos Trapos e use com {usaItem}. O sangue para.', 'Osso doendo, na perna ou no braço: uma Tala faz sarar bem mais rápido.', 'Ferida grave não fecha sozinha: agulha e linha, ou quem entende do assunto.'], o: 'Trapos e talas há em quase toda loja. A benzedeira cura na rua do Ponto Final.' },
  { a: 0, n: 'Fome, sede e sono', i: 'cantil', q: 'O corpo avisa quando falta alguma coisa: a barriga ronca, a boca seca, o olho pesa. Ignorar por muito tempo derruba.', c: ['Água: beba em poço, torneira ou lago com {usar}. Com um cantil, você enche e leva.', 'Comida: use da mochila com {usaItem}. Carne crua, só depois do fogo.', 'Sono: uma cama é melhor que a areia. Quem dorme ao relento pode acordar roubado.'], o: 'Há poço no caminho de toda estrada. Um Casco troca comida por óleo e água por sombra.' },
  { a: 0, n: 'Sol e frio', i: 'turbante', q: 'Do meio da manhã ao meio da tarde o sol seca a boca e queima a pele. De noite, o frio cansa.', c: ['Cubra a cabeça e vista roupa clara. A ficha de cada peça diz se ela protege.', 'Calce alguma coisa: a areia quente machuca o pé descalço.', 'No frio, chegue perto de um fogo ou vista roupa grossa.'], o: 'A Dona Íris, no Ponto Final, tem roupa para os dois.' },
  { a: 0, n: 'Quando você cai', i: 'tala', q: 'Cair não acaba o jogo. O que acontece depois depende de quem derrubou: bandido rouba, as Correntes prendem, bicho larga onde caiu.', c: ['Preso, olhe em volta da jaula: há mais de um jeito de sair.', 'As suas coisas ficam num baú por perto.', 'Ferida muito feia deixa marca no corpo.'] },
  { a: 0, n: 'Braço e perna', i: 'bracoCasco', q: 'Cair de novo com o braço ou a perna já em mau estado pode deixar o membro por um fio. Ainda dá tempo de salvar.', c: ['Por um fio: procure quem cura antes de dois dias.', 'Perdeu a perna: no menu Construir ({construir}) dá para fazer uma muleta ali mesmo.', 'Uma peça no lugar vai do pau ao ferro fino, e quem põe aceita fiado.'], o: 'A Odete no Posto da Guilda, o Mestre Ruço na Ferrugem, o Ferreiro Bento no Ponto Final. Dá para desligar isso nas Opções.' },
  { a: 0, n: 'Ficar melhor nas coisas', i: 'martelo', q: 'Ninguém escolhe nada num menu: o corpo aprende fazendo. Quem bate aprende a bater, quem carrega peso fica forte, quem vende aprende a vender.', c: ['Faça. A aba Treino, no menu {menu}, mostra como vai cada coisa e o que faz cada uma subir.', 'De tempos em tempos o corpo aprende um jeito novo, sem avisar antes qual.', 'Quem anda com você também aprende.'] },

  { a: 1, n: 'Bater e se defender', i: 'espada', q: 'Todo golpe gasta fôlego, e sem fôlego ninguém se defende. Ganha quem espera a hora.', c: ['Golpe rápido com {golpe}; golpe forte com {forte}, segurando para carregar.', 'Bloqueie com {bloqueia}. Levantar a guarda bem na hora da pancada apara, e o inimigo fica aberto.', 'Role com {rola} para sair do caminho.', 'Trave a mira em alguém com {mira}.'] },
  { a: 1, n: 'Duas armas', i: 'escudo', q: 'Você leva uma arma na mão e outra nas costas. Um escudo vai no lugar da segunda e fica no braço.', c: ['No menu {menu}, aba Inventário, ponha a arma no lugar Segunda arma.', 'Troque de uma para a outra com {troca}, até no meio da briga.'] },
  { a: 1, n: 'Lutar de longe', i: 'arco', q: 'Arco, besta, facas e funda acertam quem ainda não chegou. De perto, atrapalham.', c: ['Segure {golpe} para puxar a corda e solte para atirar. Corda puxada até o fim vale muito mais.', 'Com a corda puxada, {usar} troca a flecha.', 'Flecha que erra fica no chão: vá buscar.'], o: 'O Ferreiro Bento e a Armaria da Ferrugem vendem arco e flecha. O Mestre Ruço faz flechas com ferro.' },
  { a: 1, n: 'Chegar sem ser visto', i: 'faca', q: 'Agachado, sem luz e por trás, ninguém percebe. Golpe em quem não viu você vale muito mais.', c: ['Agache com {agacha}. De noite, apague o lampião.', 'Ande devagar: correr faz barulho.', 'De madrugada, muito bandido dorme.'] },
  { a: 1, n: 'Fugir', i: 'botas', q: 'Correr é uma escolha boa. Quem persegue cansa e larga, e bicho não sai muito do lugar dele.', c: ['Corra com {corre} para longe, sem parar. Quem anda com você percebe e corre junto.', 'Peso demais atrasa: dá para largar coisa no chão pela mochila, com {larga}.'] },
  { a: 1, n: 'Arma cega e arma melhor', i: 'ferro', q: 'Lâmina gasta com o uso e passa a cortar menos. E uma arma comum pode virar coisa fina.', c: ['Afiar: com o Ferreiro Bento, ou numa bancada sua.', 'Melhorar: leve ferro e cunhas ao Mestre Ruço, com a arma na mão. Para a melhor de todas ele pede cobre também.', 'Aço vira arma melhor na Forja dos Trilhos.'], o: 'O Bento fica no Ponto Final, o Ruço no Posto da Ferrugem, e a Forja nas Cinzas.' },
  { a: 1, n: 'Banho de forja', i: 'enxofre', q: 'Arma quente esfriada num banho guarda o que havia nele: fogo, gelo, raio, veneno e outras coisas. Cada arma guarda um só.', c: ['Junte a coisa rara. Na mochila, a ficha dela diz qual ferreiro sabe usar.', 'Vá com a arma na mão e fale com ele.', 'O que um ferreiro já explicou aparece em Como construir, na aba Têmpera.'], o: 'O Ferreiro Bento, no Ponto Final, e o Mestre Tenaz, na Forja dos Trilhos.' },
  { a: 1, n: 'Peça encaixada', i: 'denteGrande', q: 'Dente de bicho grande, chapa de Casco, vidro de raio e ferro do céu podem ir presos na arma. Cada um muda uma coisa.', c: ['Leve a peça e a arma na mão para quem entende.'], o: 'O Ferreiro Bento, no Ponto Final.' },
  { a: 1, n: 'Duelo', i: 'sabre', q: 'Há gente que só luta um contra um, e com palavra: ninguém mais entra, ninguém morre. Quem vence leva alguma coisa do outro.', c: ['Fale com a pessoa e aceite. Perder não custa a vida, só o orgulho.'], o: 'São poucos, longe uns dos outros. Nos bares contam deles.' },

  { a: 2, n: 'Quem anda com você', i: 'mochLona', q: 'Gente livre escolhe com quem anda. Quem vai com você luta, carrega peso, sente fome e tem opinião sobre o que você faz.', c: ['Dê ordens com {ordens}: ficar na frente, longe, esperar, andar junto.', 'No menu {menu}, {quem} passa para a mochila e o corpo deles. Dê comida, roupa e arma.', 'Cara fechada tem motivo. Fale com a pessoa e pergunte.'], o: 'Há gente presa em jaula pelo deserto que não fez nada.' },
  { a: 2, n: 'Contratar alguém', i: 'lanca', q: 'Por umas cunhas, um braço armado briga do seu lado por três dias.', c: ['Fale com a pessoa e acerte o preço. Um contrato por vez.', 'As ordens são as mesmas: {ordens}.'], o: 'No bar A Última Gota, no Ponto Final. Terras distantes têm os delas.' },
  { a: 2, n: 'Escolta na estrada', i: 'chapeu', q: 'A Guilda aluga dois guardas que levam você até um lugar que já conhece.', c: ['Peça e pague pela distância.', 'Eles não entram em briga que você começou, nem viajam com contrabando.'], o: 'Com a Odete, no Posto da Guilda.' },
  { a: 2, n: 'Bicho de carga', i: 'forragem', q: 'Leva o que não cabe em você. Come forragem, bebe água e não briga.', c: ['Compre e ele segue você.', 'Fale com ele para abrir a carga.', 'Com um barril cheio na carga, o grupo todo bebe no caminho.'], o: 'Com a Odete, no Posto da Guilda. Cada terra distante tem um bicho seu.' },
  { a: 2, n: 'Prender alguém', i: 'algemas', q: 'Quem cai quase nunca morre: apaga, e acorda depois. Enquanto está no chão, dá para prender.', c: ['Chegue em quem caiu e reviste. Depois, {usar} de novo mostra o resto: nas costas, prender, enfaixar.', 'Para prender servem algemas, amarras ou dois trapos. Trapo e corda cedem com o tempo.', 'Preso, a pessoa anda atrás de você. Entregue aos guardas, solte, ou feche numa gaiola da sua base.'], o: 'Algemas: Armaria da Ferrugem. Amarras: Seu Lauro e Armazém da Guilda.' },
  { a: 2, n: 'Procurados', i: 'prova', q: 'Cartazes pagam por cabeça. Alguns querem a pessoa viva.', c: ['Leia o cartaz: ele diz por onde a pessoa anda e quanto pagam.', 'Derrube, ponha nas costas ou prenda, e leve até os guardas.', 'Com alguém nas costas não se corre nem se briga. Uma hora a pessoa acorda.'], o: 'O mural do Posto da Ferrugem e o Quadro do Ponto Final.' },
  { a: 2, n: 'Entrar num grupo', i: 'fardaF', q: 'A Ferrugem, o Império, a Guilda, o bando do Covil e os Filhos do Sal chamam quem eles respeitam. Um por vez.', c: ['Ajude a gente deles: serviço, contrato, comércio, briga com o inimigo deles.', 'Com fama boa, quem fala por eles passa a oferecer uma proposta.', 'Dentro, peça serviço e suba de posto. Sair pode; trair custa.'], o: 'Mestre Ruço, o Cobrador do Dízimo, a Odete, a Lua e a Osha, das Fendas. A aba Mundo, no menu, mostra como cada grupo vê você.' },
  { a: 2, n: 'Mudar a cara', i: 'veuB', q: 'Cabelo, barba, tatuagem e cor se trocam na cadeira de um barbeiro.', c: ['Sente, escolha e pague.'], o: 'Seu Navalha no Ponto Final, a Nica na Vila na Pedra, o Osk na rua de zinco, do lado de fora da Arca.' },

  { a: 3, n: 'Comprar e vender', i: 'cunha', q: 'A mesma coisa vale pouco onde sobra e muito onde falta. Toda loja tem um caixa contado: quando acaba, volta aos poucos.', c: ['No balcão, a ficha do item diz se ali sobra ou falta.', 'Vender muito de uma coisa só derruba o preço por uns dias.', 'Leve sal, madeira e cobre para longe de onde saíram.'] },
  { a: 3, n: 'Serviços', i: 'mapaRabisco', q: 'Papel pregado na parede: levar mercadoria ou limpar a estrada, com o pagamento combinado.', c: ['Leia e pegue até dois por vez. Ficam anotados no Diário.'], o: 'No mural do Posto da Ferrugem. Todo dia pregam outros.' },
  { a: 3, n: 'Minério', i: 'picareta', q: 'Ferro, cobre e sal saem da pedra e sempre têm comprador.', c: ['Com uma picareta na mochila, chegue no veio e use {usar}.', 'O barulho vai longe, e pedra pesa. Veio esgotado volta com o tempo.'], o: 'A picareta: Seu Lauro ou Armaria da Ferrugem. Um mapa de garimpeiro mostra veios novos.' },
  { a: 3, n: 'Couro e carne', i: 'couro', q: 'Bicho dá carne e couro, e o que vem dos grandes vale caro.', c: ['Derrube, chegue perto e use {usar}.', 'Hiena anda em bando. Os grandes têm um lado mole.', 'Carne crua estraga no Vazio e vira a barriga: asse.'], o: 'A Dona Íris e o Ferreiro Bento compram couro.' },
  { a: 3, n: 'Caravana sua', i: 'barril', q: 'Um bicho, alguém para conduzir e a sua mercadoria, andando de verdade pela estrada e voltando com cunhas.', c: ['Pague para montar, encha a carga e escolha o destino. Ela só vai por estrada que você conhece.', 'Escolta custa, e assalto existe.', 'Fale com quem conduz para receber.'], o: 'Com a Odete, no Posto da Guilda, e com quem vende nas outras praças.' },
  { a: 3, n: 'Banca sua', i: 'lona', q: 'Você deixa a mercadoria e o preço fica por conta da rua. Depois passa para recolher.', c: ['Alugue por uns dias e arrume o que vai à venda.'], o: 'O Seu Lauro aluga uma no Ponto Final. Na sua base dá para erguer outra.' },
  { a: 3, n: 'Guardar e pegar emprestado', i: 'cunha', q: 'Quem cai pode perder o que leva no bolso. Dinheiro guardado não cai.', c: ['No cofre da Guilda, guarde e tire quando quiser.', 'Dá também para pôr cunhas na caravana de outro e dividir o lucro.', 'Emprestado, há quem dê. E há quem venha cobrar.'], o: 'O cofre e as caravanas: a Odete. O empréstimo: a Lua, no bar do Ponto Final.' },
  { a: 3, n: 'Contrabando', i: 'erva', q: 'Algumas coisas são proibidas, e por isso valem mais. Quem é da lei toma.', c: ['A ficha do item diz quando é contrabando.', 'Venda só para quem vive fora da lei.', 'Cuidado com o Cobrador da Arca: ele abre mochila.'], o: 'A Lua, a Armaria da Ferrugem, o Zinco e o Parafuso compram.' },

  { a: 4, n: 'O mapa', i: 'luneta', q: 'O mapa só mostra o que você já viu. O resto se descobre andando, comprando papel ou perguntando.', c: ['Abra com {mapa}. Ali, {marca} risca uma marca sua: um X, água, perigo ou baú.', 'Mapas comprados se leem na mochila, com {usaItem}.', 'Uma luneta, parada num lugar aberto, enche o papel de longe.', 'A Tonha, no bar, vende boato que presta.'] },
  { a: 4, n: 'Tempestade de areia', i: 'oculos', q: 'O céu muda de cor antes. Dentro dela não se vê nada, e a areia machuca.', c: ['Procure uma casa, uma rocha grande, uma tenda, e espere passar.', 'Óculos e pano no rosto ajudam.', 'Depois do vento, a areia mostra coisas que estavam enterradas.'] },
  { a: 4, n: 'O grande deserto', i: 'tendaLevar', q: 'Entre uma terra e outra há dias de areia sem nada. Lá a sede corre, e o papel do mapa fica em branco.', c: ['Leve um barril num bicho de carga, e comida seca ou salgada: a fresca estraga.', 'Areia mais clara é fofa e prende o pé. Dê a volta.', 'Arme a tenda nas horas de sol.', 'Compre o mapa da estrada antes: ele diz quanto falta de água a água.'] },
  { a: 4, n: 'Fogo e cozinha', i: 'pederneira', q: 'O fogo esquenta, clareia e assa. Toda fogueira acesa serve, até a dos outros.', c: ['Chegue na fogueira com carne crua e use {usar}.', 'Para fazer a sua: três lenhas e uma pederneira, no menu Construir ({construir}).', 'Com quem anda com você, sentar perto do fogo de noite rende história.'], o: 'Há fogo aceso nas cidades e perto dos poços.' },
  { a: 4, n: 'Um lugar seu', i: 'chave', ic: 'martelo', q: 'Um pedaço de chão vira seu com uma estaca. Dali nascem casa, baú, horta, oficina, muro e gaiola.', c: ['Martelo, duas lenhas e um trapo: abra Construir com {construir} e finque a Estaca da base.', 'Dentro do terreno, {construir} abre as obras.', 'O menu de pausa tem Como construir, com o que cada coisa pede.'], o: 'Quem prefere teto pronto: a Tonha aluga a casa da porta azul, no Ponto Final.' },
  { a: 4, n: 'Plantar', i: 'semAlgodao', q: 'Horta dá legume, e com semente dá algodão, remédio ou cacto. Tamareira demora, mas é para sempre.', c: ['Erga uma horta na sua base e regue.', 'Com semente na mochila, abra a horta com {usar} e escolha o que plantar. Dona Celeste e Seu Lauro vendem algumas.', 'Quem você contrata rega quando você está longe.'] },
  { a: 4, n: 'Pescar', i: 'peixe', q: 'Onde há água parada e funda há peixe, e metade do deserto nunca viu um.', c: ['Precisa de uma lança.', 'Chegue na beira e use {usar}. Mexer demais espanta: volte amanhã.'], o: 'No lago do Verde.' },
  { a: 4, n: 'Cavar e enterrar', i: 'pa', q: 'O deserto guarda coisa dos outros, e pode guardar a sua.', c: ['Com a pá na mão, agache num chão mole e use {usar}.', 'O buraco vira um esconderijo: ponha o que quiser, alise a areia e lembre onde foi.'], o: 'O Seu Lauro vende pá.' },
  { a: 4, n: 'Pegar o que não é seu', i: 'gazuas', q: 'De noite, os caixotes atrás das lojas ficam sozinhos. Nem sempre os guardas.', c: ['Agache, sem lampião, longe de quem olha, e use {usar}.', 'Gazuas abrem caixote e cadeado mais depressa e sem barulho.', 'Pego, você paga multa e a fama cai.'], o: 'A Lua e o Zinco vendem gazuas.' },
  { a: 4, n: 'Jogar sem perder nada', i: 'fardo', q: 'O jogo se guarda sozinho de cinco em cinco minutos, ao dormir e quando você sai. Os três espaços são seus: só mudam quando você salva, ou quando dorme depois de ter salvado.', c: ['No menu inicial, Continuar abre o mais novo. Em Carregar jogo, o que se guardou sozinho aparece como Salvo sozinho.', 'Salve no menu de pausa ({pausa}) antes de uma coisa arriscada.', 'Levar jogo salvo dá um texto para guardar em outro lugar. Trazer põe de volta.'] },
  { a: 4, n: 'Encerrar a história', i: 'botas', q: 'Ninguém manda você terminar. Quando achar que esta vida já deu o que tinha de dar, o jogo conta como ela foi.', c: ['Na pausa ({pausa}), Voltar ao início, Encerrar a minha história.', 'Depois dá para continuar vivendo, ou começar outra pessoa.', 'As histórias encerradas ficam no menu inicial.'] },
];

// ---------- 2. para que serve (a linha da mochila). Receitas, obras, banhos e encaixes saem sozinhos das tabelas deles ----------
export const SERVE = {
  ferro: 'O Mestre Ruço melhora armas e faz flechas com isto', cobre: 'Com ele o Mestre Ruço faz uma arma boa virar rara', aco: 'A Forja dos Trilhos melhora a arma da mão com isto', ferroCeu: 'O Ferreiro Bento faz três armas únicas com isto',
  couro: 'Num curtume, na sua base, vira couro curtido', couroBom: 'Mercadoria: a Dona Íris paga bem', placaCouraca: 'Mercadoria cara: ofereça a um ferreiro', chapaCasco: 'Mercadoria: ferreiros compram', sal: 'Salga carne na base, e vale mais longe da Salina',
  algemas: 'Servem para prender quem você derrubou: chegue em quem está no chão', amarras: 'Servem para prender quem você derrubou: chegue em quem está no chão', gazuas: 'Com elas na mochila, caixote e cadeado abrem em silêncio', cordaGancho: 'Use na falha de um muro ou numa beirada alta',
  pederneira: 'Com três lenhas, acende uma fogueira', picareta: 'Quebra veio de minério, laje de sal e cadeado', pa: 'Com ela na mão, agache num chão mole para cavar', agulhaLinha: 'Fecha uma ferida grave', tala: 'Use com a perna ou o braço machucado',
  cantil: 'Enche em poço, torneira, lago ou aguada', odre: 'Enche em poço, torneira, lago ou aguada', barril: 'Na carga de um bicho, o grupo todo bebe dele', lampiao: 'Acende e apaga com o botão de usar. Na mina, gasta óleo', forragem: 'Comida do bicho de carga: ele come da própria carga',
  kitReparo: 'Conserta Casco e ajuda a encaixar braço e perna', dardo: 'Vai na zarabatana', facaArr: 'Vai no cinto de facas', flecha: 'Vai em arco e besta', flechaFerro: 'Vai em arco e besta', flechaFogo: 'Vai em arco e besta', tintaAzul: 'A Dona Íris tinge uma roupa com isto', muda: 'Plante perto da sua estaca',
  raizFunda: 'O Mestre Cumbuca, em Beira-Funda, mistura isto com outra planta', fardo: 'É da Guilda: devolver à Odete também é um caminho', perfume: 'Mercadoria', bronze: 'Mercadoria', pluma: 'Mercadoria', arame: 'Dizem que abre cadeado', escudo: 'Vai no lugar da segunda arma e fica no braço', boleadeira: 'Atire nas pernas de quem corre',
  carneCrua: 'Asse numa fogueira antes de comer', carneBicho: 'Asse numa fogueira antes de comer', peixe: 'Asse numa fogueira antes de comer', semAlgodao: 'Plante numa horta da base', semErva: 'Plante numa horta da base', semCacto: 'Plante numa horta da base', semTamara: 'Plante no terreno da base', algodao: 'Num tear, na base, vira trapo, pano ou lona',
  crinaAvo: 'Troféu: numa parede de troféus, na sua casa, fica à vista', peleNevoa: 'Troféu: numa parede de troféus, na sua casa, fica à vista', presaCinzento: 'Troféu: numa parede de troféus, na sua casa, fica à vista', ossoLongo: 'Vira muleta, no menu Construir',
  acoAzul: 'Mercadoria: vale mais longe das Cinzas', acoFrio: 'Mercadoria: vale mais longe das Cinzas', chapaNavio: 'Mercadoria: vale mais longe da Baía', lenteRaio: 'Mercadoria: vale mais longe da Tempestade', pano: 'Mercadoria', embrulho: 'Só quem vive fora da lei compra', rojao: 'Aceso, espanta bicho', chaAcordar: 'Tira o sono por umas horas',
  luneta: 'Use parado num lugar aberto: o mapa aprende o que você vê', mascara: 'Com ela, ninguém sabe quem você é', fardaF: 'Com ela, os soldados do Forte estranham menos', roupaCriado: 'Na Arca, passa despercebida',
};

// ---------- 4. quem vende conta o que sabe fazer, na primeira conversa ----------
export const OFICIO = {
  'Zuleica': 'Compro sucata, qualquer uma. E se vier com sede, tem água aí na frente.', 'Dona Celeste': 'Se trouxer carne crua, eu asso. Uma cunha cada.',
  'Mestre Ruço': 'Traz ferro e a arma na mão que eu deixo ela melhor. Com ferro também faço flecha.', 'Ferreiro Bento': 'Afio lâmina cega. E se aparecer com coisa esquisita, enxofre, vidro, dente de bicho grande, me mostra. Ferro bebe de tudo.',
  'Seu Lauro': 'Tenho martelo para quem quer casa e uma banca para quem quer vender na rua. É só pedir.', 'Dona Íris': 'Também remendo. Roupa gasta protege menos, sabia? E compro couro.',
  'Tonha': 'Quem senta aqui conta coisa. Por umas cunhas, eu conto a que presta. E tem uma casa para alugar.', 'Odete da Guilda': 'Aqui a gente guarda cunha, vende bicho, aluga guarda e monta caravana. Pergunta, que não cobro para responder.',
  'Mestre Tenaz': 'Fala alto! Traz aço e a arma na mão. E lama, flor, concha, pluma, essas coisas que ninguém sabe para que servem: eu sei.', 'Velha Joana': 'Quem vem de longe descansa aqui, filho. Depois do trilho, a água rareia.',
  'Marola': 'Navio não anda, mas ainda dá ferro. Chapa, bronze, luneta: se saiu de um casco, eu vendo.', 'Zinco': 'O que não entra pelo portão passa por mim. Papel também.', 'Parafuso': 'Braço, perna, óleo. Se range, eu tenho a peça.',
  'Doutora Alva': 'Eu troco partes. Não faça essa cara: dura mais que a original.', 'Jandira': 'Corda com gancho, para quem sobe. Casa fresca, para quem fica.',
};
// quem anda com você ensina na hora certa (uma vez cada uma)
const ENSINA = {
  apagado: { joca: 'Esse aí só apagou. Dá para amarrar. Eu sei como é.', joca2: 'Ele está só apagado. Com corda ou trapo, dá para amarrar.' },
  sangra: { joca: 'Está pingando. Enrola um trapo nisso.', joca2: 'Você está sangrando! Trapo. Na mochila. Agora.' },
  rara: { joca: 'Não vende isso ainda. Ferreiro bom sabe o que fazer com coisa rara.', joca2: 'Já carreguei uma dessas para um ferreiro. Ele pôs dentro de uma espada.' },
  peso: { joca: 'Divide esse peso. Minhas costas estão vazias.', joca2: 'Me dá metade disso! Carregar é o que eu sei fazer.' },
  cega: { joca: 'Essa lâmina já não morde. Alguém afia?', joca2: 'Essa arma está cega. O Bento afia.' },
  grave: { joca: 'Isso não fecha sozinho. Agulha, linha e dente cerrado.', joca2: 'Essa ferida aí precisa de ponto, ou da benzedeira.' },
  rico: { joca: 'Muita cunha no bolso faz barulho. Bandido tem ouvido.', joca2: 'Quanta cunha! A Odete guarda no cofre, sabia? Eu dormiria melhor.' },
  noite: { joca: 'Vai esfriar. Um fogo ajudava.', joca2: 'Com três lenhas eu já via a sua cara. E comida quente, hein?' },
};
const RARAS = ['enxofre', 'vidroRaio', 'salRosa', 'lodoAzul', 'florNoite', 'madreperola', 'areiaCanta', 'pluma', 'ovoMae', 'denteGrande', 'ferroCeu'];

// 3. o que fazer quando faltam cunhas: uma ideia de cada vez
const SEM_CUNHA = ['Sucata, sal e minério toda loja compra.', 'O mural do Posto da Ferrugem paga por serviço.', 'Venda o que não usa: a ficha diz onde falta.', 'Quem está procurado vale cunhas, entregue aos guardas.'];
let vezC = 0;
// 3. as recusas curtas ganham o que fazer. Quando o que falta é um material, diz onde se acha (guia.js)
const MATERIAL = [[/óleo/i, 'oleo'], [/lenha/i, 'lenha'], [/trapo/i, 'trapos'], [/madeira/i, 'madeira'], [/sucata/i, 'sucata'], [/\baço\b/i, 'aco'], [/cobre/i, 'cobre'], [/ferro(?! do céu)/i, 'ferro'], [/picareta/i, 'picareta'], [/gazua/i, 'gazuas'], [/algema/i, 'algemas'], [/amarra/i, 'amarras'], [/martelo/i, 'martelo'], [/lona/i, 'lona'], [/barro/i, 'barro'], [/pedras?\b/i, 'pedra']];
const FRASE = {
  'Não cabe na mochila.': 'Não cabe na mochila. Largue alguma coisa, ou passe para quem anda com você.', 'Não cabe na mochila. Abra espaço.': 'Não cabe na mochila. Largue alguma coisa, ou passe para quem anda com você.',
  'A mochila não tem lugar para mais minério.': 'A mochila não tem lugar para mais minério. Um bicho de carga leva o que não cabe.', 'Você não está com sono.': 'Você não está com sono. Volte no fim do dia, ou quando o olho pesar.',
  'Aqui dentro não dá para montar nada.': 'Aqui dentro não dá para montar nada. Saia para o céu aberto.', 'Com esse peso todo a corda não aguenta.': 'Com esse peso todo a corda não aguenta. Deixe parte da carga com alguém, ou no chão.',
  'O vendedor não tem cunhas para pagar isso hoje.': 'O caixa daqui acabou. Ele volta aos poucos: tente outra loja, ou passe em uns dias.', 'Chapa e parafuso não sentem isso.': 'Chapa e parafuso não sentem isso. Um Casco se cuida com óleo e kit de reparo.',
  'O barril está vazio.': 'O barril está vazio. Ele se enche sozinho perto de um poço ou de um lago.', 'O cantil está vazio.': 'O cantil está vazio. Encha num poço, numa torneira ou num lago.', 'Agora não dá para conversar.': 'Agora não dá para conversar. Espere a briga acabar.',
  'Ainda falta.': 'Ainda falta. Termine o serviço e volte.', 'Ainda não juntou.': 'Ainda não juntou tudo. Volte quando tiver.', 'Assim, machucado, não.': 'Assim, machucado, não. Cuide das feridas, durma, e volte.', 'Longe demais.': 'Longe demais. Chegue mais perto.', 'Vazio. Só o cheiro de graxa.': 'Vazio. Só o cheiro de graxa.',
  'Recupere o fôlego antes.': 'Recupere o fôlego antes: fique parado um instante.',
};
export function completa(txt) {
  if (txt === 'Faltam cunhas.') return motivo({ porque: txt }); if (FRASE[txt]) return FRASE[txt];
  if (/^(Faltam?|Precisa de|Sem|Você não tem|Não há) /.test(txt) && txt.length < 62) { const m = MATERIAL.find(([q]) => q.test(txt)), d = m && onde(m[1]); if (d && !/Galho/.test(txt)) return txt + ' ' + d; }
  return txt;
}
export const motivo = o => { const t = o.porque || (/cunhas?\b/.test(o.txt || '') ? 'Faltam cunhas.' : ''); return t === 'Faltam cunhas.' ? 'Faltam cunhas. ' + SEM_CUNHA[vezC++ % SEM_CUNHA.length] : t; };

export function criaSaber(C) {
  poeConhece(q => C.visto(q));
  const { G, eu, som, $ } = C;
  const css = document.createElement('style'); css.textContent = `
  #saber { position: absolute; inset: 0; display: none; align-items: center; justify-content: center; background: rgba(12,7,4,.72); z-index: 6; } #saber.on { display: flex; }
  #saber .cx { width: min(1180px, 95vw); height: min(720px, 90vh); box-sizing: border-box; padding: 20px 24px; display: flex; flex-direction: column; gap: 14px; }
  #saber .abas { display: flex; gap: 8px; align-items: center; } #saber .abas span { padding: 6px 16px; font: 700 18px Cinzel, serif; border: 3px solid #5a3e24; background: #1e130b; color: #c8b490; cursor: pointer; } #saber .abas span.sel { background: #6e4e2e; border-color: #f4c65a; color: #fff2cc; }
  #saber .abas em { margin-left: auto; font-style: normal; display: flex; gap: 6px; } #saber .meio { display: flex; gap: 24px; flex: 1; min-height: 0; } #saber .l { width: 340px; flex: none; overflow-y: auto; display: flex; flex-direction: column; gap: 6px; }
  #saber .p { display: flex; gap: 12px; align-items: center; padding: 5px 10px; border: 3px solid #5a3e24; background: #1e130b; cursor: pointer; font-size: 19px; line-height: 1.15; } #saber .p.sel { border-color: #f4c65a; background: #3a2616; color: #fff2cc; } #saber .p img { width: 36px; height: 36px; object-fit: contain; image-rendering: pixelated; }
  #saber .det { flex: 1; overflow-y: auto; font-size: 20px; line-height: 1.42; padding-right: 8px; } #saber h2 { margin: 0 0 8px; font: 700 28px Cinzel, serif; color: #f4d8a0; } #saber h3 { margin: 16px 0 6px; font: 700 19px Cinzel, serif; color: #f4c65a; } #saber p { margin: 0; } #saber ul { margin: 0; padding-left: 24px; } #saber li { margin-bottom: 7px; }
  #saber .det .botao { font-size: 16px; padding: 1px 7px; } #saber .pe { border-top: 2px solid #5a3e24; padding-top: 12px; display: flex; gap: 22px; font-size: 18px; } #saber .pe span { display: inline-flex; gap: 7px; align-items: center; cursor: pointer; }
  #ajuda { position: absolute; left: 50%; bottom: calc(7% + 84px); transform: translateX(-50%); display: none; align-items: center; gap: 9px; font-size: 21px; max-width: 86%; pointer-events: none; } #ajuda.on { display: flex; } #ajuda > span { display: inline; line-height: 1.5; } #ajuda .botao, #saber .det .botao { vertical-align: 1px; margin: 0 3px; }`;
  document.head.append(css);
  const tela = document.createElement('div'); tela.id = 'saber'; tela.innerHTML = '<div class="cx caixa"></div>';
  const faixa = document.createElement('div'); faixa.id = 'ajuda'; faixa.className = 'caixa'; $('menu').parentNode.append(faixa, tela);

  const T = { on: false, aba: 0, sel: 0, espera: 0, volta: null };
  const lista = () => TEMAS.filter(t => t.a === T.aba);
  function abre(volta) { Object.assign(T, { on: true, espera: 0.12, volta }); esconde(); tela.classList.add('on'); mostra(); document.activeElement && document.activeElement.blur && document.activeElement.blur(); }
  function fecha() { if (!T.on) return; T.on = false; tela.classList.remove('on'); som.menu(); const v = T.volta; T.volta = null; if (v) v(); }
  const detalhe = t => `<h2>${t.n}</h2><p>${comTecla(t.q)}</p><h3>Como começa</h3><ul>${t.c.map(l => `<li>${comTecla(l)}</li>`).join('')}</ul>${t.o ? `<h3>Onde</h3><p>${comTecla(t.o)}</p>` : ''}`;
  function mostra() {
    const l = lista(); T.sel = Math.max(0, Math.min(T.sel, l.length - 1));
    tela.firstChild.innerHTML = `<div class="abas">${ABAS.map((a, i) => `<span data-a="${i}" class="${i === T.aba ? 'sel' : ''}">${a}</span>`).join('')}<em>${bot('Q', 'LB')}${bot('E', 'RB')}</em></div>
      <div class="meio"><div class="l">${l.map((t, i) => `<div class="p${i === T.sel ? ' sel' : ''}" data-i="${i}"><img src="${ICONE[t.ic || t.i].url}"><span>${t.n}</span></div>`).join('')}</div><div class="det">${detalhe(l[T.sel])}</div></div>
      <div class="pe"><span data-f="1">${bot('Esc', 'B')} voltar</span><span class="mais">${bot('PgDn', 'R')} ler mais</span></div>`; veMais();
    const s = tela.querySelector('.p.sel'); if (s && s.scrollIntoView) s.scrollIntoView({ block: 'nearest' });
  }
  const veMais = () => { const d = tela.querySelector('.det'); tela.querySelector('.mais').style.display = d.scrollHeight > d.clientHeight + 4 ? '' : 'none'; };
  tela.addEventListener('mousemove', e => { const p = e.target.closest('.p'); if (!p || +p.dataset.i === T.sel) return; T.sel = +p.dataset.i; tela.querySelectorAll('.p').forEach((q, i) => q.classList.toggle('sel', i === T.sel)); const d = tela.querySelector('.det'); d.innerHTML = detalhe(lista()[T.sel]); d.scrollTop = 0; veMais(); });
  tela.addEventListener('click', e => { if (T.espera > 0) return; const a = e.target.closest('[data-a]'); if (a) { T.aba = +a.dataset.a; T.sel = 0; som.menu(); mostra(); } else if (e.target.closest('[data-f]')) fecha(); });
  let stick = 0;
  function passoTela(dt) {
    T.espera -= dt; if (T.espera > 0) return;
    if (AP.fecha() || E.apertou.has('KeyP') || E.apertou.has('Backspace')) return fecha();
    if (AP.abaAnt() || AP.abaProx() || A.esq() || A.dir()) { T.aba = (T.aba + (AP.abaProx() || A.dir() ? 1 : -1) + ABAS.length) % ABAS.length; T.sel = 0; som.menu(); return mostra(); }
    const y = E.pad.segura.has(12) || E.pad.segura.has(13) ? 0 : E.pad.y, k = y > 0.55 ? 1 : y < -0.55 ? -1 : 0, d = k !== stick ? k : 0; stick = k;
    const v = (A.baixo() ? 1 : 0) - (A.cima() ? 1 : 0) + d; if (v) { const n = lista().length; T.sel = (T.sel + v + n) % n; som.menu(); mostra(); }
    const q = tela.querySelector('.det'), ry = E.pad.ry || 0; if (Math.abs(ry) > 0.3) q.scrollTop += ry * 600 * dt; if (E.apertou.has('PageDown')) q.scrollTop += 220; if (E.apertou.has('PageUp')) q.scrollTop -= 220;
  }

  // ---------- 2. na mochila ----------
  function serve(id) {
    const l = [], obras = C.obras().filter(p => p.custo && id in p.custo).map(p => p.nome.toLowerCase()), b = C.banhos(id), x = C.encaixa(id);
    if (SERVE[id]) l.push(SERVE[id] + '.');
    for (const q of b) l.push(q);
    if (x) l.push('O Bento encaixa isto numa arma: ' + x + '.');
    if (obras.length) l.push('Na sua base: ' + obras.slice(0, 4).join(', ') + (obras.length > 4 ? ' e mais.' : '.'));
    return l;
  }

  // ---------- 4. uma vez só ----------
  const ja = k => !!G.ens[k], foi = k => { G.ens[k] = 1; };
  // jogo novo: nada dito. Save de antes disto: quem já joga não precisa saber andar
  const comeca = (d, velho) => { G.ens = d ? { ...d } : velho ? { dica_anda: 1, dica_luta: 1, dica_folego: 1 } : {}; agora = null; calado = 0; pausa = 3; faixa.classList.remove('on'); };
  let quer = null;
  const vaiFalar = nome => { quer = { nome, t: G.t }; };   // só vale para a fala que você começou agora
  function junta(quem, linhas) {   // a primeira conversa com quem tem um ofício ganha uma frase no fim
    const o = quer && quer.nome === quem && quer.t === G.t && OFICIO[quem]; quer = null; if (!o || linhas.length > 3 || ja('ens_' + quem)) return linhas;
    foi('ens_' + quem); return [...linhas, o];
  }
  function ensina(k) {
    if (ja('ens_' + k) || G.t < calado) return false; const j = C.junto(); if (!j) return false;
    foi('ens_' + k); calado = G.t + 25; C.balao(j, ENSINA[k][j.nosso], 5, 0.4); return true;
  }

  // ---------- 5. a ajuda da primeira vez ----------
  // [nome, quando aparece, o que diz, quando já não precisa]
  const DICAS = [
    ['sangra', s => s.sangra > 0.12 && !s.perigo, () => (C.conta('trapos') ? 'Sangrando. Abra {menu}, vá aos trapos e use com {usaItem}.' : 'Sangrando, e sem trapos. Quase toda loja vende; o sangue devagar também para.'), s => s.sangra < 0.03],
    ['luta', s => s.novo && s.luta, () => '{golpe} bate, {bloqueia} defende, {rola} rola. Dá também para correr: {corre}.', s => !s.luta],
    ['folego', s => s.novo && s.luta && eu.fol < 0.12, () => 'Sem fôlego o golpe não sai. Recue um pouco e ele volta.', () => eu.fol > 0.7],
    ['anda', s => s.novo && !s.luta && G.t > 4, () => (E.usaPad ? 'O analógico anda, {corre} corre, {usar} mexe nas coisas.' : ['W', 'A', 'S', 'D'].map(l => letra(l)).join('') + ' anda, {corre} corre, {usar} mexe nas coisas.')],
    ['escuro', s => s.noite && !s.luta && C.conta('lampiao') > 0 && !eu.corpo.lampiaoAceso, () => 'Você tem um lampião. Abra {menu} e use com {usaItem} para acender.', () => !!eu.corpo.lampiaoAceso],
    ['peso', s => s.peso > 1, () => 'Peso demais: o passo encurta. Largue alguma coisa pela mochila, com {larga}, ou divida a carga.', s => s.peso < 0.95],
    ['caido', s => !s.luta && s.caido, () => '{usar} leva o que a pessoa tem. Segurando, você escolhe. Depois, dá para prender ou carregar.'],
    ['grupo', s => !s.luta && !!C.junto(), () => 'Ordens para quem anda com você: {ordens}. No menu, {quem} mostra a mochila deles.'],
    ['mapa', s => !s.luta && C.mapaNovo(), () => 'Mapa comprado se lê na mochila, com {usaItem}.'],
    ['ferida', s => !s.luta && s.pior > 0.45 && !eu.tala && C.conta('tala') > 0, () => 'Uma tala ajuda o braço ou a perna a sarar. Use pela mochila, com {usaItem}.', () => !!eu.tala],
    ['zoom', s => !s.luta && G.t > 100, () => '{zoom} olha mais de longe, ou mais de perto.'],
    ['aneis', s => !s.luta && Math.max(eu.need.fome, eu.need.sede, eu.need.sono) > 0.5, () => 'Os sinais na borda da tela são o corpo: fome, sede, sono e sol. Quanto mais cheio, pior.'],
    ['guia', s => G.t > 240 && !s.luta, () => 'Ficou uma dúvida? {pausa} tem Como funciona e Como construir.'],
  ];
  let tCheca = 1, calado = 0, agora = null, pausa = 3;
  function esconde() { agora = null; faixa.classList.remove('on'); }
  const quieto = () => C.ocupado() || eu.caido;
  function passo(dt) {
    if (agora) { agora.t -= dt; if (agora.t <= 0 || !C.ligada() || quieto() || agora.fim && agora.t < agora.v - 1.5 && agora.fim(C.estado())) { esconde(); pausa = 12; } }
    if ((tCheca -= dt) > 0) return; tCheca = 0.5; pausa -= 0.5; if (quieto()) return;
    const s = C.estado(); if (agora && s.luta && !/^(sangra|luta|folego)$/.test(agora.k)) { delete G.ens['dica_' + agora.k]; esconde(); pausa = 6; }   // começou uma briga: a dica espera
    if (!s.luta) for (const [k, c] of [['sangra', s.sangra > 0.2], ['apagado', s.caido], ['grave', s.grave], ['cega', s.cega], ['peso', s.peso > 1], ['rara', RARAS.some(id => C.conta(id) > 0)], ['rico', eu.corpo.cunhas > 400], ['noite', s.noite && !s.dentro && !s.fogo]]) if (c && ensina(k)) break;
    if (agora || pausa > 0 || !C.ligada()) return;
    const d = DICAS.find(([k, c]) => !ja('dica_' + k) && c(s)); if (!d) return;
    foi('dica_' + d[0]); agora = { k: d[0], t: 8, v: 8, fim: d[3] }; faixa.innerHTML = '<span>' + comTecla(d[2]()) + '</span>'; faixa.classList.add('on');
  }
  return { comeca, dados: () => G.ens, T, abre, fecha, passoTela, aberto: () => T.on, serve, vaiFalar, junta, passo, esconde, dica: () => agora && agora.k, TEMAS, SERVE, OFICIO, ENSINA, DICAS, ITENS };
}
