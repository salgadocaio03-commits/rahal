# Rahal: documento de design

Escrito em 16/12/2026, a partir da conversa com o Caio (dono do projeto). Este documento é para **outro Claude construir o jogo sem precisar perguntar nada ao Caio**. Onde uma decisão foi minha (e não dele), está marcado como **[decisão do redator]**: quem constrói pode mudar essas, explicando o porquê.

> **"O mundo vive sem mim, e sou apenas mais um nesse mundo."** (o Caio, definindo o jogo)

*Rahal* (árabe, رحّال) quer dizer "o que vive viajando", o andarilho do deserto. O nome segue a mesma lógica de *Kenshi* ("espadachim" em japonês): uma palavra de outra língua que diz quem você é.

---

## 1. Quem é o Caio e como trabalhar com ele

- Projeto pessoal, para se divertir e aprender. Não é produto para vender.
- **Responda sempre em português do Brasil.** Os textos do jogo também são em português do Brasil.
- **Nunca use a palavra "SaaS".**
- Ele **não usa terminal**. Entregue tudo pronto (um link para jogar) e explique em linguagem simples, sem jargão.
- Ele joga **no controle de Xbox**, às vezes no teclado. Tudo precisa funcionar bem no controle.
- **Nada está pronto sem verificação explícita:** rode o jogo de verdade (Playwright), confira zero erros de console e 60 fps, e diga o que foi testado e o que não foi.
- **Antes de começar cada fase grande, mostre um resumo do que vai construir e espere a aprovação dele.** Correções pequenas podem ir direto.
- Ideias que ele não pediu vão para um **Backlog** no `CLAUDE.md` do repositório novo, sem ser construídas.
- Feedback antigo que continua valendo: **ele quase não constrói** (nada importante pode depender de construir), quer **armas e ferramentas aparecendo aos poucos**, quer **menus bem organizados**, e gosta de **cidade como respiro, de pescar e de contemplar**.

## 2. O que é o jogo e por quê

Este é um **jogo novo**, e não uma versão do *Ilhéu* (o jogo anterior dele, em `salgadocaio03-commits/ilheu`). O Ilhéu foi nascendo aos poucos. Quando o Caio viu o protótipo da "Terra Firme" em escala grande (`docs/prototipos/terra-firme-escala.html` no repositório do Ilhéu, publicado como artefato), disse que **aquilo era o que ele queria desde o começo, principalmente no visual**. O Rahal é esse jogo.

Um RPG sandbox de **um personagem só**, num mundo pós-apocalíptico de deserto, com sal e ferrugem de uma civilização antiga, visto de cima, em pixel art. Referência principal de mecânicas: **Kenshi**. Referência de escala e detalhe: **Project Zomboid**. **Hades não é mais referência** (o Caio pediu para tirar).

### O que prende o Caio (nas palavras dele, organizadas)
1. **Progressão lenta que recompensa.** Você é fraco por muito tempo e fica forte *fazendo as coisas*: minerar demora, carregar muito deixa você lento, e é justamente isso que te fortalece.
2. **Mundo imersivo e imprevisível.** Contam mais os personagens e o mundo do que a história em si.
3. **O inalcançável no horizonte.** Saber que existe uma cidade, um vilão ou uma facção que hoje você não consegue enfrentar nem alcançar. Só de existir, aquilo já dá um motivo para crescer.
4. **Combate e itens:** mochila, compra e venda, comércio, achar coisa rara.
5. **Dureza real:** perder a perna e se arrastar até curar, ou perder de vez e comprar uma perna mecânica.

### Regra central do mundo
**O mundo não se ajusta a você.** Nada escala com o nível do jogador. A arma boa custa o mesmo no dia 1 e no dia 100. O guarda da Arca é forte desde sempre. A criatura grande do deserto te destrói no começo, e a resposta certa é fugir. Só o jogador muda, e é isso que dá a satisfação de voltar ao lugar de onde teve que fugir.

### Metas
- Sensação de ser "apenas mais um": o mundo funciona sozinho (caravanas, facções, moradores com rotina).
- Progressão lenta, sentida no corpo do personagem.
- Perigo legível: dá para perceber que algo é forte demais **antes** de lutar.
- Cidades como respiro: mercado, bar, pescar, contemplar.

### Não metas
- **Grupo de personagens:** um personagem só na jornada principal. (Depois, talvez, gente trabalhando para você ou um ajudante contratado por um tempo: fica no Backlog.)
- Poderes, magias, especiais, barras de Fúria, bênçãos, efeitos mágicos nas armas (fogo, veneno etc.).
- Muitos chefes. Há **personagens fortes com nome**, não chefes com barra gigante e fases.
- Construção de base peça por peça.
- Visão isométrica.

### Antimetas (o que faria o jogo fracassar mesmo funcionando)
- Inimigos que ficam mais fortes junto com você (quebra a regra central).
- Números voando na tela, barra de nível, "+10 XP": o mundo deve parecer um lugar, não uma planilha.
- Morrer e carregar o save como resposta normal à derrota.
- Dureza que vira chatice: a sede e a fome não podem dominar o jogo.
- Combate em que o reflexo do jogador compensa qualquer diferença de força (aí ninguém precisa fugir).

---

## 3. Decisões já tomadas com o Caio

| Assunto | Decisão |
|---|---|
| Personagem | Um só, sem grupo na jornada principal |
| Derrota | **Caminho B:** você cai desacordado e acorda depois; o mundo decide o que aconteceu (ver §6.4). Morte de verdade só em casos extremos |
| Combate | **Caminho C:** controle direto (andar, atacar, bloquear, esquivar, mirar a parte do corpo), mas os atributos pesam muito; reflexo não cobre uma diferença grande de força |
| Vista | **De cima**, como no protótipo (não isométrica), com zoom bem aberto (4 níveis + mapa) |
| Inalcançável | **Os três:** a Arca, o Senhor da Ferrugem e a Torre, ligados pelo rádio (ver §5) |
| Progressão | Sem nível nem pontos: atributos e habilidades sobem com o uso |
| Furtividade e roubo | Entram |
| Sede e calor | Entram, de forma leve |
| Animal de carga | Entra (só carrega, pode morrer, precisa comer) |
| Base | Comprada, não construída (cama alugada → barraco → casa) |
| Começo | **Começo único:** fuga da mina de sal. Começos à escolha ficam para depois |
| Conversas | Frases curtas para a maioria; **conversas com escolhas** nos personagens importantes |
| Construção | Em 5 fases; a Fase 1 é a primeira coisa construída (ver §8) |
| Tecnologia | **Caminho B:** JavaScript no navegador com PixiJS (desenho pela placa de vídeo) (ver §9) |
| Nome | **Rahal** |

---

## 4. Visual

### Referência visual obrigatória
O protótipo `docs/prototipos/terra-firme-escala.html` (repositório do Ilhéu) é **a régua do visual**. Leia o código. O que está nele e deve continuar:
- tile de 32 px; pessoas com cerca de 64 px de altura, desenhadas por esqueleto (membros com articulações), o que permite mancar, braço na tipoia e se arrastar;
- **contorno escuro** colorido em tudo; cores presas numa paleta limitada; desenho liso cortado em pixel ("crisp");
- chão desenhado por pixel: sal com rachaduras (células de Voronoi), areia com ondulações, cascalho, asfalto rachado com faixa amarela, concreto;
- **sombras projetadas numa camada só**, compridas e na diagonal, tingidas de marrom;
- vento com poeira em riscos, bolas de feno, insetos;
- telhado que some quando você entra; objetos altos ficam transparentes quando você passa atrás;
- título do lugar ao chegar ("Planície de Sal / Posto 7, à beira da estrada velha").

### Referências que o Caio mandou
As imagens estão em `docs/rahal/referencias/` (repositório do Ilhéu); **copie a pasta para o repositório novo e olhe todas antes de desenhar**:
01 cidade de naves empilhadas · 02 torres tortas com fogo · 03 ossada gigante roxa · 04 mão de pedra com acampamento · 05 posto de gasolina virado entreposto · 06 prédios em ruína ao longe · 07 mercado de barro · 08 oásis com cachoeira e pescador · 09 praça com árvore enorme · 10 rua de mercado com tecidos · 11 favela vertical de zinco · 12 cidade engolida pela selva · 13 pousada de caravana · 14 fortaleza na montanha · 15 vila de barro em pixel (isométrica: vale o detalhe, não o ângulo) · 16 caravana de camelos · 17 cidade do Project Zomboid · 18 base militar e objetos em pixel · 19 tela-conceito do Project Zomboid (mochila, atributos, corpo).

Resumo do que se tira de cada grupo:
1. **Gigantes no horizonte:** cidade de naves empilhadas, torres tortas com fogo no topo, ossada gigante, mão de pedra com acampamento embaixo, prédios em ruína ao longe. Coisas enormes e antigas, **visíveis de longe**.
2. **Vida sobre os restos:** posto de gasolina que virou entreposto (ônibus como loja, lonas, tambores, pneus), pousada de caravana de barro, fortaleza na montanha, caravana de camelos.
3. **Cidades quentes como respiro:** mercado de barro com tecidos coloridos, praça com uma árvore enorme no meio, oásis com cachoeira e alguém pescando.
4. **Segunda região, verde:** favela vertical de zinco e cidade engolida pela selva (Fase 4).
5. **Detalhe do Project Zomboid:** interiores mobiliados, muitos objetos, densidade.

Duas paletas: **laranja forte com céu azul** (calor, aventura) e **poeirenta e pálida** (melancolia, vazio). Usar as duas, por região, hora do dia e tempo.

### Gigantes no horizonte (vista de cima)
Como a vista é de cima, os gigantes (Arca, fumaça da Ferrugem, Torre) **não podem depender de um céu**. **[decisão do redator]** Proposta: (a) silhuetas na **borda da tela**, na direção real do lugar, desenhadas como uma faixa de horizonte que aparece no zoom longe e em mirantes; (b) sinais no chão que apontam (fumaça subindo vista de cima com sombra comprida, o brilho da Torre à noite, a sombra imensa da Arca quando você chega perto); (c) **mirantes**: lugares altos onde, ao interagir, aparece uma cena pintada de lado (como as referências) mostrando o horizonte. O Caio já gostava dessa ideia de "cena pintada no mirante" no Ilhéu. Quem constrói pode escolher a combinação, mas **o jogador precisa ver os três gigantes desde a primeira hora**.

### Zoom
4 níveis fixos (pixel art fica borrada em tamanhos fracionados):
- **Perto:** como o "perto" do protótipo (luta, cidade, interiores);
- **Médio:** como o "longe" do protótipo (viagem normal);
- **Longe:** cerca de 4× a área do médio; pessoas pequenas, região à volta visível; desenha versões simplificadas para manter 60 fps;
- **Mapa:** tela à parte, desenhada como mapa de papel, mostrando só o que foi descoberto.

Troca no gatilho/botão do controle e na roda do mouse, com transição suave.

### Efeitos pela placa de vídeo (o motivo de usar PixiJS)
Luz de lampião e fogueira de verdade à noite (escuridão com luzes que recortam), ar tremendo de calor ao meio-dia, tempestade de sal cobrindo a tela, sombra de nuvens passando, cor do dia mudando com a hora (amanhecer rosado, meio-dia branco, entardecer dourado, noite azul). Cada efeito precisa de **interruptor nas Opções** e de medida de fps.

---

## 5. O mundo

Mundo **grande e vazio, mas cheio de coisas para achar**. Desertos, cidades grandes e pequenas, comércio ativo entre elas.

### Os três gigantes (ligados pelo rádio)
O jogador acha um **rádio velho** na fuga da mina. Ele chia. A voz vem da Arca, fala da Torre, e o Senhor da Ferrugem quer o mesmo que ela. **[decisão do redator]** O que exatamente eles querem fica em aberto para a Fase 5; as fases anteriores só dão pistas, sem fechar o mistério.

1. **A Arca (cidade, meio do jogo, vencida com dinheiro e reputação).** Cidade feita de naves antigas empilhadas, vista de qualquer canto. Dentro: os ricos, água limpa, médicos de verdade, membros mecânicos de qualidade. Embaixo: **Os de Baixo**, a favela vertical de zinco. Para entrar é preciso um passe: comprado caro, ganho com reputação ou falsificado. *Por que ir:* é o único lugar que conserta de verdade um corpo destruído, e a voz do rádio vem de lá.
2. **O Senhor da Ferrugem (vilão, ameaça que cresce o jogo todo, enfrentada com combate).** Senhor da guerra cujo exército, **a Ferrugem**, se espalha pelo mapa com o tempo: vilas caem e viram postos dele, estradas ficam perigosas. Fortaleza numa região de cinza escura. É o lado Tolkien (a sombra que cresce), sem nada medieval. *Por que ir:* ele destruiu o lugar de onde você veio, e o mundo piora se ninguém agir.
3. **A Torre que chama (mistério, final, vencida com exploração e resistência).** Torre antiga com fogo no topo, no meio de uma tempestade de sal que nunca para. Ninguém que foi voltou. *Por que ir:* curiosidade, e a voz no rádio diz o seu nome. *O que barra:* calor, tempestade, criaturas, água.

### Facções (cada uma com reputação própria com o jogador)
- **Cidades do sal:** comerciantes e vilas livres (ex.: Posto 7). Neutras; querem estradas seguras.
- **A Arca:** elite e guardas fortes e arrogantes.
- **Os de Baixo:** pobres e espertos; mercado negro; falsificadores de passe.
- **A Ferrugem:** exército do Senhor da Ferrugem; avança com o tempo.
- **As Correntes:** caçadores de escravos de quem você fugiu; **lembram de você**.
- **Guilda das Caravanas:** mercadores que cruzam o deserto e contratam escolta.
- **Peregrinos da Torre:** seita que acha a Torre sagrada e o rádio a voz de algo.
- Bandidos famintos e criaturas: sem facção, apenas perigo.

### Pessoas vivas
- Moradores com **rotina** (trabalham, comem, dormem, vão ao bar).
- **Memória:** lembram do que você fez ("você é o que fugiu da mina?", "da última vez você não pagou"). **[decisão do redator]** Guardar um pequeno registro de fatos por pessoa importante e por facção, não uma simulação de memória completa.
- **Personagens fortes com nome** que andam pelo mundo (o campeão da arena, o caçador da Arca, o tenente da Ferrugem): pessoas com equipamento e atributos altos, **não chefes com fases**.
- **Boatos** nos bares apontam lugares, tesouros e ataques da Ferrugem.
- **Simulação fora da tela:** caravanas, patrulhas e o avanço da Ferrugem acontecem mesmo longe do jogador, num cálculo leve (sem desenhar). **[decisão do redator]** Fora de um raio perto do jogador, as entidades andam por um grafo de estradas e lugares em passos de tempo grandes; dentro do raio, viram entidades completas.

### Conversas
- A maioria das pessoas fala frases curtas (balão sobre a cabeça, como no protótipo).
- **Personagens importantes** têm conversas com **escolhas de resposta** que mudam reputação, abrem caminhos e podem fazer de um inimigo um aliado. Retrato na conversa.
- Tom: sombrio, seco, com humor de quem sobrevive. Sem tema medieval.

### Regiões
- **Fase 1:** Planície de Sal e dunas em volta da mina e do Posto 7.
- Depois: estradas entre cidades, região de cinza da Ferrugem, a Arca e Os de Baixo, **uma região verde** (cidade engolida pela selva), a tempestade de sal da Torre.
- **[decisão do redator]** Tamanho final alvo: algo como 10 a 15 minutos para atravessar o mapa de ponta a ponta andando (meta antiga do Caio para a Terra Firme). A Fase 1 ocupa uma fração disso, mas o código do mapa já nasce pensando no tamanho final (pedaços, ver §9).

---

## 6. Sistemas

### 6.1 Combate (caminho C)
- Controle direto: andar, golpe, golpe forte, bloquear, esquivar, correr.
- **Mirar a parte do corpo:** golpe alto (cabeça), médio (tronco, o padrão) e baixo (pernas). **[decisão do redator]** Escolha pela direção do analógico direito (ou de uma tecla) no momento do golpe; o golpe médio sai sem escolher nada.
- **Os atributos pesam muito:** a habilidade com a arma decide a chance de acertar, a velocidade e o dano; o bloqueio decide quanto do golpe passa; o fôlego limita quantos golpes, esquivas e bloqueios você aguenta. Um personagem fraco erra, bate fraco, cansa rápido e bloqueia mal.
- **Diferença grande de força não se cobre com reflexo.** **[decisão do redator]** Por exemplo: golpe de quem tem habilidade muito maior atravessa parte do bloqueio e quebra a guarda; esquiva perfeita contra alguém muito mais rápido só reduz o dano.
- Golpe acerta uma parte do corpo (§6.3). Armadura da parte reduz o dano.
- **Ler o perigo antes de lutar:** tamanho, postura, equipamento à mostra, e um comentário do personagem ao se aproximar ("esse aí é demais para mim"). **Sem números de nível na tela.**
- **Fugir é uma habilidade:** correr gasta fôlego, peso atrasa, alguns bichos desistem quando você sai do território deles.
- Feedback de golpe (faísca, tremida leve da tela, som) sem exagero; nada de câmera lenta dramática ou números grandes voando. **[decisão do redator]** Um número pequeno de dano pode existir como opção desligada por padrão.
- Armas sem efeitos mágicos: diferença por tipo (lâmina, pesada, lança, disparo), material, peso, alcance, velocidade e qualidade.

### 6.2 Progressão por uso
Sem nível nem pontos para distribuir.

**Atributos** (sobem devagar e mudam tudo):
- **Força:** sobe carregando peso e batendo com arma pesada. Dá dano e kg na mochila.
- **Agilidade:** sobe correndo, esquivando e lutando com arma leve. Dá velocidade e ataques mais rápidos.
- **Resistência:** sobe levando golpe, apanhando e até sendo nocauteado. Dá vida, fôlego e menos sangramento.

**Habilidades** (cada uma sobe com o próprio uso):
- *Luta:* lâminas, pesadas, lanças, disparo, bloqueio, esquiva.
- *Corpo:* atletismo, primeiros-socorros.
- *Mundo:* coleta (minerar, cortar, catar sucata), comércio, furtividade, roubo.
- *Calma:* pescar, cozinhar, consertar.

**Regras:**
- **Treina mais rápido quem enfrenta alguém mais forte.** Contra alguém fraco, quase nada.
- **Apanhar também ensina:** perder para alguém muito mais forte sobe bastante a Resistência.
- **Lenta:** um atributo leva dezenas de horas para chegar ao topo; os primeiros pontos vêm rápido, para o jogador sentir mudança logo.
- **Sem números na tela durante o jogo.** Valores só na ficha do personagem; "subiu Força" aparece como aviso discreto no canto.
- **[decisão do redator]** Escala de 1 a 100 por atributo e habilidade, com curva que desacelera; quem constrói ajusta os números jogando.

### 6.3 Corpo
- Partes: **cabeça, tronco, braço esquerdo, braço direito, perna esquerda, perna direita**, cada uma com vida própria.
- **Ferida:** funciona pior. Perna manca; braço bate fraco e bloqueia mal; tronco cansa; cabeça escurece a vista.
- **Inutilizada** (vida da parte zerada): a perna não sustenta, e com as duas assim **você se arrasta**; o braço solta a arma. Volta devagar com descanso e tratamento.
- **Perdida de vez:** só se já estiver inutilizada e levar um golpe muito forte, ou por mordida de bicho com você caído. Rara, mas acontece. O desenho mostra a falta (o esqueleto do protótipo permite).
- **Sangramento:** golpes cortantes abrem feridas que sangram até enfaixar. Sangrar desacordado e sozinho é o jeito mais comum de morrer de verdade.
- **Tratamento:** bandagem estanca; tala segura osso; kit médico cura mais rápido; clínica da cidade cuida por dinheiro.
- **Membros mecânicos:** comprados em lojas especiais ou na Arca, em níveis (sucata, comum, bom, da Arca). Um bom pode ser melhor que o original e custa uma fortuna. (Fase 3.)
- Animações obrigatórias: mancar, braço na tipoia, se arrastar no chão, cair, levantar.

### 6.4 Derrota (caminho B)
Quando a vida do tronco ou da cabeça zera, ou o sangue acaba, você **cai desacordado**. O tempo passa e você acorda; o que encontra depende de **quem te derrubou e de onde você caiu**:
- **Bandidos:** levam parte da mochila e te deixam ali.
- **Correntes:** te levam acorrentado de volta à mina; fugir de novo vira uma aventura.
- **Um estranho** te arrasta até uma clínica, e você acorda **devendo** dinheiro a ele.
- **Bichos** comem um pedaço e vão embora: você pode acordar sem um membro.
- **Ninguém:** você acorda ferido e se arrasta até um abrigo.

**Morte de verdade** só em casos extremos (por exemplo, sangrando desacordado sem ninguém por muito tempo, ou continuar sendo atacado depois de caído por algo que mata). Ao morrer: **[decisão do redator]** o save daquele espaço acaba (estilo Kenshi), com aviso claro nas Opções; uma opção "Modo tranquilo" faz você nunca morrer de vez (só perde coisas e membros).

**Fase 1 tem pelo menos 3 desfechos:** roubado por bandidos, levado de volta à mina pelas Correntes, acordar sozinho ferido.

### 6.5 Sobrevivência
- **Fome:** comer cura devagar; passar fome enfraquece.
- **Sede (leve):** o cantil dura bastante, água é barata nas cidades, poços e oásis existem. Só aperta nas travessias longas. Água é mercadoria.
- **Calor:** o meio-dia cansa mais rápido; roupas e sombra ajudam.
- **Sono:** cama alugada ou saco de dormir cura mais rápido; dormir no deserto é arriscado (pode ser atacado).
- Nunca deve virar chatice: as barras só aparecem no HUD quando começam a importar.

### 6.6 Itens, mochila e comércio
- **Moeda: sucata.** ("Isso custa 300 de sucata.")
- **Mochila em grade com peso**, como no Ilhéu (v0.7): itens têm tamanho e peso; peso deixa mais lento; mochilas maiores se compram. Ver `js/v7.js` e `docs/superpowers/specs/2026-12-06-mochila-design.md` no Ilhéu como referência de regras, **não de código**.
- **Equipamento:** arma 1, arma 2, mochila, e armadura por partes (cabeça, tronco, pernas, pés), protegendo a parte certa do corpo. Ver `js/v9.js` do Ilhéu como referência.
- **Qualidade em vez de raridade colorida:** sucata, comum, boa, excelente, obra-prima. Obra-prima custa o preço de uma casa.
- **Desgaste:** armas e armaduras gastam; consertar (habilidade ou ferreiro).
- **Peças únicas com nome** (ex.: "o facão do Caçador da Arca"), escondidas em ruínas ou com os personagens fortes.
- **Preço por cidade:** água barata no oásis e cara no sal; metal barato perto das minas. Comprar num lugar e vender em outro é um jeito real de enriquecer. (Fase 2.)
- **Preços mudam com o que acontece:** vila tomada → comida cara na região; caravana atacada → falta mercadoria no destino. (Fase 2/3.)
- **Caravanas** andam pelas estradas; dá para segui-las como proteção ou assaltá-las. (Fase 2.)
- **Animal de carga:** besta do deserto que segue você com uma mochila grande; não luta; pode ser atacado e morrer; precisa de comida. (Fase 2.)
- **Fabricar:** opcional, do meio do jogo para frente: consertar, bandagem, cozinhar, forjar numa bancada alugada ou na sua casa. Nada importante depende disso.
- Troca com loja ou baú: mochila e outro lado em grade, lado a lado, como no Ilhéu (`js/ui7.js`); no controle, um botão passa o item direto para o outro lado.

### 6.7 Furtividade e roubo
- Inimigos e moradores **veem ou não** você: cone de visão, barulho (correr faz barulho, agachado não), escuro da noite.
- Agachar e andar escondido; **ataque pelas costas** em quem não te viu (nocaute ou golpe forte).
- **Roubar:** bolsos, baús e lojas; baús trancados pedem habilidade de roubo. Ser pego gera perseguição, multa, cadeia ou briga, conforme a facção, e baixa a reputação.
- (Fase 2.)

### 6.8 Lugar seu (sem construir)
- Começa com **cama alugada** numa pousada (por noite, baú pequeno).
- Depois **comprar um barraco** numa vila ou cidade (baú grande, cama, bancada, estábulo para o animal).
- Mais tarde, casa maior ou um posto abandonado reformado, pagando para outros fazerem o serviço.
- Um lugar seu numa região tomada pela Ferrugem pode ser invadido.
- (Cama alugada na Fase 1; comprar a partir da Fase 2.)

### 6.9 Calma
Cidades como respiro: mercado, bar, conversas, **pescar** (oásis, poços fundos, Fase 2 em diante) e contemplar (mirantes com cena pintada). **[decisão do redator]** A pesca pode reaproveitar as ideias da pesca do Ilhéu (`js/fish.js`: espécies com jeitos de brigar), adaptadas.

### 6.10 Opções e save
- Opções: volumes (música, efeitos, ambiente), vibração do controle, cada efeito visual pesado com interruptor, "Modo tranquilo", controles remapeáveis.
- Save no `localStorage`, **com número de versão desde o primeiro dia** e conversão de versões antigas (o Ilhéu sofreu com isso). 3 espaços. Exportar e importar save como texto (o Caio usa isso).

---

## 7. Começo do jogo
Você acorda **acorrentado numa mina de sal**, escravo das Correntes. Um desabamento abre uma fresta; você foge só com a roupa do corpo e **um rádio velho** que estava no bolso de um morto. Lá fora: o deserto, o **Posto 7** a meio dia de caminhada, e os três gigantes no horizonte (a Arca, a fumaça da Ferrugem, o brilho da Torre).

A fuga é o tutorial, sem texto de tutorial: o jogador aprende a andar, agachar (passar pelos guardas), se arrastar (se for pego e ferido) e a primeira luta, contra um guarda distraído ou um bicho da mina. Dicas curtas só para os botões.

---

## 8. Fases de construção

Cada fase é jogável e tem começo, meio e fim. Antes de cada fase, mostre ao Caio o que vai entrar e espere o "sim".

### Fase 1: "A fuga" (primeira entrega)
Região: a mina de sal, a Planície de Sal e as dunas, o Posto 7 e **uma cidade pequena do sal**. Os três gigantes aparecem no horizonte, mas não dá para alcançá-los (bordas do mapa com motivo: sal sem fim, tempestade, ou um posto da Ferrugem bloqueando a estrada).

Precisa ter:
- [ ] Andar (teclado e controle), correr, agachar; 4 níveis de zoom e o mapa; dia e noite; salvar e carregar em 3 espaços, exportar e importar.
- [ ] Combate C completo (§6.1), com mira de parte do corpo.
- [ ] Corpo por partes, sangramento, mancar, tipoia, se arrastar, tratamento com bandagem e tala, clínica (§6.3). Perder membro de vez pode existir, sem mecânico ainda.
- [ ] Derrota com 3 desfechos (§6.4) e morte de verdade só em caso extremo.
- [ ] Atributos e habilidades subindo com o uso, ficha do personagem (§6.2).
- [ ] Fome, sede e sono (§6.5).
- [ ] Mochila em grade com peso, equipamento e armadura por partes, loja, sucata, cama alugada (§6.6, §6.8).
- [ ] Inimigos: bandidos, guardas das Correntes, **um posto avançado da Ferrugem**, e **uma criatura grande da qual é preciso fugir**.
- [ ] Duas conversas com escolhas: o **morador do Posto 7** e o **rádio**.
- [ ] Moradores com rotina e falas curtas no Posto 7 e na cidade.
- [ ] Efeitos: luz à noite, calor, cor da hora (com interruptores).
- [ ] Mirante com cena pintada mostrando os três gigantes.
- [ ] 60 fps em todos os lugares e zooms; zero erros de console.

### Fase 2: "As estradas"
Mais duas cidades, preço por cidade, caravanas, animal de carga, furtividade e roubo, comprar barraco, pesca.

### Fase 3: "A Ferrugem avança"
A facção que toma vilas com o tempo, reputação por facção, as Correntes caçando você, membros mecânicos, personagens fortes com nome andando pelo mundo.

### Fase 4: "Os de Baixo e a Arca"
A favela vertical, o passe (comprar, ganhar, falsificar), a cidade de cima, a região verde.

### Fase 5: "A Torre"
Tempestade de sal, a travessia (água, calor, criaturas) e o final; revelação do que liga o rádio, a Arca, a Ferrugem e a Torre.

---

## 9. Tecnologia

### Caminhos considerados
- **A) JavaScript puro com Canvas 2D** (como o Ilhéu e o protótipo). Mais simples e já provado, mas desenha tudo pelo processador: com zoom longe, cidade cheia e efeitos de tela, perde velocidade e limita o visual.
- **B) JavaScript com PixiJS** (desenho pela placa de vídeo, WebGL). Muito mais coisa na tela, efeitos de luz e de tela, continua num link no navegador e continua testável pelo Playwright. **Escolhido pelo Caio.**
- **C) Godot.** Teto mais alto, mas o construtor (um Claude) trabalha quase às cegas, verificar fica difícil, e o Caio teria que instalar cada versão. Descartado por isso.

### Como fica (caminho B)
- **Repositório novo** `salgadocaio03-commits/rahal`, separado do Ilhéu (o Ilhéu fica guardado como está), criado pelo Caio em 16/12/2026. **Público**, como o Ilhéu, porque o GitHub Pages gratuito só funciona em repositório público. Publicado no **GitHub Pages**: o Caio joga por um link. Se o Pages ainda não estiver ligado, o primeiro passo é explicar ao Caio, em linguagem simples, como ligar (Settings → Pages → branch `main`, pasta raiz).
- **Sem passo de build:** `index.html` + **módulos ES** (`<script type="module">`, `import`/`export`). Isso evita o problema do Ilhéu, onde tudo dividia o escopo global e um nome repetido quebrava o jogo inteiro.
- **PixiJS (versão 8) copiado para dentro do repositório** (`vendor/pixi.min.mjs`), com a licença MIT junto, sem baixar de CDN. Nenhuma outra dependência.
- **Cache do navegador:** o Caio sofreu com o navegador usando arquivos velhos. Ponha um número de versão no import principal (`main.js?v=…`) e no título, e troque a cada entrega.
- **Arte feita em código**, como no protótipo: cada sprite é desenhado uma vez num canvas fora da tela, no estilo "crisp" (paleta presa, contorno), e vira **textura** do PixiJS. Pessoas: desenhadas por esqueleto; os quadros de animação (andar, mancar, se arrastar, golpe, cair, por direção e por combinação de equipamento) são gerados e guardados em cache, para não redesenhar a cada quadro.
- **Lógica separada do desenho.** Passo fixo de simulação (por exemplo 60 por segundo), com o desenho lendo o estado. A simulação de longe (§5) roda em passos grandes.
- **Mundo em pedaços (chunks):** o mapa é gerado e guardado em pedaços; só os perto do jogador ficam montados na placa de vídeo; o chão de cada pedaço é pintado uma vez numa textura. O código nasce pronto para o tamanho final do mundo, mesmo que a Fase 1 use pouco.
- **Ordem de desenho por altura (y)**, com camadas: chão, sombras (uma camada só), objetos e pessoas, telhados, efeitos, interface.
- **Interface:** menus em HTML/CSS por cima do canvas (como no Ilhéu, com moldura de madeira escura e papel) ou no próprio PixiJS: escolha do construtor, mas **todo menu precisa funcionar no controle**.
- **Controle de Xbox** pela Gamepad API, com remapeamento. **[decisão do redator]** Mapa padrão: analógico esquerdo anda; A golpe; X golpe forte; B esquiva (segurar = correr); RB bloquear; LB agachar; Y interagir/falar; analógico direito escolhe a parte do corpo no golpe; gatilhos trocam o zoom; Start pausa; Select abre a mochila. Teclado equivalente (WASD, J, K, Espaço, Shift, Ctrl, E, roda do mouse para zoom).
- **Som:** WebAudio, como no Ilhéu (instrumentos por região, fundo de ambiente, passos por chão, o chiado do rádio). Sem arquivos de áudio obrigatórios.

### Computador do Caio (a meta de 60 fps vale aqui)
PC de mesa de 2013: **Intel Core i5-4430** (4 núcleos, 3 GHz), **24 GB de RAM DDR3**, placa de vídeo **NVIDIA GeForce GTX 660 (2 GB)** e também a Intel HD Graphics 4600 da placa-mãe, Windows de 64 bits, SSD. O navegador não foi dito (provavelmente Chrome ou Edge).
- A GTX 660 roda WebGL 2 e PixiJS 8 sem problema, mas é uma placa antiga: **efeitos de tela cheia precisam ser baratos** (poucas passadas, resolução reduzida para luz e calor, nada de desfoque pesado). Tela-alvo: 1920×1080.
- **[decisão do redator]** Comece com efeitos no nível "médio" por padrão e tenha um nível "leve" que desliga as passadas de tela cheia. Mostre **um contador de fps opcional** num canto (Opções), para o Caio conferir no computador dele; peça que ele informe o número na primeira entrega.
- Como o computador tem duas placas, o navegador pode acabar usando a Intel (fraca). Na primeira entrega, explique ao Caio como conferir em `chrome://gpu` (ou `edge://gpu`) qual placa está em uso e, se for a Intel, como escolher "Alto desempenho" para o navegador em Configurações do Windows → Sistema → Tela → Elementos gráficos.
- O fps medido no Chromium automático (que pode desenhar sem placa de vídeo de verdade) serve para achar quedas e comparar versões, **não** como prova de 60 fps no PC do Caio.

### Testes (obrigatórios em toda entrega)
- **Playwright em Python**, numa pasta `tests/`, como no Ilhéu. Chromium já vem instalado no ambiente.
- Modo de teste por endereço (`index.html#dev`) que expõe ajudantes (teleporte, criar inimigo, dar item, ferir parte do corpo, avançar o tempo).
- Cada teste imprime estados e a lista de erros de console (precisa vazia) e salva capturas em `tests/out/`.
- **Medir fps** em cada lugar e cada zoom, com e sem efeitos (meta: 60).
- Testes de **estresse** (sessão longa com teclas ao acaso, salvar/carregar, abrir todos os menus) e de **controle aleatório** (o jogo nunca fica preso numa tela).
- **Olhe as capturas** antes de dizer que ficou bom.
- Ao entregar ao Caio: o que foi testado, o que não foi, e o link para jogar.

### Documentação do repositório
Crie um `CLAUDE.md` no repositório novo no mesmo espírito do Ilhéu: regras de trabalho com o Caio (§1), tabela dos arquivos, como rodar, testes, histórico de versões e Backlog.

---

## 10. O que fica para quem constrói
- Números de equilíbrio (dano, vida, velocidade de treino, preços, fome e sede), ajustados jogando.
- Tamanho exato do mapa da Fase 1 e posição das coisas, dentro do que está aqui.
- Nomes de personagens, lugares menores, itens e textos das falas (no tom do §5).
- Organização dos arquivos e módulos.
- Detalhes de interface, respeitando: menus organizados, tudo no controle, sem números na tela durante o jogo.

## 11. Backlog (não construir sem o Caio pedir)
- Começos à escolha (Andarilho, Filho de mercador, Desertor da Ferrugem).
- Gente trabalhando na sua casa ou ajudante contratado por um tempo.
- Números de dano como opção.
- Arena com campeão.
- Mergulho, barcos, ilhas (ideias do Ilhéu).
