// Rahal: a história do mundo. As páginas da aba "Mundo" do diário e a abertura do Novo jogo.
// As pinturas vêm do Muse (arte/mundo/<nome>.jpg, listadas em arte/mundo/lista.json). Enquanto uma não chega,
// a página usa um recorte da pintura do menu (com um tom de cor), para nunca ficar vazia.

const FUNDO = 'arte/menu/fundo_menu.jpg?v=96';
let LISTA = [];
try { LISTA = await fetch('arte/mundo/lista.json?v=96').then(r => r.json()); } catch (e) { LISTA = []; }

// cada página: título, texto, a pintura pedida ao Muse e o recorte da pintura do menu que fica no lugar
// (x, y, largura, em 0 a 1, e um filtro de cor). "quando": como a página aparece (início, lugar visto ou conversa).
export const PAGINAS = [
  { id: 'reino', titulo: 'O Reino de Sefar', img: 'mundo_01_reino_antes', recorte: [0.35, 0.22, 0.65, 'brightness(1.12) saturate(.85)'], quando: 'inicio',
    texto: ['Antes, aqui era mar: raso, quente, cheio de ilhas e de cidades sobre palafitas.', 'O Reino de Sefar mandava nesse mar, com uma frota de naves enormes e um trem que ia até o interior. O Ponto Final era a última estação.'] },
  { id: 'secagem', titulo: 'A Secagem', video: 'video_intro_secagem', img: 'mundo_02_a_secagem', recorte: [0.45, 0.0, 0.55, 'saturate(.75)'], quando: 'inicio',
    texto: ['O mar ficou salgado demais para beber. O Reino ergueu a Torre, uma máquina que puxava a água e tirava o sal.', 'Ela funcionou bem demais: bebeu o mar inteiro. Em três gerações, o fundo do mar virou deserto. O mundo acabou devagar.'] },
  { id: 'torre', titulo: 'A Torre', video: 'video_torre_loop', img: 'mundo_12_a_torre', recorte: [0.74, 0.0, 0.26, 'contrast(1.1)'], quando: 'inicio',
    texto: ['Ninguém conseguiu desligar a Torre. O fogo no topo continua aceso, e o sal que ela tirou gira em volta numa tempestade que nunca para.'] },
  { id: 'imperio', titulo: 'O Império da Arca', video: 'video_cidade_branca', img: 'mundo_03_arca_cidade_branca', simbolo: 'simbolo_imperio', rostos: ['almirante', 'guarda_dourada'], recorte: [0.12, 0.0, 0.55, 'sepia(.25) saturate(1.2)'], quando: 'inicio',
    texto: ['A última frota encalhou e as naves foram empilhadas: é a Arca. Em volta dela cresceu a Cidade Branca, talhada em sal, com portas douradas.', 'Lá dentro tem fonte, jardim, seda e médico. O Império guarda a água limpa, bate as cunhas e cobra o Dízimo de todas as cidades.'] },
  { id: 'debaixo', titulo: 'Os dois mundos', img: 'mundo_05_desigualdade', recorte: [0.25, 0.15, 0.6, 'saturate(.6) brightness(.85)'], quando: 'conversa',
    texto: ['Grudados no casco da Arca vivem os de Baixo, numa favela de zinco que sobe pelas naves. Vivem do que cai lá de cima.', 'No resto do mundo é pior: um banho na Cidade Branca gasta a água que uma vila bebe num mês.'] },
  { id: 'correntes', titulo: 'As Correntes', img: 'mundo_14_mina_de_sal', simbolo: 'simbolo_correntes', rostos: ['correntes'], recorte: [0.0, 0.35, 0.6, 'saturate(.5) brightness(.75)'], quando: 'inicio',
    texto: ['Caçadores de gente. Pegam viajantes, devedores e Escamados e vendem para as minas de sal.', 'O sal sustenta a Arca e a Ferrugem. Os dois lados fingem não ver de onde ele vem. Você fugiu de uma dessas minas.'] },
  { id: 'voce', titulo: 'Você', retrato: true, recorte: [0.12, 0.45, 0.22, ''], quando: 'inicio',
    porRaca: {
      humano: ['Ninguém. Um escravo fugido, com a roupa do corpo. A dívida era do meu pai. Ou do pai dele. Nunca me mostraram o papel.', 'Não existe profecia nem escolhido. O que muda o mundo é o que eu faço.'],
      escamado: ['Ninguém. Um Filho do Sal pego na estrada e vendido por peso, com a cauda. Fugi com a roupa do corpo.', 'Não existe profecia nem escolhido. O que muda o mundo é o que eu faço.'],
      casco: ['Ninguém. Um Casco. No papel, propriedade: emprestado à mina, quebrado na mina, jogado fora com a areia em cima. Religuei sozinho.', 'Não existe profecia nem escolhido. Também não chegou ordem nenhuma. O que muda o mundo é o que eu faço.'] },
    texto: ['Ninguém. Um escravo fugido, com a roupa do corpo.', 'Não existe profecia nem escolhido. O rádio fala nomes, às vezes o seu, mas fala o de muita gente. O que muda o mundo é o que você faz.'] },
  { id: 'ferrugem', titulo: 'A Ferrugem', img: 'mundo_10_ferrugem', simbolo: 'simbolo_ferrugem', rostos: ['senhor_ferrugem'], recorte: [0.5, 0.0, 0.32, 'saturate(.8) contrast(1.15)'], quando: 'conversa',
    texto: ['Um exército de catadores de ferro e de gente com fome. O Senhor da Ferrugem diz ser o herdeiro do Reino e promete abrir a água para todos.', 'Mas onde a Ferrugem passa, ela cobra o próprio dízimo. Talvez seja só outro império, de outra cor.'] },
  { id: 'filhos', titulo: 'Os Filhos do Sal', img: 'mundo_19_filhos_do_sal', simbolo: 'simbolo_filhos_do_sal', rostos: ['kesh', 'ishka'], recorte: [0.45, 0.58, 0.4, 'hue-rotate(-20deg) saturate(.9)'], quando: 'conversa',
    texto: ['O povo mais antigo do mar: gente-lagarto de escamas, crista e cauda. Os humanos chamam de Escamados.', 'Sangue frio: atravessam o sol sem beber, mas sofrem na noite. Vivem nas fendas da salina. Querem que a Torre pare.'] },
  { id: 'peregrinos', titulo: 'Os Peregrinos da Torre', img: 'mundo_12_a_torre', simbolo: 'simbolo_peregrinos', rostos: ['irma_vela'], recorte: [0.76, 0.1, 0.22, 'hue-rotate(40deg) saturate(.8)'], quando: 'conversa',
    texto: ['Uma seita de mantos roxos. Acham que a Torre é sagrada e que o rádio é a voz dela.', 'Dizem que quem não voltou de lá é porque lá é melhor.'] },
  { id: 'cidades', titulo: 'As cidades livres', img: 'mundo_08_posto_7', simbolo: 'simbolo_cidades_livres', rostos: ['zuleica', 'celeste'], recorte: [0.55, 0.55, 0.4, 'sepia(.4)'], quando: 'lugar', lugar: 'onibus',
    texto: ['Poceiros, comerciantes, donos de bar: gente que ficou onde ainda tem água de fundo. O Posto 7, a Cisterna, o Ponto Final.', 'Querem estradas seguras e ninguém mandando nelas. Pagam o Dízimo resmungando.'] },
  { id: 'pontofinal', titulo: 'O Ponto Final', img: 'mundo_06_ponto_final', rostos: ['tonha', 'bento', 'lauro', 'iris', 'guarda_pf'], recorte: [0.3, 0.55, 0.4, 'sepia(.5) saturate(1.1)'], quando: 'lugar', lugar: 'cidade',
    texto: ['A última estação do trem do Reino. O trem acabou, o nome ficou.', 'É a maior cidade livre daqui: adobe, chapa, um poço fundo e o bar A Última Gota.'] },
  { id: 'ossada', titulo: 'A Ossada', img: 'mundo_13_ossada', recorte: [0.0, 0.55, 0.5, 'saturate(.6) sepia(.3)'], quando: 'lugar', lugar: 'ossada',
    texto: ['As costelas de um bicho do mar, do tempo em que aqui era água, meio enterradas na areia.', 'Dizem que ainda tem veneno nos dentes. Um caçador fez uma lança de um deles e foi atrás de uma Couraça. Não voltou.'] },
  { id: 'salina', titulo: 'A Salina', img: 'mundo_15_salina', recorte: [0.5, 0.62, 0.45, 'saturate(.3) brightness(1.2)'], quando: 'lugar', lugar: 'salina',
    texto: ['Uma crosta branca e rachada que cega no meio do dia. Debaixo dela, dizem, a água canta.', 'O sal daqui compra água. Por isso todo mundo quer.'] },
  { id: 'guilda', titulo: 'A Guilda das Caravanas', img: 'mundo_20_caravana', simbolo: 'simbolo_guilda', rostos: ['mirela', 'ishka'], recorte: [0.4, 0.6, 0.4, ''], quando: 'conversa',
    texto: ['Quem atravessa o deserto levando sal, água e cunhas. A roda e a bússola queimadas no couro são a marca deles.', 'Querem estradas abertas e pagam bem por escolta. A Mirela e a Ishka são da Guilda.'] },
  { id: 'hienas', titulo: 'Hienas-do-sal', img: 'mundo_17_estrada_noite', recorte: [0.3, 0.6, 0.35, 'brightness(.7) saturate(.7)'], quando: 'conversa',
    texto: ['Andam em três, riem no escuro e mordem pelas costas. De dia veem pouco; de noite, a estrada velha é delas.', 'Bloquear o bote ou rolar para o lado na hora certa salva.'] },
  { id: 'couraca', titulo: 'A Couraça', img: 'mundo_18_couraca', recorte: [0.3, 0.3, 0.4, 'contrast(1.2) brightness(.8)'], quando: 'conversa',
    texto: ['Um bicho do tamanho de uma casa, com placas na frente e chifre no focinho. Quando investe, joga longe.', 'Pela frente, as placas seguram quase tudo. Pelos lados e por trás, ela é mole. Quem chega por trás de uma Couraça?'] },
  { id: 'osdebaixo', titulo: 'Os de Baixo', img: 'mundo_04_os_de_baixo', recorte: [0.2, 0.2, 0.6, 'saturate(.6)'], quando: 'conversa',
    texto: ['Uma favela de chapa e zinco grudada no casco de uma nave encalhada, subindo como trepadeira.', 'Lá em cima, o palácio branco brilha. Cá embaixo, se vende passe falso, água roubada e tudo o que cai da mesa do Império.'] },
  { id: 'dizimo', titulo: 'O Dízimo', img: 'mundo_07_dizimo', rostos: ['cobrador'], recorte: [0.2, 0.3, 0.6, 'sepia(.3)'], quando: 'conversa',
    texto: ['Toda cidade paga ao Império uma parte do que tem: sal, ferro, comida, às vezes gente. Quem não paga fica sem água.', 'Os Cobradores chegam de branco e ouro, com a Guarda Dourada atrás. O bar fica quieto. Todo mundo esconde alguma coisa.'] },
  { id: 'cisterna', titulo: 'A Cisterna', img: 'mundo_09_cisterna', rostos: ['celeste'], recorte: [0.0, 0.4, 0.5, 'sepia(.3)'], quando: 'lugar', lugar: 'cisterna',
    texto: ['Água de fundo, com gosto de ferro e de antigamente, numa torneira que é de todo mundo.', 'A Dona Celeste cuida dela, vende tâmara e carne seca e aluga uma esteira à sombra.'] },
  { id: 'postoferrugem', titulo: 'O Posto da Ferrugem', img: 'mundo_11_posto_ferrugem', simbolo: 'simbolo_ferrugem', rostos: ['ruco', 'guarda_ferrugem'], recorte: [0.5, 0.0, 0.4, 'contrast(1.1)'], quando: 'lugar', lugar: 'ferrugem',
    texto: ['O dedo mindinho da Ferrugem: uma barraca, caixotes, dois guardas e um mural de contratos com cartazes de procurados.', 'O Mestre Ruço refina armas e compra minério. A Ferrugem protege quem paga.'] },
  { id: 'acampamento', titulo: 'O acampamento do Brasa', img: 'mundo_16_acampamento', rostos: ['brasa', 'bandido'], recorte: [0.0, 0.4, 0.5, 'brightness(.7)'], quando: 'lugar', lugar: 'acampamento',
    texto: ['Bandidos com fome, de lenço vermelho no rosto, em volta de uma fogueira. Uma jaula com alguém dentro.', 'O chefe é o Brasa, de armadura de chapa e uma maça que pega fogo quando ele se enfurece. De madrugada, quase todos dormem.'] },
  { id: 'cemiterio', titulo: 'O cemitério de naves', img: 'mundo_21_cemiterio_de_naves', recorte: [0.3, 0.4, 0.5, 'sepia(.4)'], quando: 'lugar', lugar: 'naves',
    texto: ['Cascos de nave do Reino, meio enterrados até onde a vista alcança. O mar foi embora e deixou os barcos para trás.', 'Catadores sobem neles com corda atrás de ferro bom. Alguns não descem.'] },
  { id: 'cascos', titulo: 'Os Cascos', img: 'mundo_21_cemiterio_de_naves', recorte: [0.55, 0.5, 0.4, 'sepia(.25) contrast(1.15)'], quando: 'conversa',
    texto: ['Gente de chapa e engrenagem, feita para tocar as naves de Sefar. Quando o mar secou, os barcos encalharam e eles ficaram nos porões, esperando ordem.', 'Não comem, não bebem e não sangram: vivem de óleo e de descanso, e só saram com conserto. O Império diz que são propriedade dele. Os Peregrinos acham que são mensageiros. A Ferrugem quer os mais fortes para a guerra.', 'Os que ficaram tempo demais no escuro dos porões ficaram selvagens: batem em quem entra e não fogem.'] },
  { id: 'biscoito', titulo: 'O Biscoito', img: 'bicho_biscoito', rostos: ['biscoito'], recorte: [0.1, 0.5, 0.4, ''], quando: 'conversa',
    texto: ['Um cachorro magro da praça do Ponto Final, de coleira vermelha. Ninguém era dono dele.', 'Dois pedaços de carne e ele virou seu: late quando tem perigo e briga do seu lado.'] },
  { id: 'selo', titulo: 'O selo de Sefar', img: 'mundo_23_selo', rostos: ['senhor_ferrugem', 'dimas'], recorte: [0.5, 0.05, 0.3, 'sepia(.5) contrast(1.1)'], quando: 'conversa',
    texto: ['Os reis de Sefar selavam as ordens com uma âncora de bronze partida ao meio: uma metade com o rei, a outra com o almirante. Só as duas juntas valiam.', 'O Senhor da Ferrugem tem uma metade. A outra sumiu no último trem. Quem juntar as duas pode dizer que é herdeiro, e muita gente vai acreditar.'] },
  { id: 'vila', titulo: 'A Vila do Trilho', img: 'mundo_22_vila_do_trilho', rostos: [], recorte: [0.2, 0.55, 0.45, 'sepia(.35) saturate(.9)'], quando: 'lugar', lugar: 'vila',
    texto: ['A penúltima parada do trem do Reino: um galpão de estação, um poço e meia dúzia de casas de barro em volta do trilho.', 'Ninguém aqui paga Dízimo. O Cobrador acha a vila pobre demais para valer a viagem. A Velha Joana manda em tudo sem mandar em nada.'] },
  { id: 'oasis', titulo: 'O Oásis da Palmeira Torta', img: 'mundo_24_oasis', recorte: [0.0, 0.6, 0.4, 'hue-rotate(40deg) saturate(.8)'], quando: 'lugar', lugar: 'oasis',
    texto: ['Água que dá para ver: uma lagoa de verdade, com capim e palmeiras de tâmara em volta. A água é de todo mundo, inclusive das hienas, que bebem à noite.', 'Na beira, um esqueleto de farda do Reino. Quem fugiu para cá com sede não teve tempo de beber.'] },
  { id: 'estacao', titulo: 'A Estação Velha', img: 'mundo_25_estacao_velha', recorte: [0.55, 0.45, 0.4, 'saturate(.6) contrast(1.15)'], quando: 'lugar', lugar: 'estacao',
    texto: ['O fim dos trilhos: um galpão de estação, vagões tombados na areia e uma boca de túnel com a placa do Reino, Linha 4.', 'O último trem parou aqui com o cofre do Reino dentro. Depois, os túneis viraram toca das Correntes.'] },
  { id: 'tuneis', titulo: 'Os túneis das Correntes', img: 'mundo_14_mina_de_sal', simbolo: 'simbolo_correntes', rostos: ['correntes'], recorte: [0.0, 0.35, 0.5, 'saturate(.4) brightness(.6)'], quando: 'lugar', lugar: 'tuneis',
    texto: ['Debaixo da Estação Velha, o Reino cavou salas de laje e corredores com trilho. Agora as Correntes guardam ali quem pegam, em jaulas, antes de vender para as minas.', 'O Capataz manda no fundo, no pátio, com um apito pendurado no pescoço. Quando apita, sai mais gente do escuro.'] },
  { id: 'fendas', titulo: 'O Sal Branco e as Fendas', img: 'mundo_19_filhos_do_sal', simbolo: 'simbolo_filhos_do_sal', recorte: [0.1, 0.5, 0.5, 'brightness(1.15) saturate(.7)'], quando: 'lugar', lugar: 'fendas',
    texto: ['No leste, o fundo mais fundo do mar secou por último. Ficou uma planície branca, lisa e rachada, onde o sol bate duas vezes: uma de cima, outra do chão.', 'Os Filhos do Sal moram numa rachadura dela, em casas cavadas na parede. Lá embaixo é fresco. A água da gruta é velha, e o povo diz que ela canta.'] },
  { id: 'raspagem', titulo: 'A Raspagem', img: 'mundo_14_mina_de_sal', simbolo: 'simbolo_correntes', rostos: ['correntes'], recorte: [0.4, 0.4, 0.5, 'brightness(1.1) saturate(.5)'], quando: 'lugar', lugar: 'raspagem',
    texto: ['Um acampamento das Correntes no meio do branco. Raspam o sal da planície e lavam com água puxada do fundo, por uma bomba que não para nem de noite.', 'Quem escuta o chão perto dali diz que ele soa oco.'] },
  { id: 'calango', titulo: 'Calangos', img: 'bicho_calango', recorte: [0.3, 0.6, 0.4, 'saturate(.8)'], quando: 'conversa',
    texto: ['Lagartos rápidos que correm em rajadas pelas dunas. Fogem de quem chega correndo; agachado, dá para chegar perto.', 'Carne pouca, mas assada na brasa, com sal, vale mais que pão.'] },
];

// v68: o que mudou de boca em boca. "longe": o texto de quem ainda não viu o lugar com os próprios olhos
PAGINAS.push(
  { id: 'rei', titulo: 'O rei da Arca', img: 'mundo_03_arca_cidade_branca', simbolo: 'simbolo_imperio', recorte: [0.12, 0.0, 0.4, 'sepia(.35)'], quando: 'conversa',
    texto: ['Dizem que o Império ainda tem um rei, e que ele é uma criança. Quem manda é o Almirante, em nome dele.', 'Dizem também que a criança morreu faz tempo. Ninguém diz isso perto de um elmo dourado.'] },
  { id: 'queimada', titulo: 'A Vila Queimada', img: 'mundo_26_vila_queimada', recorte: [0.5, 0.0, 0.4, 'saturate(.4) brightness(.6)'], quando: 'lugar', lugar: 'queimada',
    longe: ['Uma vila que pegou fogo inteira, lá nas Cinzas. Nunca fui.', 'Quem conta tem sempre um cunhado que viu.'],
    texto: ['Paredes pretas, um poço seco e cinza até o joelho.', 'Não achei panela nenhuma. Nem porta.'] },
  { id: 'verde', titulo: 'O Verde', img: 'mundo_27_o_verde', recorte: [0.0, 0.55, 0.45, 'hue-rotate(50deg) saturate(.9) brightness(.8)'], quando: 'lugar', lugar: 'engolida',
    longe: ['Um lugar no oeste, para lá do sul, onde o mato é mais alto do que gente. Nunca fui.', 'Quem fala mal nunca foi. Quem foi não manda recado.'],
    texto: ['Existe. Chove. O mato passa da minha cabeça e a cidade que havia ali ficou embaixo dele.', 'A água parada adoece. A outra é a melhor que já bebi.'] },
);
export const PAGINA = Object.fromEntries(PAGINAS.map(p => [p.id, p]));

// a imagem de uma página: a pintura do Muse, se já chegou; o retrato do jogador; ou o recorte da pintura do menu
export function imagemDe(p, raca = 'humano') {
  if (p.retrato) return { url: `arte/retratos/jogador_${raca}.jpg?v=96`, inteira: true };
  if (p.img && LISTA.includes(p.img)) return { url: `arte/mundo/${p.img}.jpg?v=96`, inteira: true, contem: p.img.startsWith('simbolo_') };
  return { url: FUNDO, recorte: p.recorte };
}
export const urlRetrato = nome => `arte/retratos/${nome}.jpg?v=96`;
export const urlSimbolo = nome => (LISTA.includes(nome) ? `arte/mundo/${nome}.jpg?v=96` : null);
export const urlVideo = nome => `arte/video/${nome}.webm?v=96`;
// estilo CSS de um quadro com a imagem (o recorte vira tamanho e posição do fundo)
export function estiloImagem(im) {
  if (im.inteira) return `background-image:url('${im.url}');background-size:${im.contem ? 'contain' : 'cover'};background-repeat:no-repeat;background-position:${im.contem ? 'center' : 'center 18%'}`;
  const [x, y, w, f] = im.recorte, h = w;
  return `background-image:url('${im.url}');background-size:${(100 / w).toFixed(2)}% auto;background-position:${(x / (1 - w) * 100).toFixed(1)}% ${(y / Math.max(0.0001, 1 - h) * 100).toFixed(1)}%;${f ? 'filter:' + f : ''}`;
}

// ---------- a abertura: seis quadros que contam como o mundo acabou ----------
// video: o quadro toca um vídeo do Muse (de "de" segundos em diante; o mesmo vídeo continua de um quadro para o outro)
export const ABERTURA = [
  { pagina: 'reino', video: 'video_intro_secagem', de: 0, dura: 4.8, linhas: ['Antes, aqui era mar.', 'O Reino de Sefar mandava nas ilhas, nas naves e no trem.'] },
  { pagina: 'secagem', video: 'video_intro_secagem', de: 4.8, dura: 5.2, linhas: ['O mar ficou salgado demais. O Reino ergueu a Torre para beber o mar.', 'Ela bebeu tudo.'] },
  { pagina: 'imperio', video: 'video_cidade_branca', de: 0, dura: 8, linhas: ['A frota encalhou e virou a Arca.', 'Quem estava dentro ficou com a água. Virou Império.'] },
  { pagina: 'debaixo', dura: 7, linhas: ['Do lado de fora, o mundo vive do que sobra:', 'sal, ferrugem e sede.'] },
  { pagina: 'correntes', dura: 7, linhas: ['Você era só mais um nas minas de sal das Correntes.', 'Um dia, a corrente cedeu.'] },
  { pagina: null, linhas: ['Agora você anda.', 'Ninguém te espera. Ninguém te deve nada.'] },
];
