# Rahal: regras de trabalho

**Começando um chat novo ou outra conta? Leia `docs/PASSAGEM.md` primeiro.** O trabalho mais novo pode estar num branch à frente do `main`: a passagem diz qual.

Jogo do Caio. Deserto em pixel art visto de cima, que roda no navegador (PixiJS 8, sem etapa de compilação).
O design completo está em `docs/design/2026-12-16-rahal-design.md`. A referência visual é `docs/design/prototipo-terra-firme.html`.
As imagens de referência ficam em `docs/referencias/`.

## Como falar com o Caio
- Sempre em português do Brasil, com linguagem simples e sem jargão. Ele não usa terminal.
- Entregue pronto para jogar, com o link: https://salgadocaio03-commits.github.io/rahal/
- Em toda entrega, diga o que foi testado e o que **não** foi testado.
- Antes de cada fase grande, mostre um resumo do plano e espere a aprovação. Correções pequenas podem entrar direto.
- Nunca use a palavra "SaaS".

## Regras do jogo (não negociáveis)
- Tudo funciona no controle de Xbox, e também no teclado e mouse.
- Nada de números na tela durante o jogo (nada de "+XP"). Números só nos menus e no contador de fps, que é opcional.
- O mundo não escala com o jogador.
- **É sandbox, não linear.** Missões só de forma sutil: coisas do mundo que a pessoa descobre se quiser, sem aviso de tarefa, sem
  lista e sem trancar nada. Elas nunca definem o jogo (pedido do Caio em 21/12/2026).
- Save tem número de versão desde o primeiro dia (`SAVE_V` em `js/salvar.js`), com conversão de versões antigas (`MIGRA`).
  São 3 espaços, mais exportar e importar como texto.
- Ideia que o Caio não pediu vai para o **Backlog** (no fim deste arquivo), não para dentro do jogo.
- Nada está pronto sem verificação de verdade: rodar o jogo no Playwright, zero erros no console e 60 fps.

## Regras técnicas
- PixiJS v8 copiado em `vendor/pixi.min.mjs`, com a licença MIT ao lado. Sem CDN.
- Sem etapa de compilação: só módulos ES (`import`).
- **Carimbo de versão:** todo import, o worker, as fontes e o título levam `?v=VERSÃO`. A cada entrega, suba a versão com
  `python3 tools/versao.py 0.1.1`. O comando troca `VERSION` em `js/core.js` e carimba tudo. `tests/test_versao.py` confere.
  Nunca misture import com e sem `?v=`, porque o navegador carregaria o mesmo módulo duas vezes.
- Fontes locais em `fonts/` (Nunito e Pixelify Sans, licença OFL ao lado).
- O PC do Caio: i5-4430, GTX 660 + Intel HD 4600, tela 1920×1080. O alvo é 60 fps ali.

## Arquivos
| Arquivo | O que faz |
|---|---|
| `index.html` | Página, fontes, estilos dos menus e textos na tela. Carrega `js/main.js`. |
| `js/main.js` | O jogo: estados (título, jogo, mapa, mirante), passo fixo de 1/60 s, jogador, morador, interações, câmera, menus, saves e ferramentas de teste `#dev`. |
| `js/core.js` | Versão, tamanhos (tile 32 px, mapa 384×288 tiles, pedaço 16×16), ruído, sorteio, paletas e desenho "crisp" do protótipo. |
| `js/lugares.js` | Dados do mapa: início, estrada, trilhas, prédios, praça, mirante, lugares com nome, regiões e gigantes. |
| `js/terreno.js` | Tipo de chão por ponto e pintura dos pedaços do chão, pixel a pixel. |
| `js/chao.js` | Trabalhador (worker) que pinta o chão fora da linha principal. |
| `js/sprites.js` | Todos os desenhos de objetos (portados do protótipo, mais os novos). |
| `js/mundo.js` | Monta o mundo: objetos por pedaço, prédios, luzes, colisão, limites da fase com o motivo. |
| `js/corpo.js` | Corpo por partes (cabeça, tronco, braços, pernas), sangue, cura, efeitos dos ferimentos, atributos e habilidades que sobem com o uso. |
| `js/luta.js` | Combate (golpes, bloqueio, esquiva, queda, enfaixar) e a cabeça do guarda. Sem DOM: avisa o jogo por ganchos. |
| `js/mina.js` | Gente de dentro da mina: a ronda com lanterna, o sentinela que cochila, os presos e o morto. A cabeça dos guardas fica em `luta.js`. |
| `js/pessoa.js` | Pessoa desenhada por esqueleto (do protótipo), com agachar e cache de poses. |
| `js/render.js` | Desenho com PixiJS: chão, camada única de sombra, objetos por ordem de y, mapa de luz da noite, gigantes na borda, névoa e vinheta. Zoom com 4 níveis inteiros. |
| `js/hora.js` | Relógio do mundo (1 s = 1 minuto), cor por hora, escuridão e sol. |
| `js/ambiente.js` | Vento, poeira, bolas de feno, insetos e capim que se curva. |
| `js/mapa.js` | Mapa de papel: só mostra o que foi descoberto. |
| `js/gigantes.js` | A Arca, a Ferrugem e a Torre: silhuetas da borda e a cena pintada do mirante. |
| `js/menus.js` | Menus em HTML que funcionam no controle e no mouse. |
| `js/entrada.js` | Teclado, mouse e controle (Gamepad API), vibração e rótulos dos botões. |
| `js/som.js` | Sons feitos na hora (WebAudio): vento, passos por tipo de chão, cliques, rádio. |
| `js/itens.js` | Itens (peso, tamanho, preço), mochila em grade, roupa por partes, carga, fome/sede/sono e as lojas. Sem DOM. |
| `js/mochila.js` | Tela da mochila e da troca com a loja, lado a lado, no controle, teclado e mouse. |
| `js/icones.js` | Ícones dos itens (para a mochila) e os desenhos deles no chão, mais o monte de sucata. |
| `js/salvar.js` | Saves com versão, 3 espaços, exportar e importar, e as Opções. |
| `tools/versao.py` | Carimba a versão em tudo. |
| `experimentos/` | Testes fora do jogo. `blender-sprites/`: andarilho feito em 3D no Blender e virado pixel art na configuração do jogo (quadro 84×96, uns 70 px de altura; veja o LEIAME dela). |
| `experimentos/sprite-detalhado/` | Andarilho bem detalhado feito no Blender: 160×200, 8 direções, caminhada, corrida, rolamento, golpes, arco, bloqueio, dano, caído e agachado, mais as camadas de 7 armas e os extras (chapéus e armas nas costas) em `armas/`. Personagens únicos no dobro da resolução: `gente.py` (Bento, Celeste, Joca, Kesh) e `gente2.py` (outros 11), `gente3.py` (Fendas, Vila do Trilho, Lua, Odete), `gente4.py` (moradores das Fendas, mercenários, mestres de caravana), `gente5.py` (quem luta, chefes, herdeiros, viajantes) `gente6.py` (oito moradores de rua e o carregador ferido) `gente7.py` (os oito das terras novas), `gente8.py` (os oito das Cinzas) e `gente9.py` (os treze da Arca), `gente10.py` (os nove do Verde). As folhas saem em `mvp-deserto/arte/gente/` e já estão no jogo. Quem luta sai repartido (`repartir.py`) em andar, correr e um pedaço por tipo de golpe. `heroi.py` faz os três protagonistas em 15 camadas de roupa (`mvp-deserto/arte/heroi/`) e `armas2.py` as armas nítidas (`arte/armas/`). Rode com `--amostras=11`, quatro processos ao mesmo tempo (cada um usa um núcleo). Prévia: `--previa=arquivo --so=baixo,direita --colunas=parado,golpe2`. Os animais: `bichos.py` (as peças comuns, mais hiena, Couraça, Quebra-ossos e Caranguejo-de-casco), `bichos2.py` (quatro patas e lagartos) e `bichos3.py` (aves, cobra, Nada-sal, Dorminhoco, besouro e os três do Verde), folhas em `mvp-deserto/arte/bichos/`; depois de desenhar, rode `repartir.py ../mvp-deserto/arte/bichos/NOME` (reparte os grandes e anota as direções espelhadas da Couraça e da Mãe-dos-Cânions, que só têm cinco). No jogo, o bicho entra em `BICHOS` (`arte.js`) com o tamanho do passo. |
| `experimentos/mvp-deserto/` | Mini jogo no deserto com a arte do Blender: dia e noite, fome/sede/sono, inventário em grade (estilo Kenshi) e lojas lado a lado, luta no estilo Dark Souls com 7 armas, raridade e efeitos, duas lendárias, golpe pelas costas, chapéus e armas nas costas, bandidos e o chefe Brasa (com fúria), mineração (ferro, cobre, sal) com oficina de refino, passos presos no chão com pegadas, música e sons sintetizados, o companheiro Joca, fama com dois grupos, furto à noite, ferimentos por parte, mural de contratos, calangos para caçar, o procurado Dente-de-Ferro (carregar o corpo), bandidos que dormem de madrugada, golpe de corrida, Posto da Ferrugem, menu do personagem com aba Treino (atributos e habilidades que sobem com o uso), HUD com minimapa redondo, golpe que acerta um alvo só, guardas que defendem o posto, zoom, tarefas e saves. Mapa de 40000×28000 (os lugares bem afastados uns dos outros; `estica()` em `mundo.js` leva da planta para o mapa), a cidade Ponto Final (murada, portal com guardas, bar com boatos e fregueses, três lojas em casas espalhadas), duas raças (Humano e Escamado), animais (hienas em bando, a Couraça, o cachorro Biscoito), fogueira para montar e cozinhar, ícones dos itens feitos no Blender, dinheiro em cunhas (a sucata é material). Na v42: Vila do Trilho, oásis, trilhos, Estação Velha e túneis por baixo (camada `eu.sub`), o chefe O Capataz com três fases, as missões A meia âncora e Os Escamados das Correntes, e o Quadro de procurados do Ponto Final. Na v43: fama com quatro grupos (Ferrugem, moradores, Império, bandidos), a Lua que vende a proteção dos bandidos, o Cobrador do Dízimo e três mercenários para contratar no bar. Também na v43: a casa da porta azul (alugar ou comprar com a Tonha) com cama, baú e bancada, e o fio das armas que gasta com o uso. Na v44: fingir de morto (acorda no mesmo lugar), caixa das lojas, organizar a mochila, flechas de volta, trocar de arma com um botão (F/L3), começo de prisioneiro (trapo, descalço, sem mochila), contrabando (só a Lua e a Ferrugem compram; o Cobrador toma), passo preso no chão por quadro (`PASSO_Q`), mancar do lado da perna machucada, mapa em pergaminho com ícones e sombras da cidade na proporção certa. Na v45: lojas e bar viraram casas com interior para entrar (`CASAS`, `casaEm` em `mundo.js`; dentro é a camada de baixo `eu.sub`), com o vendedor lá dentro e fregueses do lado de fora do bar. Também na v45: o jogador desenhado em camadas do Blender (corpo sem roupa e só as peças vestidas; `--camadas` no `fazer_sprite.py`) e o clima (sol queima a pele, frio da noite, areia quente nos pés descalços; a roupa protege com `sol` e `frio`). Na v46: os lugares do começo espalhados (`NOVO` e `migraV46` em `mundo.js`, save v8), mais salinas, veios e sucata soltos, sucata e minério voltando devagar, carcaças que apodrecem com urubus e carniceiros, a Raposa-do-sal e o Fuçador, fome, sede e ferimento do Biscoito, dano em número, comparação na loja, mapas à venda, bandido que leva uma peça ao te derrubar, e o card do Corpo trocado pelo estado embaixo do boneco. Na v47: o jogo só pausa no menu de pausa, cartaz de chefe no canto, dinheiro como item (`cunha`), interior da casa própria, inimigos que não largam a luta do nada, ordens de combate para o Joca e o contratado (tecla O ou segurar Select) e mochila própria do Joca. Na v48 (Lote 5, o deserto vivo): tempestade de areia com abrigo, achados na areia (mochila, garrafa com bilhete, cofre, casco, ossada), caravana, mascate e peregrino cruzando o mapa e acampando de noite, brigas que acontecem sem você, tocas de hiena com trilhas, miragem, pássaros, olhos no escuro, uivo e duas luas com fase. Na v49: loja que acaba (`G.esgotou`) e estoque que muda todo dia, e chinelo desenhado como chinelo. Na v50 (Carga e máquinas): Posto da Guilda com a Odete, os bichos de carga Corcunda e Garapa (`CARGAS`, só carregam), o Cemitério de Naves, os Cascos selvagens e a raça Casco (óleo em vez de comida, calor em vez de sede). Na v52: roupas com forma própria (colete, jaqueta, peitoral de chapas, túnica, sobretudo, caneleiras; camada por `forma` do item, atlas `*_roupas`, `ondeCamada`). Na v53 (Sal Branco): a planície branca no leste (`BRANCO`, `noBranco`; clarão `G.ofusca`, sol e sede mais fortes, música 'sal'), a Vila das Fendas (`FENDA`, `naFenda`, `falaFendas`, confiança `G.fendas.conf`, sem aviso), a gruta da água, a Raspagem das Correntes com a bomba, preço por lugar (`PRECO_LUGAR` em `itens.js`), mercado que cai com muita venda e volta em 3 dias (`G.mercado`) e save v9. Na v54 (Estradas, `estradas.js`): três rotas (`ROTAS`, `pontoDaRota` em `mundo.js`), três caravanas da Guilda que andam mesmo longe do jogador (`G.estradas`; perto viram gente), falta e preço nas lojas conforme chegam ou não, andar junto, assalto com fardos (contrabando), destroços com sobrevivente, patrulhas da Ferrugem e das Correntes, fama com sete grupos (`novaRep`; `fendas` é a própria `G.fendas.conf`) e save v10. Na revisão geral (22/12/2026): volume de música e sons nas Opções (`NIVEL`, `poeVolumes`), menus maiores em telas grandes, mapa no painel inteiro, mochila que se arruma antes de recusar (`abreLugar`) e laço que não congela com um erro (`laco`). Depois da análise cega (22/12/2026): roupa tingida por quadro (`quadroComRoupa`, no lugar da folha inteira de 44 MB por roupa), `comecaEvento` fecha tudo o que estiver aberto, pergunta antes de voltar ao início, arma sem espaço vai para a segunda arma. Na v55 (O mundo que muda, `donos.js`): cada lugar tem dono e força (`G.donos.l`: acampamento, encruzilhada, tuneis, raspagem), com uma conta leve por dia (`DON.dia`, no `amanhecer`); quem cai, cai (Brasa, Capataz, herdeiros do bando, cinco nomes ao todo); nada muda a menos de 2600 px do jogador (`longe`); as peças de cada dono já estão no mapa, escondidas (`montaDonos` em `mundo.js`, `de` = quem mostra); quem fugiu de você volta com cicatriz (`marcado`) ou para agradecer (`poupado`); boatos e guardas comentam (`conte`); cinco ruínas sem explicação (`RUINAS`, não pôr texto nelas); save v11. Na mesma v55, os personagens próprios: `arte.js` (folha por personagem, só na memória de quem está perto; golpes chegam quando a pessoa pode brigar), `heroi.js` (protagonista em camadas, `vesteEu` em `jogo.js`), `CARA_DE` (cara pelo nome de quem luta; o nome muda, a cara muda) e a tela com até 3 pixels de desenho por pixel do mundo (`TELA.dens`). Personagem novo: desenhar em `gente*.py`, pôr o nome em `COM_ARTE` (`arte.js`) e dar `arte: 'nome'` à pessoa. Na v56 (o mapa maior, 100000×68000): `regioes.js` (as regiões: cor do chão, sol, vento), `terras.js` (lugares, estradas, veios e cenário das terras novas; peça nova sai de `fazer_cenario2.py`), `feras.js` (17 animais e onde vivem), `emboscada.js` (o bando do pedágio, o Covil, a patrulha do Forte e os trechos de estrada com dono), `povo.js` (gente da Vila na Pedra, do Mosteiro e Os de Baixo) e `canions.js` (eco, pedra solta e o ninho da Mãe, `G.can`). O pé das peças pega a cor do chão da região (`tinge` em `terras.js`). Coral, árvore baixa e moita das terras novas dão madrepérola, madeira e casca-amarga (`COLHE` em `jogo.js`, `G.colheu` guarda o dia em que voltam) e o Bento bate três armas únicas do ferro do céu (`forjaDoCeu`, `LENDARIAS` com `forja`). Na v57 (O dinheiro, `dinheiro.js`, estado em `G.din`): armas e armaduras três a cinco vezes mais caras, a loja paga metade pelo material, um terço pelo resto e um quinto pela coisa usada (`parteDaLoja` em `itens.js`), o caixa das lojas é contado e volta em uns três dias (`CAIXA`), cofre da Guilda e cunhas postas numa caravana (Odete), banca na rua do Ponto Final (Seu Lauro), boato pago que risca o mapa (Tonha, `boatoBom` em `jogo.js`), empréstimo da Lua com cobradores (`b.cobra`, usa os assaltantes de `estradas.js`), roupa que gasta (`gastaRoupa`, a Dona Íris remenda), a benzedeira que cura na rua, suborno do guarda e save v13. Na v58 (Imersão, `imersao.js`, com `sentado.py` para as poses sentadas): gente que olha, comenta e reage, corpo que mostra o cansaço, caderno que risca, luz dentro das casas; teste em `teste_imersao.py`. Na v59 (As Cinzas, `cinzas.js`, estado em `G.cinz`, save v14): o ar pesado (pano no rosto devolve o fôlego), o Forte por dentro com quatro jeitos de entrar (ferro na mochila de dia, fama, farda, rombo agachado), o alarme do pátio, a Intendência (casa `quartel` em `CASAS`), o comboio de ferro às nove (`COMBOIO` em `terras.js`), a revista, a Forja (aço e arma batida, devedores para soltar de noite), a Vila Queimada, o Ferro-velho e o fogo nas árvores secas. Quem é do Forte tem `grupo: 'quartel'` e o `donos.js` não mexe neles. Gente nova em `gente8.py`, peças em `fazer_cenario3.py`, teste em `teste_cinzas.py`. Na v60 (A Arca, `arca.js`, estado em `G.arca`, save v15): a cidade branca abre por passe comprado, fama, passe falso do Zinco (a tinta sai em quatro dias) ou manto branco tirado com uma pancada na nuca (agachado, por trás, sem ninguém vendo: `nuca`, só o Cobrador e o Dom Celso); lá dentro o preço e os guardas olham a roupa (`malvisto`), a fonte é proibida, três casas brancas (`branca: true` em `CASAS`), derrubado lá você acorda na rua de zinco com a multa paga; do lado de fora o carro da água (dez às três, `CARRO`), a Marola e o Quilha. Quem é da guarda tem `grupo: 'arca'` e fica fora do `donos.js`, como o `quartel` (`doPortao` em `jogo.js`). Peça muito grande leva `vao` (colisão e desenho procuram mais longe). `OUTRA_COR` tinge o que vai na cabeça, `doBarro` em `terras.js` caia as casas. De onde vem a água, a voz do rádio e quem manda na Arca ficaram de fora de propósito: esperam a resposta do Caio. Gente em `gente9.py`, peças em `fazer_cenario4.py`, teste em `teste_arca.py`. Na v61 (O que cada queda deixa, `destino.js`, estado em `G.dest` e `G.lemb`, save v16): quem te derruba decide (as Correntes prendem na jaula, com as suas coisas num baú, e há jeitos de sair; bandido rouba; bicho larga onde caiu), a pior ferida fica grave e vira cicatriz no corpo (`arte/heroi/*_marca_*`, camada por raça), e o diário lembra dos dias em vez de mandar. Teste em `teste_destino.py`. `teste_conversas.py` fala com todo mundo e escolhe cada resposta. Peça nova de cenário entra no fim da lista de `terras.js`, para não mudar o lugar de nada sorteado. Na v62 (O Verde, `verde.js`, estado em `G.verde`, save v17): o mato alto esconde quem se agacha, chove só lá (apaga rastro, fogo e barulho; enferruja Casco), água parada dá febre, Os da Folha reparam no que você faz (confiança escondida; a escada de corda desce com 0,35), a serraria da Dona Serra (`grupo: 'serra'`, fora do `donos.js`), a pedra de troca, os laços (`presa`), a pesca com lança e três prédios da Cidade engolida por dentro (`mata: true` em `CASAS`). Peça ainda sem desenho usa uma parecida (`ESPERA` em `terras.js`) e troca sozinha quando o arquivo chega. Teste em `teste_verde.py` (partes lugares, mato, folha, serra, cidade, save). **Construções nítidas** (`nitido.js`, `arte/nitido/`): o dobro da resolução, carregadas só perto do jogador; a peça só aparece com o nome em `NITIDAS`, depois do sim do Caio, e a versão pequena precisa existir sempre. As sete de `NO_TAMANHO` (casas, galpão, muro de barro, portal) entram desde a abertura no tamanho do desenho. `muros.js` pinta o lado das três muralhas. Com `de_verdade 1/3` o `teste_nitido.py` confere cada peça. Teste em `teste_nitido.py`. A tempestade da Torre ainda faz voltar. Testes em `teste_dinheiro.py`, `teste_gente.py` (partes arquivos, rua, luta, heroi, memoria), `teste_analise.py`, `teste_mvp.py`, `teste_sal.py`, `teste_estradas.py`, `teste_mundo.py` (partes lugares, gente e ruinas) `teste_mapa.py` (o mapa maior, em partes: estradas, gente, canions, bandos, encarar, esconde, viagem, abrigo, riquezas, feras, save), `teste_bichos.py` (animais com desenho novo) e `teste_dias.py` (150 dias seguidos). Opção "Personagens nítidos" (`OPC.nitido`, `TELA.leve`): desligada, a tela volta a 1 ponto por pixel do mundo. Rode o `teste_mvp.py` sozinho (uns 9 minutos): com o computador ocupado ele erra os tempos. |
| `tests/` | Testes em Python com Playwright. As fotos vão para `tests/out/` (fora do git). |

## Como rodar
Num terminal, na pasta do projeto: `python3 -m http.server 8000`. Depois abra http://localhost:8000/.
Abra com `#dev` no fim do endereço para ligar `window.__dev` (teleporte, hora, zoom, estatísticas).

## Testes
`python3 tests/rodar_todos.py` roda tudo. Cada teste sozinho:
- `test_versao.py`: carimbo `?v=` em todo lugar.
- `test_passeio.py`: fotos de cada lugar, de cada zoom, de dia e de noite, do mapa e do mirante. Zero erros no console.
- `test_controles.py`: teclado e controle de Xbox simulado: andar, correr, agachar, zoom, mapa, pausa, salvar, exportar, importar, carregar, opções, mirante, conversa e borda do mapa.
- `test_combate.py`: esgueirar, bloquear, mirar, esquivar, mancar, tipoia, sangrar e enfaixar, desmaiar e acordar, derrubar o guarda e pegar o porrete, save v2.
- `test_fuga.py`: começar acorrentado, o desabamento, a fresta só agachado, luz e escuro, barulho, sino e troca de turno, forçar a argola, rádio, trapos, picareta, ser pego e voltar para a corrente, sair pela fresta e pela boca, save v3.
- `test_cidade.py`: mochila (pegar, soltar, vestir, usar), comer, fome/sede/sono sem números, poço e cantil, loja (comprar, vender, sem sucata), mochila maior, peso que deixa lento, largar e pegar do chão, catar sucata, tala, clínica, cama, controle na mochila, save v4 e conversão do v3.
- `test_estresse.py`: um minuto de botões aleatórios. O jogo precisa voltar ao normal e seguir andando.
- `test_cpu.py`: tempo do código por quadro. A 640×360 dá 60 fps.
- `test_fps.py`: fps por lugar e zoom, com efeitos Médio e Leve.

Atenção: o navegador dos testes desenha sem placa de vídeo (SwiftShader). Em 1920×1080 ele faz uns 10 fps, o que não diz nada
sobre uma placa de verdade. O número que vale é o fps no PC do Caio (Opções > Contador de fps).

## Histórico
- **0.1.0** (Etapa 1 da Fase 1, "O mundo e o andar"): deserto no visual do protótipo. Andar, correr (com fôlego) e agachar,
  no teclado e no controle. 4 níveis de zoom e mapa de papel com o que foi descoberto. Dia e noite com cor por hora, sombras
  que giram com o sol e lampiões. Os três gigantes na borda da tela e o mirante com a cena pintada. Posto 7, Cisterna,
  Barreira da Ferrugem, rádio, poço e um morador que conversa. Salvar e carregar em 3 espaços, exportar e importar.
  Opções com um interruptor para cada efeito e contador de fps.
- **0.2.0** (Etapa 2, "Corpo e combate"): golpe fraco, golpe forte, bloquear, esquivar e mirar (cabeça, tronco, pernas).
  Ferimentos por parte do corpo, que aparecem no desenho e no jeito de andar (mancar, braço na tipoia, vista escura,
  sangrar, se arrastar). Enfaixar com trapos. Desmaiar e acordar horas depois. O guarda com porrete cravejado na trilha
  abaixo da mina, que dá para evitar agachado. Ficha "Corpo" com atributos e habilidades que sobem com o uso. Save v2.
  Perda permanente de membros e os outros jeitos de perder (prisão, ser roubado) ficam para etapas seguintes.
- **0.3.0** (Etapa 3, "A fuga da mina"): o jogo começa acorrentado na galeria do sal, dentro da montanha. Um desabamento
  solta a argola. Túneis escuros com lampiões, presos que cavam e conversam, um morto com rádio, depósito com trapos e
  picareta. Dois guardas: a ronda com lanterna (anda uma rota e vai trocar de turno quando o sino toca) e o sentinela que
  cochila no salão. Eles veem melhor na luz, ouvem passos de quem corre e vão ver o barulho. A fresta só passa agachado.
  Sai pela fresta do túnel velho ou pela boca. Pego pelas Correntes, você acorda acorrentado de novo e perde o que tinha
  na mão (sem fim de jogo). A montanha cobre os túneis quando você está fora. Save v3.
- **0.4.0** (Etapa 4 parte A, "Viver na cidade"): mochila em grade com peso (Tab/I ou Select), roupa por partes do corpo
  que protege e muda o desenho, sucata como dinheiro. Loja no ônibus do Posto 7 (Zuleica) e barraca na Cisterna
  (Dona Celeste), com a troca lado a lado. Fome, sede e sono leves, em barras sem números que só aparecem quando apertam.
  Poço e cantil. Montes de sucata para catar uma vez por dia. Cama alugada na pousada e curandeira com tala. Faca.
  Habilidades novas: Lâminas, Coleta e Comércio. Save v4.

## Próximas etapas da Fase 1 (aprovadas)
4. Parte B: moradores com rotina, conversas com escolhas, posto avançado da Ferrugem, bandidos nas dunas
(desfecho "roubado") e uma criatura grande para fugir. 5. Acabamento (ar tremendo de calor, testes de estresse, revisão deste arquivo).

## Backlog (ideias que o Caio não pediu; só entram se ele quiser)
- Marcar pontos no mapa de papel com o controle.
- Tempestade de areia de verdade, que esconde o mapa por um tempo.
- Pegadas na areia que o vento apaga. (Já existe no mini jogo `experimentos/mvp-deserto`; falta trazer para o jogo principal.)
- Joca vestindo roupa e armadura da mochila dele, e com limite de peso.
- Ordens no acampamento próprio (guardar, defender, trabalhar), quando houver acampamento.
- (Inspiração: Kenshi) Cada região com um perigo e um jeito de andar próprios, para a viagem ter graça.
- (Inspiração: Project Zomboid) Pegar tudo de um corpo ou caixote de uma vez, ou escolher o que levar numa grade.
- Bonequinho do corpo num canto da tela, que mostra as partes feridas sem números.
