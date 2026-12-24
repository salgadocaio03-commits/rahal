# Experimento: mini jogo no deserto

Não faz parte do jogo. Um pedaço jogável do mundo do Rahal com a arte feita no Blender (o andarilho de
`experimentos/sprite-detalhado/` e o cenário e as pessoas daqui), usando as mesmas ideias do jogo principal.

**Jogar:** https://salgadocaio03-commits.github.io/rahal/experimentos/mvp-deserto/
(ou `python3 -m http.server 8000` na pasta do projeto e http://localhost:8000/experimentos/mvp-deserto/;
com `#dev` no fim do endereço, aparecem as áreas de colisão).

## O que tem
- **Carga e máquinas (v50):** Posto da Guilda com a Odete (forragem, óleo, kit de reparo) e dois bichos de carga para
  comprar, a Corcunda e a Garapa: só carregam (ninguém monta), seguem você, comem, bebem, se machucam e abrem como um
  baú. Cemitério de Naves com porões para revirar uma vez por dia e Cascos selvagens que guardam as naves. A raça
  Casco: vive de óleo em vez de comida, esquenta no sol em vez de ter sede, não sangra e se conserta com peças.
- **Lojas:** o que você compra até acabar some por uns dias, e o estoque muda um pouco todo dia.
- **Arte do Muse, lote 2:** 21 cenas do mundo e 4 bichos nas páginas do diário (24 páginas ao todo) e nos quadros da
  abertura; 25 retratos nas conversas (o quadrinho do rosto), nas páginas do diário e nos cartazes (o Brasa, a Couraça);
  6 símbolos de facção nas páginas e na fama da aba do personagem. Páginas novas: Os de Baixo, o Dízimo, a Cisterna, o
  Posto da Ferrugem, o acampamento do Brasa, o cemitério de naves, o Biscoito e os calangos.
- **Vídeos do Muse** (`arte/video/`, convertidos para WebM): o fundo do menu em loop (dois players que se revezam com
  uma troca suave, para não dar pulo; se o vídeo não tocar, fica a pintura animada), o mar e a Torre bebendo na
  abertura, a Cidade Branca na abertura e no diário, a Torre no diário e a fogueira na tela de dormir.
- **Letras:** Cinzel (entalhada) nos títulos, abas e menu; Alegreya Sans no texto, nos balões e nos avisos.
- **Abertura e diário do mundo:** o Novo jogo começa com seis quadros que contam como o mundo acabou (E continua, Esc
  pula). A aba **Mundo** do diário guarda páginas da história com pintura e texto; novas páginas se abrem ao ver um
  lugar (Posto 7, Ponto Final, Ossada, Salina, Ferrugem), ao conversar (Anselmo, Dimas, Kesh, Ishka, Irmã Vela, Mirela)
  e ao encontrar os bichos. As pinturas vêm do Muse: quem chegar entra em `arte/mundo/<nome>.jpg` e no
  `arte/mundo/lista.json`; enquanto não chega, a página usa um recorte da pintura do menu (`historia.js`).
- **Menu inicial com arte do Muse:** a pintura do pôr do sol com a Arca, a fumaça da Ferrugem e a Torre, e por cima,
  animado no jogo: o fogo da Torre com faíscas, o redemoinho de sal girando, fumaça saindo das chaminés, janelas da
  Arca acendendo, o sol respirando, estrelas e areia soprando, e a câmera chegando bem devagar. A escolha de raça mostra
  os retratos do Muse, e a aba do personagem mostra o seu. Os originais do Muse ficam em `docs/arte-muse/`; o pedido de
  artes está em `docs/design/2026-12-18-artes-para-o-muse.md`.
- **Dinheiro: as cunhas.** Plaquinhas de cobre cunhadas na Arca, com furo no meio para levar num cordão; o deserto
  inteiro aceita. A **sucata** virou um material: cata nos montes (de um a três pedaços), pesa na mochila e se vende
  em qualquer loja. A Zuleica pede cinco pedaços de sucata pelo cantil. Save v5 (o v4 converte a sucata em cunhas).
- **O Ponto Final cresceu:** muralha ao norte com o portal da estrada, ruas em grade, quarteirões de casas de vários
  tipos (adobe, chapa, sobrado de dois andares, casa branca de cúpula, galpão; só por fora), caixas d'água, palmeiras,
  lampiões nas ruas e moradores andando de esquina em esquina de dia (de noite vão para casa).
- **Lugares:** o poço (começo), o Posto 7 com o ônibus da Zuleica, a Cisterna da Dona Celeste com a barraca e a
  esteira, o acampamento dos bandidos com barraca, fogueira e a jaula do Sarko, a ossada gigante, o Posto da Ferrugem
  (o armeiro Mestre Ruço, dois guardas e o mural de contratos), a Pedreira ao norte, a Salina com crosta branca no
  sudoeste, trilhas com lampiões, 14 montes de sucata e calangos soltos pelo deserto.
- **O mapa é grande e quase vazio:** 40000 × 28000 pixels, com os lugares bem afastados uns dos outros (o mapa é desenhado numa planta menor e `estica()` dobra a distância entre os lugares, sem mexer no que cada um tem por dentro). O chão é
  pintado em pedaços de 512 só quando a câmera chega perto, aos poucos e adiante de quem anda.
- **O Ponto Final, a primeira cidade** (a sudeste, no fim da estrada velha que sai do Posto 7): praça com poço e
  fogueira, casas de barro e de chapa, muros, bandeirolas e lampiões.
  - **Bar A Última Gota:** a Tonha atende no balcão (cerveja de cacto, moringa de água, sopa de feijão-do-sal,
    espetinho, bolo de tâmara), conta **boatos** que apontam lugares e perigos (o procurado da vez, a lança da ossada,
    o cobre, as hienas da estrada, a Couraça, o cachorro da praça), aluga um catre nos fundos e aceita **pagar uma
    rodada** para o bar (uma vez por dia; melhora a fama com os moradores). Fregueses com histórias do mundo: o
    Velho Anselmo (a Arca e os de baixo), a Irmã Vela (a Torre e o rádio), o Dimas (desertor da Ferrugem), a Mirela
    (caravanas) e dois Escamados, o Kesh e a Ishka. Perto do bar, eles conversam em balões.
  - **Três barracas** (abertas das 6 às 21): a forja do Ferreiro Bento (armas, às vezes uma rara), as utilidades do
    Seu Lauro (lenha, pederneira, picareta, cantil, lampião, mochilas) e os panos da Dona Íris (roupas e armaduras).
  - **Roupas novas:** túnica de linho, bata bordada, manto de peregrino (com capa), sobretudo de viajante, brigantina
    de rebites, bombacha, calça de lona azul, sandálias, botas de cano alto, turbante, capuz de peregrino e óculos de
    areia. Cada uma muda o desenho do corpo (cor do pano; chapéus, capuz, óculos e capa são peças do Blender).
- **Duas raças:** no Novo jogo você escolhe **Humano** (dorme menos, aguenta a noite) ou **Escamado**, a gente-lagarto
  do sal (focinho, crista, olhos amarelos e cauda; o sol quase não seca a garganta, mas o fôlego volta devagar nas
  noites frias). O save guarda a raça.
- **Animais** (feitos no Blender, com andar, galope, bote, dano e queda; lutam pelas mesmas regras de todo mundo):
  - **Hienas-do-sal**, em bandos de três: de dia veem pouco, de noite rondam a estrada velha e riem no escuro.
    Cercam, recuam e dão o bote: bloquear ou rolar na hora salva. Deixam carne crua e couro. Voltam dois dias depois.
  - **A Couraça**, bicho do tamanho de uma casa, com placas na frente e chifre no focinho: investe e joga longe.
    Pela frente as placas seguram quase tudo; pelos lados e por trás ela é mole. Duas no mapa, longe da estrada.
  - **O Biscoito**, o cachorro magro da praça: dois pedaços de carne e ele vira seu. Segue você, late quando tem
    perigo perto, briga do seu lado e levanta depois da briga. Dá para mandar ficar e chamar de novo.
- **Construção, começando pela fogueira:** três lenhas (galho seco dos arbustos, uma vez por dia cada, ou o Seu
  Lauro vende) e uma pederneira. Use a pederneira na mochila, escolha o lugar e confirme. A fogueira dura umas oito
  horas (mais lenha, mais tempo), ilumina a noite e **assa carne** (calango ou carne de bicho, em sequência). Vai no
  save.
- **Ícones dos itens feitos no Blender** (`fazer_icones.py`): cada item tem o tamanho dele na grade da mochila, gira
  junto quando está deitado e aparece grande no detalhe. A aba do personagem mostra o equipamento em volta do
  boneco, barras de fome, sede, sono, carga e defesa, o corpo por partes e a fama.
- **Sombras do sol:** cada pessoa e cada coisa deita no chão a sombra da própria silhueta, para o lado contrário do
  sol: comprida de manhã e no fim da tarde, curta ao meio-dia, nenhuma à noite (interruptor nas Opções).
- **Norte do Sal Branco:** o Farol Tombado por dentro (a vista que risca o mapa, a lamparina que chama gente) e a Mina Funda (três andares, luz que gasta, o que nada debaixo do sal, o teto que cai). Código em `salnorte.js` e `fundo.js`, teste em `teste_salnorte.py`.
- **Dia e noite:** um dia dura 31 minutos de verdade (`relogio.js`): o dia claro, das 7h às 18h, passa em 18; o resto fica a 1 segundo por minuto. Cor do céu por hora, noite escura com a luz dos lampiões, da fogueira e do
  seu lampião de mão. Sol e lua num arco no canto mostram a hora sem número. Ar tremendo de calor perto do meio-dia.
- **Andar com peso:** o ritmo das pernas segue a distância andada (a passada foi medida no Blender, para cada direção),
  então o pé apoiado fica parado no chão em vez de escorregar. Cada passo deixa pegada (o vento apaga em pouco mais de
  um minuto), levanta areia e range; no sal, estala e a pegada fica clara. Frear a corrida espirra areia para a frente.
- **Golpes com impacto:** o peso da arma muda tudo: o zunido, o som do acerto, quanto o outro é empurrado, a parada no
  impacto e o tranco da câmera. O golpe deixa um rastro no ar (com a cor do efeito, nas armas raras), o sangue voa
  na direção do golpe e fica na areia onde cai, a pancada forte de clava levanta poeira em roda, quem cai levanta
  poeira com um baque. O bandido dá um brilho na arma quando começa um golpe (laranja no golpe forte): é a hora de
  aparar.
- **Mineração (pensada para não sobrar):**

  | Minério | Veios | Carga | Volta | Peso | Vale | Onde |
  |---|---|---|---|---|---|---|
  | Ferro | 7 | 4 | 1 por dia | 2,5 kg | 5 | Pedreira (norte, perto da Ferrugem), leste (perto dos bandidos), oeste (longe de tudo) |
  | Cobre | 3 | 3 | 1 a cada 2 dias | 2 kg | 13 | Perto da ossada e no canto nordeste |
  | Sal | 4 lajes | 5 | 1 por dia | 1,5 kg | 4 | A Salina, no sudoeste |

  Precisa de picareta (o Mestre Ruço vende). Cada pedaço leva umas batidas, gasta fôlego e faz barulho: bandidos de
  ronda vêm ver. O peso limita cada viagem. A venda rende metade do valor.
  Pelas contas, catar todos os montes rende umas 19 cunhas por dia (vendendo a sucata); minerar todos os veios e vender, uns 31, mas
  exige picareta, viagens longas carregando peso (a salina e o cobre ficam nos cantos) e risco (os bandidos
  ouvem). O melhor uso do minério é nos contratos do mural e na oficina, não na venda: é outra fonte, não
  uma mina de ouro. Na oficina do Mestre Ruço: refinar a arma da mão (Comum para Incomum: 3 de ferro e 8 cunhas;
  Incomum para Rara, com um efeito sorteado: 3 de ferro, 2 de cobre e 20 cunhas) e fazer flechas (1 de ferro dá 8).
  No mapa, os veios já vistos aparecem como pontos (apagados quando vazios).
- **O Sarko, companheiro (como no Kenshi):** um Escamado fugido da fila de sal das Correntes, preso numa jaula no acampamento do Brasa.
  Forçar o cadeado leva um tempo e faz barulho (com a picareta é mais rápido). Solto, ele anda um pouco atrás de você,
  luta do seu lado (bloqueia e rola também), carrega parte do peso (a sua carga aguenta mais com ele por perto) e
  recebe a melhor arma da sua mochila se você der. Os bandidos brigam com quem estiver mais perto, você ou ele. Quando
  cai, ele se levanta zonzo depois que a luta acaba. Dá para mandar esperar e chamar de novo. Ele comenta o que acontece num
  balão em cima da cabeça (luta, bandido derrubado, mineração, calango, sangue, noite chegando), de vez em quando.
- **O Joca, o segundo companheiro:** carregador da Guilda, preso no Covil do bando do pedágio, longe no sul. Dá para
  abrir a jaula de noite com a gazua, no ferro (faz barulho), derrubando o bando, ou pagando 180 cunhas se os bandidos
  já conhecem você. Ele e o Sarko andam juntos, cada um com corpo, mochila, treino e ordens próprios.
- **Calangos:** lagartos (feitos no Blender, 8 direções, correndo em rajadas) espalhados pelo deserto. Fogem quando
  você chega perto (de longe se estiver correndo, quase nada se vier agachado). Um golpe ou uma flecha pega; sobra
  carne crua, que mata pouca fome e pode virar a barriga. A Dona Celeste assa (uma cunha cada) e a fogueira do
  acampamento também assa, se você tiver coragem (ou qualquer fogueira que você montar). Voltam de manhã. Arte: `fazer_bichos.py`.
- **Os bandidos dormem de madrugada** (da meia-noite às cinco), sentados em volta da fogueira, roncando. O vigia não:
  anda em volta, vê longe e, se vir você, assobia e acorda todos. Dormindo,
  quase não veem nada: dá para passar, soltar o Sarko ou atacar (o golpe em quem dorme entra inteiro). Correr perto,
  minerar ou forçar o cadeado acorda quem estiver por perto.
- **Procura-se: Dente-de-Ferro (recompensa por cabeça, como no Kenshi):** um bandido de lança que anda sozinho pelas
  pedras do oeste, mais duro que os outros. O cartaz fica no mural. Derrubado, ele desmaia; dá para revistar e
  **carregar o corpo nas costas** (devagar, sem correr, sem golpear) até os guardas da Ferrugem: quarenta cunhas e
  fama. Se você demorar ou largar o corpo por aí, ele acorda e a briga recomeça. Entregue, fica preso para sempre, e
  dois dias depois o mural prega o próximo: o **Zé Faísca** (sabre, canto nordeste, cinquenta cunhas) e depois o
  **Rato do Sal** (arco, perto da salina, sessenta).
- **Mural de contratos (Ferrugem):** três serviços novos por dia, sorteados: levar sal à Zuleica ou à Dona Celeste,
  ferro, cobre ou carne seca ao Mestre Ruço, ou derrubar alguns bandidos (os que o Sarko derruba contam). Dá para
  carregar dois de cada vez. Pagam bem mais que vender a mesma coisa na loja e dão fama com quem pediu; é o que dá
  sentido ao minério sem deixar a mineração rica demais (são poucos por dia). Ficam no Diário. Na tela do jogo as
  quantidades aparecem por extenso.
- **Fama (em palavras, sem número):** na Ferrugem e entre os moradores do Posto e da Cisterna, de "Odiado" a "Amigo da
  casa". Sobe com tarefas e com cada bandido derrubado (até um limite), cai quando você é pego furtando ou quando a
  Zuleica desconfia. Muda o preço das lojas (até 15% para mais ou para menos), a conversa dos guardas, e com fama ruim
  o Mestre Ruço nem atende.
- **Furto à noite:** um caixote do Posto 7 e um da Ferrugem. Leva um tempo agachado mexendo, rende coisas da loja.
  No Posto não tem guarda, mas de manhã a Zuleica pode desconfiar. Na Ferrugem os guardas olham: de pé ou com o
  lampião aceso, eles veem de longe; pego, paga multa (metade das cunhas) e a fama cai.
- **Ferimentos por parte do corpo:** perna machucada manca (e muito machucada não deixa correr), tronco machucado
  faz o fôlego voltar devagar, cabeça machucada escurece as bordas da vista. Sara devagar com o tempo e bastante
  dormindo; a tala (Dona Celeste vende) segura a perna e ela sara bem mais rápido.
- **Música e som:** tudo sintetizado na hora, sem arquivo. Alaúde dedilhado de dia, flauta de bambu à noite, os dois
  numa escala do deserto (hijaz em ré), com frases que respiram e silêncios longos entre elas; na luta entra o
  tambor de moldura (ritmo maqsum), e com o Brasa, um ritmo mais pesado com um bordão grave. Efeitos em camadas: a
  areia range nos passos, a lâmina corta com chiado, o metal do bloqueio soa como metal de verdade, a picareta bate
  diferente no ferro, no cobre e no sal. Vento com rajadas e assobio, fogo estalando, grilos à noite. A música tem
  um interruptor nas Opções.
- **Zoom:** quatro níveis inteiros (a arte continua nítida). No controle, LT e RT; no zoom mais longe, o RT abre o mapa.
- **Luta no estilo Dark Souls:** cada golpe gasta fôlego e, depois de começado, vai até o fim. Apertar de novo na hora
  certa emenda o combo, e o golpe forte carrega se você segurar. Bloquear gasta fôlego e, se acabar, a guarda quebra.
  Bloquear bem na hora em que o golpe vai bater **apara**: o inimigo fica tonto e o próximo golpe é um contragolpe que
  tira muito. Rolar tem um instante em que nada pega. Travar a mira deixa você de frente para o inimigo. Inimigos
  levam golpes até perder o equilíbrio. Correndo, o golpe vira um **golpe de corrida**: um avanço longo e forte que cansa mais (os
  bandidos também usam). O chefe e os golpes fortes não param ao levar um golpe leve.
- **Armas** (cada uma com desenho e golpes próprios): faca, espada e sabre (combo de três cortes e corte forte por cima),
  lança (estocadas de longe), porrete e maça (pancadas lentas que quebram a guarda) e arco (segure para puxar a corda e
  solte para atirar; precisa de flechas).
- **Raridade e efeitos (como no Ilhéu):** armas Comuns, Incomuns (borda verde, mais dano), Raras (borda azul, mais
  dano e um efeito) e Lendárias (borda dourada). Efeitos: sangria, veneno, fogo (rolar no chão apaga), gelo (deixa
  lento) e raio (às vezes trava o alvo). Chefes sofrem metade. Bandidos às vezes carregam armas melhores, o Mestre Ruço
  põe uma ou duas peças especiais por dia na armaria e dá para achar uma faca boa nos montes de sucata.
- **Duas lendárias:** a **Brasa Viva** (a maça de fogo do Brasa, na primeira vez que você o revista) e a **Presa do
  Ossada** (uma lança envenenada escondida no meio dos ossos de um bicho de antes; a Dona Celeste conta a história).
- **Pelas costas:** quem não te viu leva o golpe inteiro (três vezes mais forte). Agachado, dá para chegar bem perto
  por trás sem ser notado.
- **Chapéus e armas nas costas:** o lenço de cabeça, o chapéu de aba e o capacete de sucata aparecem no boneco, e a
  arma guardada vai presa nas costas enquanto você anda.
- **Bandidos:** o de espada, o de porrete, o arqueiro (que se afasta e atira) e o **Brasa**, o chefe de maça e
  capacete. Ele chega com um cartaz com o nome; na metade da vida se enfurece (a maça pega fogo e ele bate mais
  rápido). O último golpe da luta sai em câmera lenta. Eles rodeiam, atacam em sequência, bloqueiam ou rolam para longe dos seus golpes e fogem quando
  estão mal. Te veem menos de noite e com você agachado; mais se o seu lampião estiver aceso no escuro. Derrubado por
  eles, você acorda na trilha sem as cunhas e sem comida (roubado). Bandido caído dá para revistar.
- **Menu do personagem** (Tab ou Select), com abas: Personagem (o boneco girando com a roupa e a arma, e como está o
  corpo, sem atributos), Inventário, Mapa, Diário e Controles.
- **Inventário em grade, no estilo do Kenshi:** cada item ocupa um tamanho e tem peso. Pegue, solte, gire, use, vista e
  largue no chão. Espaços do corpo: mão, segunda arma, cabeça, tronco, pernas, pés e mochila (mochila maior = grade
  maior e mais carga). Roupa protege a parte do corpo e muda a cor do desenho. Peso demais deixa lento.
- **Lojas lado a lado:** a sua mochila de um lado e a loja do outro. Arraste para comprar ou vender. A Zuleica, a
  Dona Celeste e o Mestre Ruço (armas e armaduras) vendem coisas diferentes.
- **Corpo:** fome, sede, sono e fôlego em barras sem números, que só aparecem quando apertam. Vida, sangramento
  (pinga sangue na areia) e enfaixar com trapos. Sem água você desmaia; com sono demais cai no sono onde estiver.
- **Gente com rotina:** a Zuleica e a Dona Celeste trabalham das 6 às 20 e somem à noite; a Dona Celeste anda entre a
  barraca, a torneira e os caixotes. Os bandidos rondam de dia e sentam na fogueira à noite.
- **Conversas com escolhas e tarefas:** o cantil da Zuleica, a caixa de ferramentas roubada, a engrenagem da Dona
  Celeste e o Brasa (do Mestre Ruço), anotadas no Diário.
- **Dormir:** na esteira da cisterna (paga ou de graça depois da engrenagem) ou em qualquer lugar quando o sono
  apertar, com risco de ser roubado perto do acampamento. De manhã os montes voltam e os bandidos se levantam.
- **Saves** com número de versão (`SAVE_V` e `MIGRA` em `salvar.js`, hoje na versão 3, que guarda a raridade das
  armas e as lendárias achadas; os saves antigos são convertidos),
  3 espaços, exportar e importar como texto. **Opções** com um interruptor para cada efeito e contador de fps.

| | Teclado e mouse | Controle de Xbox |
|---|---|---|
| Andar | WASD, setas ou clique | Analógico ou direcional |
| Correr | Shift | B (segurar) |
| Rolar | Espaço | B (um toque) |
| Golpe (combo) | J ou clique | A |
| Golpe forte (segurar carrega) | K | X |
| Arco (segurar puxa, soltar atira) | J | A |
| Bloquear (na hora certa, apara) | L ou botão direito | RB (segurar) |
| Travar a mira | Q ou botão do meio | R3 |
| Agachar | Ctrl ou C | LB |
| Usar: catar, minerar, falar, furtar, carregar e largar um corpo | E ou clique | Y |
| Golpe de corrida | J correndo | A correndo |
| Zoom | X e Z, ou a roda do mouse | LT e RT |
| Menu do personagem | Tab ou I | Select |
| Mapa | M | RT no zoom mais longe |
| Minerar (com picareta na mochila) | E perto do veio | Y perto do veio |
| Pausa | Esc | Start |
| Contador de fps | F3 | |

No inventário: Enter ou clique pega e solta, U ou botão direito usa, veste, compra ou vende, G larga no chão, R gira,
Q e E trocam de aba (no controle: A pega, X usa, Y larga, RT gira, LB e RB trocam de aba, B fecha).

## Arquivos
- `jogo.js`: estado, relógio, jogador, luta, bandidos, moradores, conversas, menus, saves e desenho.
- `mundo.js`: lugares, peças, chão de areia pintado pixel a pixel, colisão e o que já foi descoberto.
- `painel.js`: o menu do personagem (abas, inventário em grade, troca com a loja).
- `itens.js`: itens, armas, roupas, mochilas, a grade e as lojas.
- `entrada.js`, `som.js`, `salvar.js`: controles, sons feitos na hora, saves.
- As armas na mão vêm de `experimentos/sprite-detalhado/armas/` (uma camada por arma, desenhada por cima do corpo).
  `armas/extras.png` tem os chapéus e as armas nas costas, um desenho por direção, e `extras.json` diz onde fica a
  cabeça e o meio das costas em cada quadro, para o jogo mover a peça junto.
- `fazer_cenario.py`: monta no Blender as peças (pedras, sal, arbusto, sucata, poço, barril, caixote, ônibus,
  barraca, fogueira, lampião, cisterna, ossada, caixa de ferramentas, esteira, veios de ferro e de cobre, laje de sal,
  jaula fechada e aberta, mural) e converte em pixel art com o mesmo processo do andarilho. Grava `arte/<peça>.png` e
  `arte/cenario.json`.
- `fazer_bichos.py`: o calango, em 8 direções, parado e correndo (`arte/calango.png` e `.json`).
- `fazer_feras.py`: os animais de quatro patas (cachorro, hiena-do-sal e Couraça) num esqueleto só, com proporções
  e peças de cada um; 8 direções, parado, passo, galope, bote, dano e caído (`arte/<bicho>.png` e `.json`).
- `fazer_icones.py`: os ícones dos itens, um modelo 3D por item, do tamanho do item na grade (`arte/icones/`).
- Cidade: `casa_barro`, `casa_chapa`, `mesa_bar`, `muro_barro`, `bandeirola`, e o bar e as barracas partidos em
  fundo e frente (`bar_fundo`, `bar_frente`, `barraca_*_fundo`, `barraca_*_frente`), para quem atende ficar entre
  as duas partes. No jogo, `ordem` diz em que altura cada parte entra no desenho.
- `arte/escamado_nu.png` e `../sprite-detalhado/nu/andarilho.png` (com o `.json` de cada): o jogador em camadas, feito
  com `--camadas`: o corpo sem roupa (descalço, sem camisa, sem mochila) e cada peça à parte (trapo, calça, botas,
  camisa, mochila), cada quadro recortado num atlas. O jogo (`folhaDoJogador` em `jogo.js`) troca as cores e desenha
  só as camadas do que está vestido.
- `arte/escamado.png`: a raça Escamada, feita pelo script do andarilho com `arte/cores_escamado.json` (a cor
  `escamas` liga a cabeça de lagarto, a crista e a cauda).
- Carimbo de versão: todos os `import`, as imagens e o `index.html` levam `?v=N`; a cada publicação o número sobe,
  para o navegador não misturar arquivo velho com novo.
- `arte/zuleica.png`, `arte/celeste.png`, `arte/bandido.png`: feitas pelo script do andarilho com as cores de
  `arte/cores_*.json` (o bandido tem lenço no rosto). A roupa, os guardas e a gente da cidade trocam as cores do
  desenho na hora (todas as folhas guardam a paleta).
- `teste_mvp.py`: o teste completo (Playwright). `prints/`: fotos do jogo.

Para gerar a arte de novo (uma hora ou mais na CPU):

    python3 experimentos/sprite-detalhado/fazer_sprite.py --grande
    python3 experimentos/sprite-detalhado/fazer_sprite.py --armas --grande
    python3 experimentos/sprite-detalhado/fazer_sprite.py --extras
    python3 experimentos/sprite-detalhado/fazer_sprite.py --paleta=experimentos/mvp-deserto/arte/cores_bandido.json --saida=experimentos/mvp-deserto/arte/bandido
    python3 experimentos/sprite-detalhado/fazer_sprite.py --paleta=experimentos/mvp-deserto/arte/cores_zuleica.json --saida=experimentos/mvp-deserto/arte/zuleica
    python3 experimentos/sprite-detalhado/fazer_sprite.py --paleta=experimentos/mvp-deserto/arte/cores_celeste.json --saida=experimentos/mvp-deserto/arte/celeste
    python3 experimentos/sprite-detalhado/fazer_sprite.py --paleta=experimentos/mvp-deserto/arte/cores_escamado.json --saida=experimentos/mvp-deserto/arte/escamado
    python3 experimentos/sprite-detalhado/fazer_sprite.py --camadas --saida=experimentos/sprite-detalhado/nu/andarilho
    python3 experimentos/sprite-detalhado/fazer_sprite.py --camadas --paleta=experimentos/mvp-deserto/arte/cores_escamado.json --saida=experimentos/mvp-deserto/arte/escamado_nu
    python3 experimentos/sprite-detalhado/fazer_sprite.py --camadas --amostras=24 --quais-camadas=colete,jaqueta,placas,tunica,sobretudo,grevas --saida=experimentos/sprite-detalhado/nu/andarilho_roupas
    python3 experimentos/sprite-detalhado/fazer_sprite.py --camadas --amostras=24 --quais-camadas=colete,jaqueta,placas,tunica,sobretudo,grevas --paleta=experimentos/mvp-deserto/arte/cores_escamado.json --saida=experimentos/mvp-deserto/arte/escamado_roupas
    python3 experimentos/sprite-detalhado/fazer_sprite.py --camadas --amostras=24 --quais-camadas=base,trapo,calca,colete,jaqueta,placas,tunica,sobretudo,grevas --paleta=experimentos/mvp-deserto/arte/cores_casco.json --saida=experimentos/mvp-deserto/arte/casco_roupas
    python3 experimentos/mvp-deserto/fazer_cenario.py
    python3 experimentos/mvp-deserto/fazer_bichos.py
    python3 experimentos/mvp-deserto/fazer_feras.py
    python3 experimentos/mvp-deserto/fazer_icones.py

Para testar: `python3 experimentos/mvp-deserto/teste_mvp.py` (com o servidor ligado).
