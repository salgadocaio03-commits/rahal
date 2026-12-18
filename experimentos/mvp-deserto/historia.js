// Rahal, mini jogo: a história do mundo. As páginas da aba "Mundo" do diário e a abertura do Novo jogo.
// As pinturas vêm do Muse (arte/mundo/<nome>.jpg, listadas em arte/mundo/lista.json). Enquanto uma não chega,
// a página usa um recorte da pintura do menu (com um tom de cor), para nunca ficar vazia.

const FUNDO = 'arte/menu/fundo_menu.jpg?v=36';
let LISTA = [];
try { LISTA = await fetch('arte/mundo/lista.json?v=36').then(r => r.json()); } catch (e) { LISTA = []; }

// cada página: título, texto, a pintura pedida ao Muse e o recorte da pintura do menu que fica no lugar
// (x, y, largura, em 0 a 1, e um filtro de cor). "quando": como a página aparece (início, lugar visto ou conversa).
export const PAGINAS = [
  { id: 'reino', titulo: 'O Reino de Sefar', img: 'mundo_01_reino_antes', recorte: [0.35, 0.22, 0.65, 'brightness(1.12) saturate(.85)'], quando: 'inicio',
    texto: ['Antes, aqui era mar: raso, quente, cheio de ilhas e de cidades sobre palafitas.', 'O Reino de Sefar mandava nesse mar, com uma frota de naves enormes e um trem que ia até o interior. O Ponto Final era a última estação.'] },
  { id: 'secagem', titulo: 'A Secagem', video: 'video_intro_secagem', img: 'mundo_02_a_secagem', recorte: [0.45, 0.0, 0.55, 'saturate(.75)'], quando: 'inicio',
    texto: ['O mar ficou salgado demais para beber. O Reino ergueu a Torre, uma máquina que puxava a água e tirava o sal.', 'Ela funcionou bem demais: bebeu o mar inteiro. Em três gerações, o fundo do mar virou deserto. O mundo acabou devagar.'] },
  { id: 'torre', titulo: 'A Torre', video: 'video_torre_loop', img: 'mundo_12_a_torre', recorte: [0.74, 0.0, 0.26, 'contrast(1.1)'], quando: 'inicio',
    texto: ['Ninguém conseguiu desligar a Torre. O fogo no topo continua aceso, e o sal que ela tirou gira em volta numa tempestade que nunca para.', 'Ninguém que foi até lá voltou.'] },
  { id: 'imperio', titulo: 'O Império da Arca', video: 'video_cidade_branca', img: 'mundo_03_arca_cidade_branca', recorte: [0.12, 0.0, 0.55, 'sepia(.25) saturate(1.2)'], quando: 'inicio',
    texto: ['A última frota encalhou e as naves foram empilhadas: é a Arca. Em volta dela cresceu a Cidade Branca, talhada em sal, com portas douradas.', 'Lá dentro tem fonte, jardim, seda e médico. O Império guarda a água limpa, bate as cunhas e cobra o Dízimo de todas as cidades.'] },
  { id: 'debaixo', titulo: 'Os dois mundos', img: 'mundo_05_desigualdade', recorte: [0.25, 0.15, 0.6, 'saturate(.6) brightness(.85)'], quando: 'conversa',
    texto: ['Grudados no casco da Arca vivem os de Baixo, numa favela de zinco que sobe pelas naves. Vivem do que cai lá de cima.', 'No resto do mundo é pior: um banho na Cidade Branca gasta a água que uma vila bebe num mês.'] },
  { id: 'correntes', titulo: 'As Correntes', img: 'mundo_14_mina_de_sal', recorte: [0.0, 0.35, 0.6, 'saturate(.5) brightness(.75)'], quando: 'inicio',
    texto: ['Caçadores de gente. Pegam viajantes, devedores e Escamados e vendem para as minas de sal.', 'O sal sustenta a Arca e a Ferrugem. Os dois lados fingem não ver de onde ele vem. Você fugiu de uma dessas minas.'] },
  { id: 'voce', titulo: 'Você', retrato: true, recorte: [0.12, 0.45, 0.22, ''], quando: 'inicio',
    texto: ['Ninguém. Um escravo fugido, com a roupa do corpo e um rádio velho que era de um morto.', 'Não existe profecia nem escolhido. O rádio fala nomes, às vezes o seu, mas fala o de muita gente. O que muda o mundo é o que você faz.'] },
  { id: 'ferrugem', titulo: 'A Ferrugem', img: 'mundo_10_ferrugem', recorte: [0.5, 0.0, 0.32, 'saturate(.8) contrast(1.15)'], quando: 'conversa',
    texto: ['Um exército de catadores de ferro e de gente com fome. O Senhor da Ferrugem diz ser o herdeiro do Reino e promete abrir a água para todos.', 'Mas onde a Ferrugem passa, ela cobra o próprio dízimo. Talvez seja só outro império, de outra cor.'] },
  { id: 'filhos', titulo: 'Os Filhos do Sal', img: 'mundo_19_filhos_do_sal', recorte: [0.45, 0.58, 0.4, 'hue-rotate(-20deg) saturate(.9)'], quando: 'conversa',
    texto: ['O povo mais antigo do mar: gente-lagarto de escamas, crista e cauda. Os humanos chamam de Escamados.', 'Sangue frio: atravessam o sol sem beber, mas sofrem na noite. Vivem nas fendas da salina. Querem que a Torre pare.'] },
  { id: 'peregrinos', titulo: 'Os Peregrinos da Torre', img: 'mundo_12_a_torre', recorte: [0.76, 0.1, 0.22, 'hue-rotate(40deg) saturate(.8)'], quando: 'conversa',
    texto: ['Uma seita de mantos roxos. Acham que a Torre é sagrada e que o rádio é a voz dela.', 'Dizem que quem não voltou de lá é porque lá é melhor.'] },
  { id: 'cidades', titulo: 'As cidades livres', img: 'mundo_06_ponto_final', recorte: [0.55, 0.55, 0.4, 'sepia(.4)'], quando: 'lugar', lugar: 'onibus',
    texto: ['Poceiros, comerciantes, donos de bar: gente que ficou onde ainda tem água de fundo. O Posto 7, a Cisterna, o Ponto Final.', 'Querem estradas seguras e ninguém mandando nelas. Pagam o Dízimo resmungando.'] },
  { id: 'pontofinal', titulo: 'O Ponto Final', img: 'mundo_06_ponto_final', recorte: [0.3, 0.55, 0.4, 'sepia(.5) saturate(1.1)'], quando: 'lugar', lugar: 'cidade',
    texto: ['A última estação do trem do Reino. O trem acabou, o nome ficou.', 'É a maior cidade livre daqui: adobe, chapa, um poço fundo e o bar A Última Gota.'] },
  { id: 'ossada', titulo: 'A Ossada', img: 'mundo_13_ossada', recorte: [0.0, 0.55, 0.5, 'saturate(.6) sepia(.3)'], quando: 'lugar', lugar: 'ossada',
    texto: ['As costelas de um bicho do mar, do tempo em que aqui era água, meio enterradas na areia.', 'Dizem que ainda tem veneno nos dentes, e que uma lança feita de um deles ficou lá no meio.'] },
  { id: 'salina', titulo: 'A Salina', img: 'mundo_15_salina', recorte: [0.5, 0.62, 0.45, 'saturate(.3) brightness(1.2)'], quando: 'lugar', lugar: 'salina',
    texto: ['Uma crosta branca e rachada que cega no meio do dia. Debaixo dela, dizem, a água canta.', 'O sal daqui compra água. Por isso todo mundo quer.'] },
  { id: 'guilda', titulo: 'A Guilda das Caravanas', img: 'simbolo_guilda', recorte: [0.4, 0.6, 0.4, ''], quando: 'conversa',
    texto: ['Quem atravessa o deserto levando sal, água e cunhas. A roda e a bússola queimadas no couro são a marca deles.', 'Querem estradas abertas e pagam bem por escolta. A Mirela e a Ishka são da Guilda.'] },
  { id: 'hienas', titulo: 'Hienas-do-sal', img: 'bicho_hiena', recorte: [0.3, 0.6, 0.35, 'brightness(.7) saturate(.7)'], quando: 'conversa',
    texto: ['Andam em três, riem no escuro e mordem pelas costas. De dia veem pouco; de noite, a estrada velha é delas.', 'Bloquear o bote ou rolar para o lado na hora certa salva.'] },
  { id: 'couraca', titulo: 'A Couraça', img: 'bicho_couraca', recorte: [0.3, 0.3, 0.4, 'contrast(1.2) brightness(.8)'], quando: 'conversa',
    texto: ['Um bicho do tamanho de uma casa, com placas na frente e chifre no focinho. Quando investe, joga longe.', 'Pela frente, as placas seguram quase tudo. Pelos lados e por trás, ela é mole. Quem chega por trás de uma Couraça?'] },
];
export const PAGINA = Object.fromEntries(PAGINAS.map(p => [p.id, p]));

// a imagem de uma página: a pintura do Muse, se já chegou; o retrato do jogador; ou o recorte da pintura do menu
export function imagemDe(p, raca = 'humano') {
  if (p.retrato) return { url: `arte/retratos/jogador_${raca}.jpg?v=36`, inteira: true };
  if (p.img && LISTA.includes(p.img)) return { url: `arte/mundo/${p.img}.jpg?v=36`, inteira: true, contem: p.img.startsWith('simbolo_') };
  return { url: FUNDO, recorte: p.recorte };
}
export const urlVideo = nome => `arte/video/${nome}.webm?v=36`;
// estilo CSS de um quadro com a imagem (o recorte vira tamanho e posição do fundo)
export function estiloImagem(im) {
  if (im.inteira) return `background-image:url('${im.url}');background-size:${im.contem ? 'contain' : 'cover'};background-repeat:no-repeat;background-position:center`;
  const [x, y, w, f] = im.recorte, h = w;
  return `background-image:url('${im.url}');background-size:${(100 / w).toFixed(2)}% auto;background-position:${(x / (1 - w) * 100).toFixed(1)}% ${(y / Math.max(0.0001, 1 - h) * 100).toFixed(1)}%;${f ? 'filter:' + f : ''}`;
}

// ---------- a abertura: seis quadros que contam como o mundo acabou ----------
// video: o quadro toca um vídeo do Muse (de "de" segundos em diante; o mesmo vídeo continua de um quadro para o outro)
export const ABERTURA = [
  { pagina: 'reino', video: 'video_intro_secagem', de: 0, dura: 4.8, linhas: ['Antes, aqui era mar.', 'O Reino de Sefar mandava nas ilhas, nas naves e no trem.'] },
  { pagina: 'secagem', video: 'video_intro_secagem', de: 4.8, dura: 5.2, linhas: ['O mar ficou salgado demais. O Reino ergueu a Torre para beber o mar.', 'Ela bebeu tudo.'] },
  { pagina: 'imperio', video: 'video_cidade_branca', de: 0, dura: 8, linhas: ['A frota encalhou e virou a Arca.', 'Quem estava dentro ficou com a água. Virou Império.'] },
  { pagina: 'debaixo', linhas: ['Do lado de fora, o mundo vive do que sobra:', 'sal, ferrugem e sede.'] },
  { pagina: 'correntes', linhas: ['Você era só mais um nas minas de sal das Correntes.', 'Um dia, a corrente cedeu.'] },
  { pagina: null, linhas: ['Agora você anda.', 'Ninguém te espera. Ninguém te deve nada.'] },
];
