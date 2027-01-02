# Passagem: onde paramos (02/01/2027)

Leia esta parte inteira, o `CLAUDE.md`, `docs/PENDENCIAS.md` e, para continuar a obra, `docs/design/2026-12-23-verde.md`.
O trabalho atual é todo na pasta `jogo/`, no ar em
https://salgadocaio03-commits.github.io/rahal/ (o site sai do branch `main`).

## 0. Comece por aqui (31/12/2026: o Caio vai continuar em outra conta)
- **No ar desde 02/01/2027 (carimbo 95, save v36): a revisão profissional e o endereço novo**, https://salgadocaio03-commits.github.io/rahal/ (o antigo leva para ele). O que os três especialistas acharam, o que foi consertado e o que ficou para ele escolher: `docs/design/2027-01-02-revisao-profissional.md`. Como funciona: `CLAUDE.md`, "A revisão profissional". As pastas mudaram de nome: `jogo/`, `desenhos/`, `antigo/`.
- Antes disso, o carimbo 94 e o save v36 (02/01/2027): a têmpera, perder braço ou perna, a criação de personagem inteira e o jogo mais liso, publicados com o sim dele. O 90 trouxe as armas nas costas na altura certa, e o 91 as inclina com quem se agacha.
- **Perder braço ou perna e a peça mecânica (save v36), no ar desde 02/01/2027:** plano aprovado em 01/01/2027 (`docs/design/2027-01-01-perder-membro.md`). Respostas dele: acorda **onde caiu**; trocar membro bom de propósito **só na Arca**; **ligado para todo mundo**; cinco moradores com peça mecânica. Como funciona: `CLAUDE.md`, "Perder braço ou perna". As regras estão prontas e testadas (`teste_membros.py`); os desenhos (`arte/heroi/membro` e as folhas `_rasteja`) saem de `membros.py`, `heroi.py --rasteja` e `cara.py` com `RASTEJA=1`. **Só publicar com um sim próprio dele.** **02/01/2027: no ar, carimbo 93 (save v36), com o sim dele** Os desenhos saíram todos, a bateria (180) e o teste geral (332) passaram.
- **No ar desde 01/01/2027 (carimbo 92):** o guia Como construir (pausa, ou B e segurar Select), os sons de entregar e carregar e as Opções que cabem em 720. `CLAUDE.md`, "Como construir".
- **No ar desde 02/01/2027, carimbo 93, com o sim dele:** a têmpera das armas com os itens raros e os três destinos do ovo (aprovada com "pode sim"), a retirada da roda de luta com aposta ("ficou muito ruim") e a retirada das sombras do fogo ("volte para como era antes"). Como funciona: `CLAUDE.md`, "A têmpera". Entrega 2 (raros em escudo, roupa e flecha) só depois.
- **No ar desde 02/01/2027 (carimbo 94), com o sim dele:** o jogo mais intuitivo, seis partes aprovadas em 02/01/2027 ("Pode aplicar todos esses"). Plano em `docs/design/2027-01-02-mais-intuitivo.md`; como funciona em `CLAUDE.md`, "O jogo se explica".
- **Falta ele dizer** se o jogo ficou liso no PC dele (F3 mostra os quadros e a pior travada): aqui não há placa de vídeo para medir.
- **O save está resolvido** (31/12/2026: ele disse que o carregamento está ok). Não precisa mexer nisso.
- **31/12/2026, conta nova (branch `claude/modest-curie-ow3mrs`):** ele pediu a proposta da Torre. Foi mostrada (`docs/design/2026-12-31-torre.md`, com o mapa) e ele disse "não quero fazer a Torre ainda". Fica parada até ele pedir. Nada construído.
- **No ar desde 31/12/2026 (carimbo 88, save v34):** as quatro coisas pequenas que ele aprovou: escolta da Guilda, bandido comum que respeita quem ficou forte, marcas no mapa e escolher o que pegar de quem caiu. Detalhes no `CLAUDE.md`, teste em `teste_miudezas.py`. Para publicar: `tools/publica.sh` e depois `tools/offline.py`.
- **Criação de personagem (pedido dele, "assim como no Kenshi"):** plano em `docs/design/2026-12-31-criacao-de-personagem.md`, aprovado por ele ("pode construir, concordo com suas ideias, faz tudo e depois revisa"). Como funciona: `CLAUDE.md`, "Criação de personagem". No ar desde 01/01/2027 (carimbo 89).
- **Para rodar os testes numa máquina nova:** o Playwright do Python não vem instalado. Num ambiente próprio, `pip install playwright==1.63.0 pillow numpy` (a versão que combina com o navegador instalado).
- **O que ele quer agora:** continuar as atualizações do jogo. Tudo o que ele aprovou até aqui está feito e no ar, então o próximo passo é propor a próxima atualização, em resumo, e esperar o sim.
- **Falta ele contar**, quando jogar: se os duelos estão no ponto, se a caravana dá dinheiro demais ou de menos, se travou no PC dele, e se o jogo sem internet abriu depois de reiniciar o computador.
- **Já recusado, não propor de novo** (além da lista mais abaixo): filtro ou textura na tela, roda de luta com aposta, sombras feitas pelo fogo e pelos lampiões, pistola ou arma de fogo, mestre que ensina golpe, encher os vazios do mapa só por encher, missão que vire lista de tarefa. A sede e a fome mais lentas ele pediu em 24/12/2026 e já foram feitas.
- **Parado, só se ele pedir:** o relevo (ele viu a amostra e deixou quieto), a Torre, a música nova e a terceira entrega do plano do Vazio.
- **Como ele gosta:** publicar só com o sim dele a cada versão, dizer o que foi e o que não foi testado, mandar o link, avisar quando estiver no ar, textos curtos enquanto trabalha.

## 1. Onde está o código (importante)
- **O `main` tem tudo e está no ar** (carimbo 95, save v36, 02/01/2027): a revisão profissional, a criação de personagem, o jogo mais liso, jogar sem internet, os três caminhos (`comercio.js`, `producao.js`, `faccoes.js`, `solo.js`), as armas de longe (um arco por bioma) e o dano em número, as cinco regiões vivas (`vidas.js`), os Cânions com vida (`vilapedra.js`, `cobre.js`), as fogueiras e o menu Construir (`fogos.js`), o comércio de cada bioma (`biomas.js`), O Vazio, o mapa novo, prender gente, o Verde, as construções nítidas, a base, o jogo mais leve, as Dunas, o dia de 31 minutos, o norte do sal e os 28 itens. Comece dele:
  `git fetch origin main` e um branch novo a partir de `origin/main`. O `main` só recebe coisa nova com o sim do Caio.
- **O Mar de Dunas está no ar desde 23/12/2026 (carimbo 63, save v19)**, com as 16 peças do Verde. Fora do `main`: a Entrega 1 da Torre (`claude/admiring-cori-8ta7j4`), os desenhos da Torre (`claude/blissful-archimedes-54l6r4`), e a música com os efeitos (`claude/gallant-noether-cb7lvv`). Só publicar com o sim do Caio.
- **Os 28 itens novos, o dia de 31 minutos e o norte do sal estão no ar desde 23/12/2026** (`utensilios.js`, `teste_itens.py`). **A evolução do personagem (v67, save v22, `habilidades.js`)** está no ar desde 24/12/2026 (carimbo 65). Os outros três da lista esperam a Torre. Ficaram de fora o varal da casa branca (a roupa de criado se compra no Zinco) e a luneta nos destroços da baía (a Marola vende).
- O F3 no PC do Caio mostra 144 fps e pior travada de 8 ms (24/12/2026). A memória subiu, até uns 2,2 GB em uma hora.
- Para publicar: `tools/publica.sh`, que sobe o carimbo. **O 90 já foi ao ar:** um branch antigo pode trazer carimbo menor; confira com o `main` antes. publicar sem subir faria o navegador misturar arquivos velhos e novos.

- **No ar desde 30/12/2026 (carimbo 86, save v33):** a sombra do fogo, os três caminhos e o conserto de 69 animais de longe que estavam invisíveis desde a v73. Detalhes no fim deste arquivo.
- **No ar desde 26/12/2026 (carimbo 85, save continua v32):** o conserto da mira, as armas de longe com um arco por bioma e o dano em número. `docs/design/2026-12-26-arcos.md`. Ele recusou de vez filtro ou textura na tela e arma de fogo.
- **No ar desde 26/12/2026 (carimbo 84, save v32): as cinco regiões que faltavam** (Verde, Cinzas, Baía Seca, Dunas, Tempestade), pedidas de uma vez em 26/12/2026 ("Pode ir fazendo todos sem me perguntar e sem para"). O que há em cada uma: `docs/design/2026-12-26-cinco-regioes.md`; onde mora no código: `CLAUDE.md`.
- **No ar desde 26/12/2026 (carimbo 83, save v31): os Cânions**, a primeira das seis regiões de `docs/design/2026-12-26-regioes-com-vida.md` (depois: Verde, Cinzas, Baía, Dunas, Tempestade; resumo e sim do Caio antes de cada uma). Junto: fogueiras que cozinham em todo lugar, o menu Construir e o que o save de duas horas dele mostrou. Os desenhos de moradores presos e carregados foram ao ar no 84.
- **No ar desde 25/12/2026 (carimbo 74, save v29; no 75, o quadro Luta no Inventário; no 76, fugir com o grupo, quem persegue desiste, a volta pelo portão, o símbolo no balcão e as fichas do menu sem rolar; no 77, a sombra certa de cada um, um zoom mais longe e a passagem no sul da Vila das Fendas; no 78, o som que não trava com bicho quase morto e o baú dos guardas com o que eles juntaram; no 79, todos bebem no poço quando você chega perto e o cacto dá miolo; no 80, os materiais dizem para que servem; no 81, a febre-verde passa em cinco minutos):** na loja e no baú, L3 ou C troca para a mochila do companheiro; O Vazio (`vazio.js`, segunda das três entregas) e as notas nos mapas à venda (viagem, perigos, comércio). Aprovado em 25/12/2026. Ficaram para depois: mapa de minério e mapa velho ou falso.
- **No ar desde 25/12/2026 (carimbo 73, save v28): o mapa novo e os mapas à venda.** É a primeira de três entregas do plano `docs/design/2026-12-25-o-vazio.md`, já aprovado; depois vêm O Vazio e a base estratégica com a caravana.
- **No ar desde 25/12/2026 (carimbo 72, save v27): prender gente.** Os desenhos de quem luta estão todos no ar; os dos moradores (`arte/gente/preso` e `carga`) ainda saem no branch `claude/charming-dirac-fggq08` e entram numa segunda publicação, com o sim dele. Plano em `docs/design/2026-12-25-prisioneiros.md`. Quem cai apaga; corrente, amarras e trapos; gaiola na base; entregar, pedir resgate, fazer falar, dar trabalho, vender ou soltar (`cativos.js`, `teste_cativos.py`).
- **No ar desde 25/12/2026 (carimbo 71, save v26): gente viva.** Plano em `docs/design/2026-12-25-gente-viva.md`, as três partes feitas.
  1. Companheiros que conversam na estrada, contam história na fogueira, têm opinião sobre o que você faz e podem ir embora (`prosa.js`, `conversas.js`, `teste_prosa.py`). O menu diz na cara que ele está descontente e por quê (pedido do Caio).
  2. O segredo do mundo em pedaços que se contradizem: falas, papéis, nove marcas no cenário, o rádio do ônibus e "O que me contaram" na aba Mundo (`segredo.js`, `teste_segredo.py`).
  3. Rivais com nome (`rivais.js`, `teste_rivais.py`). O Riscado saiu do `donos.js` e mora ali.
- **No ar desde 25/12/2026 (carimbo 70, save continua v25): rodada de otimização, testando como o Caio joga.** Achados e consertos: ao continuar um save o herói e o companheiro ficavam invisíveis (1 s aqui, 5 s em internet de 20 Mbps), agora a tela só abre com todos desenhados; a gente de dentro das lojas aparecia com o desenho antigo ao entrar; os desenhos antigos eram baixados e seguravam uns 550 MB à toa, agora são só reserva; os PNG foram encolhidos sem mudar um pixel (`tools/encolhe_arte.py`, a pasta `arte` foi de 594 para 346 MB, bom para o limite do GitHub Pages). Testes novos: `teste_abrir.py`, `teste_sem_travar.py` e nove cenas no `teste_desempenho.py`. Veja "Abertura e memória" no `CLAUDE.md`.
- **No ar desde 25/12/2026 (carimbo 69, depois da segunda análise cega, 7,0/10):** os consertos aprovados pelo Caio. Aviso de save por cima ao dormir, preso solto sai da jaula na hora, corpos longe dos postos, o baú devolve cada arma à sua mão, o mundo anda quando você apaga (`mundoAnda`), falas por raça, óleo no Casco, muro do Ponto Final fechado, mapas e boatos só de lugar longe e desconhecido, fome 28 min e sede 15 min, luta mais legível e prisão repetida com saída. Teste em `teste_critica.py`.
- **No ar desde 24/12/2026 (carimbo 68, save v25):** o Joca de volta, preso no Covil do pedágio, e dois companheiros ao mesmo tempo (`NOSSOS`, `teste_dois.py`); e as prateleiras das lojas com o estoque de verdade (`vitrine.js`, `teste_vitrine.py`). Veja `CLAUDE.md`.
- **Carimbo 67 (24/12/2026, save v24), no ar:** o Sarko, Escamado, no lugar do Joca (no código ele continua `joca`), e a luta mais dura (veja `CLAUDE.md` e `teste_dureza.py`); o corpo e o menu do companheiro (`joca.js`, entrega 2 de 3) e as feridas desenhadas de gente e bicho (`feridas.js`). O próximo save novo é o v25. Os desenhos dos ferimentos estão todos feitos (gente, bichos, três raças com cada roupa e cicatriz). **Espaço:** o projeto tem uns 750 MB e o GitHub Pages aguenta cerca de 1 GB: olhar antes de cada lote grande de desenhos.
- **Carimbo 66 (24/12/2026):** carregar nas costas, os gestos de cavar (`cavar.js`) e o Joca com peso e fôlego (`companhia.js`, entrega 1 de 3). As entregas 2 e 3 do Joca estão em `docs/PENDENCIAS.md`.
- **Carregar nas costas (24/12/2026, `carrega.js`, `teste_carregar.py`):** pedido dele com três prints. Os guardas do portal do Ponto Final também recebem o procurado, o corpo tem desenho próprio nos ombros, o peso dele conta, e as caravanas não ficam mais umas em cima das outras. Junto: peregrino e mascate esperam a conversa inteira, a flecha que erra fica no chão e aparece no mapa redondo, e os corpos não somem ao carregar o save. Só vai ao ar com o sim dele.

## 2. A ordem combinada
O Caio disse em 23/12/2026: "Depois que terminar o que esta sendo feito, pode fazer o verde e depois o mar de dubas e o sal branco".
1. **v61:** no ar.
2. **O Verde (v62):** no ar. As 16 peças desenhadas foram ao ar em 23/12/2026, com as Dunas.
3. **Mar de Dunas e norte do Sal Branco:** plano aprovado em `docs/design/2026-12-23-dunas-e-sal-norte.md`. As Dunas estão **no ar** desde 23/12/2026 (save v19, `dunas.js`, `teste_dunas.py`), com todos os desenhos. Ideias já contadas a ele: as Dunas
   vazias de propósito, o vento que cobre e descobre coisas, um povo que nunca para no mesmo lugar, algo enorme que vive embaixo;
   no sal, a mina por dentro, escura e funda, e subir no farol para ver longe.
4. **A Torre**, com o mapa maior de novo (ele acha o ideal). Mostrar antes a proposta com a imagem do mapa. Ideia: crescer para leste,
   até uns 130000 de largura. As cinco perguntas da história já têm resposta: sim para todas (`docs/PENDENCIAS.md`).

## 3. Perguntas feitas ao Caio e ainda sem resposta (pergunte de novo, uma de cada vez)
1. **Refazer as construções no dobro da resolução?** Ele perguntou se dava, como foi feito com os personagens. Dá. A amostra
   (`docs/design/2026-12-23-amostra-casa.png`, feita por `fazer_casa_amostra.py`) foi mostrada; ele ainda não disse sim. Proposta: o jogo
   aprende a carregar só as construções de perto (tudo no dobro ocupa quatro vezes mais memória), depois as umas 64 peças grandes, com
   variação por casa, e por último as pequenas. **Sugestão feita: fazer antes de terminar o Verde**, para as peças de lá já nascerem assim.
   **Andamento:** uma conta desenha as construções (`claude/blissful-archimedes-54l6r4`), outra cuida do código. O jogo já sabe usar as
   nítidas (`nitido.js`): carrega as que estão perto e solta as de longe. As 38 primeiras já estão no jogo
   (23/12/2026): sete no tamanho certo desde a abertura (`NO_TAMANHO`) e 31 em `NITIDAS`. O lado das muralhas é pintado em `muros.js`.
2. (Respondida: v61, Verde, base e desempenho estão no ar.)
3. Mais para frente: os três começos, e se o mini jogo vira o jogo de vez (`docs/PENDENCIAS.md`).

## 4. O que o Caio gosta, não gosta e já decidiu
- **Conversa:** português do Brasil, simples, sem jargão, frases curtas. Ele não usa terminal e muitas vezes está no celular. Nunca a
  palavra "SaaS". Em trabalho longo, uma linha de aviso de vez em quando. Em toda entrega: o link, o que foi testado e o que não foi.
- **Sandbox, nunca linear.** Missão só sutil, descoberta no mundo; nada de lista, aviso ou trava. "Elas não devem definir a gameplay."
- **Plano antes de fase grande.** Mostrar o resumo (de preferência com imagem) e esperar o sim. Quando ele diz "pode seguir", siga sem
  perguntar a cada passo. Correção pequena entra direto. **Publicar sempre precisa do sim.**
- **Tudo pronto antes de avançar:** revisão e teste de verdade a cada entrega.
- **Visual:** quer mais pixels e mais detalhe, com capricho, mas sem um destoar do resto. Cada pessoa é única, nada de sprite repetido.
  Os protagonistas merecem mais cuidado. Animais criativos, mas "com o pé no chão": partir de bicho real daquele bioma.
- **Mundo:** gostou muito do mundo que muda sozinho e do jeito vivo do Kenshi. Quis o mapa seis vezes maior, com deserto entre as regiões.
  Quer perigo com motivo: rota visada, caminho longo e seguro, riqueza em lugar ruim.
- **Dinheiro:** com mais usos, mesmo que o começo fique mais difícil e caro.
- **O jogo não tem final.** Roda no navegador; baixar foi só conversa.
- **Recusado, não propor de novo:** noite mais clara, sede mais lenta, pausa na mochila e nas lojas, salvar sozinho, dicas dos comandos,
  começo mais fácil, encher os vazios do mapa.
- **Ideia que ele não pediu** vai para o Backlog do `CLAUDE.md`, não para o jogo. Não gastar crédito pago nem disparar agentes sem ele pedir.
- Para decidir, ele costuma pedir para ver: print do mapa, amostra de alguns personagens antes de fazer todos.

## 5. Como testar (o computador da nuvem tem 4 núcleos)
- `bash tools/testa.sh`: todos os testes do mini jogo, três por vez, menos o geral. `bash tools/testa.sh "sal teste_sal.py" "mapa_gente teste_mapa.py 8000 gente"`: só esses.
- `bash tools/testa.sh geral`: o teste geral, **sozinho** e sem Blender rodando (uns 10 minutos; ocupado, ele erra tempos). Se uma falha
  for de tempo (corrida, fogo da Brasa Viva), repita antes de mexer.
- `python3 tests/test_versao.py`. Depois de publicar, abra o site e veja o carimbo e zero erros no console.
- Os testes refazem as fotos. Antes do commit: `git checkout -- $(git ls-files -m | grep -E '/(fotos|prints)/')`.
- Save novo: suba `SAVE_V`, ponha a conversão em `MIGRA` e acerte o número nos testes (`grep -n "SAVE_V\|== 21" teste_*.py`).
- Blender é o `python3` com `bpy`: até quatro processos, `--amostras=11`. Olhe cada desenho antes de aceitar.
- **v61:** todos passaram. No geral, "Shift corre" falhou uma vez e passou na repetição. Não testado: PC do Caio, Xbox de verdade, som de ouvido.

## Histórico das entregas (o mais velho pode estar superado; o que vale é o que está acima)
- **Personagens únicos (22/12/2026): no ar desde a v55.** Cada pessoa tem o desenho dela
  (`gente.py` a `gente6.py`) e os três protagonistas são montados em camadas com mais detalhe (`heroi.py`). Como funciona e como
  fazer um novo: linha do `experimentos/` no `CLAUDE.md`. Se faltar alguma folha em `arte/gente/` ou `arte/heroi/`, é só rodar o
  script com o nome; `python3 teste_gente.py 8000 arquivos` diz o que falta. Sem a folha, o jogo usa o desenho antigo da raça.
- **Sal Branco (v53): publicado em 21/12/2026, com o sim do Caio.** Plano em
  `docs/design/2026-12-21-sal-branco.md`, teste em `teste_sal.py`.
- **Regra nova do Caio:** o jogo é sandbox; missões só sutis, nunca definindo o jogo.
- (Antigo) No ar: carimbo `?v=60`. Na v53: Teste completo com FALHAS: 0 no computador e no site.
- **Estradas (v54, save v10): no ar.** Plano em
  `docs/design/2026-12-22-estradas.md`. Código em `estradas.js`, teste em `teste_estradas.py`.
- **Revisão geral (22/12/2026, pedido do Caio: tudo pronto antes de avançar).** No ar (v54) desde 22/12/2026. Feito: menus com altura fixa, Treino cabendo na tela, nomes
  inteiros, lista do Mundo que acompanha o controle, 15 ícones refeitos no Blender, mochila que se arruma antes de recusar, estrada longe
  do acampamento, sem aviso de "nova tarefa". Também: volume de música e sons, menus maiores em 1920x1080, mapa no
  painel inteiro, a loja de armas sem arma no dia (dava erro ao amanhecer) e o laço que não congela mais quando algo dá erro.
- **v55 no ar (22/12/2026, com o sim do Caio):** personagens únicos, protagonistas, 8 animais refeitos, o mundo que muda.
- **O mapa maior (v56, save v12): no ar desde 22/12/2026, com o sim do Caio.** Plano em `docs/design/2026-12-22-mapa-maior.md`.
- **O dinheiro (v57, save v13): no ar desde 22/12/2026, com o sim do Caio.** Plano em `2026-12-22-dinheiro-e-base.md`, código em
  `dinheiro.js`, teste em `teste_dinheiro.py`. Ficou de fora: escolta paga da Guilda, o passe da Arca (chegou na v60) e a
  base, que é só proposta. Depois: base e a parte grande das regiões (Cinzas, Arca, Torre, Verde), uma por entrega.
- **Imersão (v58): pronta em 22/12/2026** (o Caio disse "pode aplicar tudo"). Código em `imersao.js`, teste em `teste_imersao.py`.
- **As Cinzas (v59, save v14): pronta em 22/12/2026** (o Caio mandou seguir sem perguntar). Plano em `2026-12-22-cinzas.md`, código em
  `cinzas.js`, teste em `teste_cinzas.py`. **A v58, a v59 e a v60 estão no ar desde 23/12/2026, com o sim dele.** O que falta: `docs/PENDENCIAS.md`.
- **Revisão geral de 22/12/2026:** menus que enchem a tela grande, com letra maior; `teste_conversas.py`; a medida do vazio do mapa
  (em `2026-12-22-ideias-do-kenshi.md`). Próximas regiões: Torre e Verde (a Torre espera a resposta sobre a história).
- **Três análises de 22/12/2026**, em `docs/analise/`: imersão (aplicada toda, v58), Kenshi (aplicados os pontos 1, 3 e 4 na v61; o 2,
  encher os vazios, recusado) e história (`2026-12-22-lore-e-historia.md`, 5 perguntas ainda sem resposta).
- **APROVADAS em 22/12/2026 (animais: estilo aprovado, os 25 modelados, os 8 de hoje ligados no jogo; base só depois do dinheiro):** `docs/design/2026-12-22-animais.md` (refazer os 8 e criar novos),
  `2026-12-22-rotas-e-riquezas.md` (entra com o mapa) e `2026-12-22-dinheiro-e-base.md` (preços, gastos, dívida; a base depois).
- **O que cada queda deixa (v61, save v16): pronta em 23/12/2026, no ar.** Código em `destino.js`,
  teste em `teste_destino.py`. Depois vem o Verde (v62): veja `docs/PENDENCIAS.md`.
- **A Arca (v60, save v15): construída em 23/12/2026.** Plano em `design/2026-12-23-arca.md`, código em `arca.js`, teste em
  `teste_arca.py`. De onde vem a água, a voz do rádio e quem manda lá ficaram de fora: esperam a resposta dele sobre a Torre.
- **Ideia nova do Caio, plano mostrado e ESPERANDO A RESPOSTA DELE ("Três começos"):**
  - Cada raça com começo e história própria. Humano: como hoje, fugido das Correntes perto do Poço/Posto 7 (era
    carregador de caravana vendido por dívida). Escamado: nas planícies de sal, fugindo de uma turma das Correntes que
    raspa sal (nasceu nas colônias do sal, procura parentes). Casco: acorda no Cemitério de Naves sem memória e com pouco
    óleo, religado por engano por um catador; a Guilda da Odete fica perto.
  - Os personagens das duas raças que o jogador não escolheu aparecem no mundo e viram companheiros (como o Joca:
    seguem, ordens, mochila própria) por uma missão. Humano: guia de caravana presa na Vila do Trilho; recuperar a
    carroça dela numa toca de hienas. Escamado: um dos presos de "Os Escamados das Correntes"; ao libertar, ele pede
    para ir junto. Casco: desligado no Cemitério de Naves; juntar peças e óleo para religar (usa o conserto que já
    existe). O Joca continua à parte. Saves antigos mantêm o começo de hoje (subir o save com `MIGRA`).
  - Sugestão feita: fazer o Sal Branco primeiro e o Escamado começar na Vila das Fendas; se o Caio quiser agora, o
    Escamado começa na Salina e muda depois. Os nomes dos três seriam inventados, se o Caio não escolher.
  - O Sal Branco já foi feito, então o Escamado pode começar lá. Falta o sim dele para os três começos.
- Opcional pendente: refazer `arte/casco.png` (folha vestida dos Cascos selvagens) com a placa da coxa nova (~25 min).

## Como cada parte funciona (da v42 à v55)
- (Antigo) carimbo `?v=52` (antes `?v=51`: (v50, Carga e máquinas, mais a revisão de 21/12, abaixo, save continua 8 com campos novos opcionais). Save na versão 8 (v46: lugares espalhados, `MIGRA[7]`). Antes, versão 7 (`SAVE_V` em `jogo/salvar.js`, com `MIGRA`;
  a v7 trouxe `treino`, os atributos e habilidades).
- Última entrega (19/12/2026, pedidos do Caio):
  - Sem vídeos: menu, abertura, sono e diário só com imagens com zoom lento. Título com **Carregar jogo**.
  - Menu de Opções com largura fixa. Quadros do equipamento sem nada vazando; cunhas como símbolo e valor.
  - **HUD novo** com moldura de madeira: medalhão do coração com vida (com rastro do que perdeu) e fôlego, mostradores
    redondos de fome, sede, sono, cantil, flechas e lampião, rosto do Joca. **Minimapa redondo** no canto de baixo à
    esquerda (Opções → Minimapa), com o nome do lugar.
  - **Treino** (nova aba do menu): Força, Agilidade e Resistência, e nove habilidades (Lâminas, Lanças, Clavas, Arco,
    Bloqueio, Esquiva, Furtividade, Mineração, Comércio). Sobem fazendo, de 1 a 30, devagar depois do começo.
    Código em `jogo.js`: `TREINO`, `treina(k, q)`, `tk(k)`, `efeitosTreino`, `passoTreino`.
  - **Combate: cada golpe acerta um alvo só** (`acerta` em `jogo.js`: o travado/alvo da briga, senão o mais à frente e
    mais perto). A investida da Couraça continua pegando vários.
  - **Guardas defendem:** os dois da Ferrugem (lança) e os dois do portal do Ponto Final (espada) brigam com bandido ou
    bicho que chegue a 560 do posto (`passoGuarda`, `ameacaDoPosto`), revidam e voltam ao posto. Caídos, levantam
    depois da briga. Joca e guardas viram para o alvo antes de golpear (`miraNoGolpe`); com bicho, esperam o bote.
  - Hienas mais fortes. A Presa da Ossada saiu do chão: cai da primeira Couraça derrubada.
  - **Ponto Final novo:** casas no dobro do tamanho (hoje desenhadas já grandes, em `arte/nitido/`), muralha
    nos quatro lados com o portal ao norte como única entrada, e as três lojas em casas de verdade espalhadas (forja do
    Bento a oeste, Lauro a leste, Íris ao sul), cada uma com balcão na porta e placa pendurada. Ruas sem casas no meio.
- **v42, Caminho A (mais deserto, 20/12/2026):** Vila do Trilho a leste do portal (Velha Joana com loja e cama,
  Tobias, poço, fogueira), Oásis da Palmeira Torta ao sul (lago para beber, tamareiras, hienas com a Hiena-mãe e o
  esqueleto do chefe da estação com a chave), trilhos (`FERRO`) até a Estação Velha, e a boca para os **Túneis da
  Estação** (camada de baixo: `eu.sub`, salas em `SALAS`, `TUNEL`, `dentroTunel` em `mundo.js`; colisão presa nas salas
  em `empurra`). Lá embaixo: as Correntes, os Escamados Sesh e Varo presos, o chefe **O Capataz** (3 fases em
  `fasesDoChefe`: apito com dois reforços a 66%, fúria com raio a 33%; lendária Elo Partido) e o cofre do trem.
  Missão **A meia âncora** (Dimas → Joana → esqueleto → cofre → entregar ao Ruço ou esconder com a Tonha) e
  **Os Escamados das Correntes**. **Quadro do Ponto Final** com 4 procurados (`QUADRO`): revistar dá a prova, o quadro paga.
- **v43, Caminho B (facções e contratados, 20/12/2026):** fama com quatro grupos (`GRUPOS` em `jogo.js`: Ferrugem,
  moradores, Império da Arca e bandidos; `G.rep.imperio`, `G.rep.bandidos` começa em -0.2). A **Lua, a atravessadora**
  (no bar) vende a proteção dos bandidos e tem loja própria: com fama "Conhecido" entre eles, o bando do Brasa só
  cumprimenta (`amistoso(b)`); bater num deles acaba com a paz (`irritado`). As Correntes e os procurados nunca ficam
  amigos. O **Cobrador do Dízimo** aparece no portal de três em três dias (8h às 17h): pagar sobe o Império e baixa um
  pouco moradores e Ferrugem; a taxa muda com a fama (5%, 10% ou 20%). Moradores "Odiado": as lojas da cidade não vendem.
  **Mercenários** no bar (`MERCS`): Ravi (lança, fica longe e recua), Brita (espada, bloqueia muito) e Pequi (arco,
  atira de longe), três dias por contrato, um de cada vez (`G.merc`, `falaMerc`, `dispensa`, `fimDoContrato`).
- **v43 (junto), Caminho C (casa própria, 20/12/2026):** a **casa da porta azul** na rua de baixo do Ponto Final (`minhaCasa` e
  `placaCasa` em `mundo.js`; a placa com a chave é a entrada, `usa: 'casa'`). A Tonha aluga (20 cunhas por 7 dias,
  `G.casa = { dono, ate }`, `alugaCasa`, `fimDoAluguel` no amanhecer) ou vende (12 sucatas, 6 lenhas e 60 cunhas,
  `compraCasa`). Dentro (`falaCasa`): **cama** (`dormir(true, true)`: cura mais), **baú** (`G.bau`, grade 10×8, abre no
  painel como loja com `bau: true`, sem preço; U passa o item inteiro de um lado para o outro) e **bancada**
  (`bancada('casa')`: afia com sucata da mochila ou do baú). **Fio das armas:** cada golpe corpo a corpo que acerta gasta
  `it.gasto` (+0,005, `gastaFio`); o dano cai até 35% (`armaDe` em `itens.js`); o painel diz em palavras (`fioDe`:
  afiada, com fio bom, com o fio gasto, cega); o Bento também afia por cunhas. Save: `casa`, `bau`, e `g` no item.
  Aluguel vencido não some com nada: o baú fica guardado.
- **v44, Lote 1 dos pedidos de 20/12/2026 (correções rápidas):**
  - **Fingir de morto:** sem água ou sem vida você não volta mais para o poço. Desmaio de sede: acorda horas depois
    no mesmo lugar, com um gole. Nocaute: acorda no mesmo lugar; bandido revira os bolsos (cunhas e comida), bicho
    perde o interesse e volta para a toca. Depois do nocaute `eu.furtivo` (30 s) deixa bandidos e feras sem te ver, até você andar 700 px de onde caiu
    (`eu.furtivoEm`); o desmaio de sede não dá furtivo.
  - **Caixa das lojas:** cada vendedor tem cunhas (`CAIXA` em `painel.js`, de 60 a 380, volta todo dia em
    `abasteceLojas`); comprar enche o caixa, vender esvazia; sem cunhas ele não compra. O cabeçalho mostra "N em caixa".
  - **Organizar a mochila:** botão no cabeçalho, tecla O ou LT (`organiza()` em `painel.js`: junta pilhas e chama
    `rearruma`; com o cursor no baú, arruma o baú).
  - **Flechas de volta:** flecha que acerta fica cravada (65%, `o.cravadas`) e cai no chão quando ele cai (`derruba`);
    flecha que erra cai no chão 75% das vezes.
  - **Trocar de arma com um botão:** F ou L3 (`trocaArma`) troca a Mão com a Segunda arma.
  - Painel do corpo: a seção de baixo virou "Proteção da roupa (não é ferimento)", com "nenhuma" no lugar de 0%.
  - **Começo de prisioneiro:** `novoPreso()` em `itens.js`: trapo de pano (`tanga`, calça curta), descalço, sem camisa,
    sem mochila (bolsos 4×2). Uma **Mochila velha** fica no chão perto do poço; pegar com E já veste (se não tiver
    mochila). O visual sai de `trocasDaRoupa(corpo, nu)` (só o jogador): camisa e botas viram a cor da pele (`'=pele'`),
    e `semMochilaECurta` em `jogo.js` apaga a mochila desenhada na folha (o que fica sobre as costas vira pele, o que
    sobra para fora e o contorno solto somem) e pinta de pele a calça abaixo do joelho.
  - **Contrabando:** Erva-de-sal, Pólvora em saco e Lingote da Arca (`ilegal: true` em `itens.js`). Só a Lua e a
    Armaria da Ferrugem compram e vendem (`ilegal: true` em `LOJAS`); as outras lojas recusam. Vem de revistar bandidos
    e, raro, dos montes de sucata. O **Cobrador do Dízimo** revista quem passa perto com contrabando (metade das vezes,
    uma por dia) ou quem fala com ele, e toma tudo (Império -0,15); com fama alta no Império ele não revista.
- **v44, Lote 2 (animação, mapa e sombras):**
  - **Passo preso no chão:** `PASSO_Q` (montado depois de `PISA`) mede, por direção e quadro, quanto o pé apoiado anda
    para trás (`EXTRAS_INFO.ancoras`); `move()` avança o quadro pela distância andada usando esse tamanho de cada quadro
    (antes era um tamanho só). Escorregão medido do pé: de 5 a 10 px por quadro para menos de 2,3.
  - **Mancar do lado certo:** `machuca('pernas')` sorteia `eu.ferida.lado` ('e' ou 'd'). Com a perna machucada
    (>0,4, andando) o passo na perna ruim é curto e rápido, o da boa é longo, e o tronco afunda 2 px quando a ruim
    pisa (`f.manca`, usado em `desenhaPessoa`). O painel diz "Perna esquerda/direita" e pinta só essa perna no
    bonequinho; o cabeçalho diz "Machucado" (não "Inteiro") quando há ferida com a vida cheia.
  - **Mapa novo** (`desenhaMapaEm`): papel envelhecido (`pergaminho()`), chão em sépia, névoa macia no que nunca foi
    visto (`NEVOA`), medalhões com desenho por tipo de lugar (`iconeMapa`), nomes que não se cobrem (`rotuloLivre`),
    rosa dos ventos, moldura dupla, veios como losangos, você como seta vermelha. De perto (zoom 4 e 8) aparecem as
    lojas, o bar e a casa do Ponto Final (`MAPA_CIDADE`). Os túneis só aparecem quando você está embaixo.
  - **Sombras da cidade:** a sombra de contato usa a largura do pé da peça (`peDaPeca`, lê os pixels uma vez), não a
    largura da imagem (palmeiras, placas e lampiões tinham elipses enormes); a sombra comprida das casas é encurtada
    (`f = 220 / oy` em `sombraLonga`), porque a imagem vista de cima inclui o telhado (fazia faixas escuras na rua).
- **v45, Lote 3 (lojas e bar com interior):**
  - As barracas na frente das casas saíram. Cada loja (forja do Bento, casa do Seu Lauro, casa da Dona Íris) e o bar
    A Última Gota (agora num sobrado com placa de caneca) têm uma porta na rua: "Entrar" leva para uma sala de dentro,
    na mesma camada de baixo dos túneis (`eu.sub`). As salas ficam em `CASAS` (`mundo.js`, abaixo dos túneis, longe umas
    das outras) e são pintadas por `pintaCasas` (parede de reboco com vigas, piso de tábua, porta acesa embaixo);
    móveis em `pecasDeDentro` (balcão, estantes por loja, porta). `casaEm(x,y)` diz em que sala você está.
  - Dentro: o vendedor atrás do balcão; no bar, a Tonha, a Lua, os três mercenários e mesas. Fora do bar ficam os
    fregueses nas mesas da rua. "Sair para a rua" volta para a porta. De noite as lojas dizem "Tá fechado!" na porta.
  - No mapa e no minimapa, dentro de uma casa você aparece na porta (`ondeNoMapa`). A luz de dentro é quente e pouco
    escura. Dormir na Tonha acorda dentro do bar. Save guarda `eu.sub` e a posição (sem mudar a versão do save).
- **v45, boneco sem roupa e clima (pedido do Caio: o prisioneiro tinha "mochila de pele" e tênis):**
  - O jogador agora é desenhado em camadas feitas no Blender (`fazer_sprite.py --camadas`): corpo sem roupa (descalço,
    com dedos, peito à mostra), e por cima só o que está vestido: trapo (calção de pano rasgado) ou calça, botas,
    camisa e mochila. Atlas em `sprite-detalhado/nu/andarilho` e `mvp-deserto/arte/escamado_nu`; `folhaDoJogador`
    monta a folha. Os NPCs continuam com a folha vestida antiga. **Publicado na v45 ainda sem os atlas** (o render
    leva ~1 h por raça): `NU_ARQ` está vazio e o jogador usa a reserva (`trocasPintadas` + `semMochilaECurta`, a
    pintura por cima da folha vestida). Quando os atlas ficarem prontos, é só preencher `NU_ARQ` e publicar. **Feito na v46:** os dois atlas (andarilho e escamado, 2064 quadros cada) estão em `NU_ARQ`.
  - **Clima** (`clima()`, `passoClima` em `jogo.js`; `frio` nas roupas e `frioDe` em `itens.js`): de 9h às 17h o sol
    pega na pele que a roupa da cabeça e do tronco não cobrem (`solDe`); a pele exposta vai queimando (`G.queima`):
    queimado, a sede sobe mais e a vida não volta sozinha; sara na sombra e de noite. De noite (e no fim da tarde)
    faz frio conforme a roupa (`frioDe`, soma das 4 partes; o Escamado sente mais): com frio, o fôlego volta devagar,
    fome e sono sobem mais rápido, a vida não volta, e o boneco treme. Teto (casa, túnel) e fogueira acabam com o frio.
    Descalço de 11h às 15h30 a areia queima: correr cansa mais. O HUD mostra o sol e o frio (mostradores) só quando
    pesam; o painel do Corpo tem Sol, Frio e Pés; o detalhe da roupa diz se protege do sol e se esquenta à noite.
- **v46, mapa:** a folha do mapa tem duas versões (`M.mapa` em cima, `M.mapaSub` com os túneis e as salas, usada
  no mapa e no minimapa só com `eu.sub`), então o retângulo de papel que tapava os túneis sumiu; a muralha do Ponto
  Final (`MURALHA` em `mundo.js`, coordenadas da planta, passadas por `estica`) é um traço com o vão do portal; os
  medalhões são todos desenhados antes dos nomes, e um nome sem lado livre vai para o lado que cobre menos.
  O teste `fecha_tudo` espera o jogo fechar antes de apertar Esc de novo (no site, um Esc a mais abria a Pausa).
- **Correções de 21/12/2026 (pedidos do Caio, carimbo `?v=49`; a v50 saiu com `?v=50`):**
  - **Loja que acaba:** comprar a última unidade de um item marca `G.esgotou['loja:id'] = G.dia` (gancho `esgotou` do
    `ctxPainel`, chamado por `acabou` em `painel.js`). `abasteceLojas` não traz esse item por 3 a 5 dias. Salvo no save.
  - **Estoque que muda:** `abasteceLojas` sorteia todo dia o que cada loja tem (85% de chance para pilhas, 70% para o
    resto) e `novaLoja` sorteia quanto. `abasteceLojas(true)` traz tudo (menos o esgotado), para os testes.
  - **Chinelo:** `sandalias` tem `sola: true`; `trocasDaRoupa` usa a camada `sandalia`, que `folhaDoJogador` tira das
    botas com `soDaSola` (só a sola e uma tira; o pé fica à mostra).
- **Revisão de 21/12/2026 (pedido do Caio: "pense como eu"):** comida e coisa de pilha voltam à loja no outro dia
  (peça única ainda demora 3 a 5); bichos de carga no mapa, no minimapa e na ficha do personagem; a bênção do peregrino
  e a água da caravana têm fala de Casco (a bênção não conserta chapa); o Casco "religa" ao acordar.
  Achado: toda roupa de tronco era a mesma camiseta e toda roupa de perna a mesma calça; no Casco o joelho furava a
  calça. **Resolvido na v52** (abaixo).
- **v52, roupas com forma própria (pedido do Caio: "Refazer as roupas"):** no Blender (`fazer_sprite.py`,
  `ROUPAS_NOVAS`, `roupas_tronco`, `roupas_braco`, `roupas_perna`) há colete sem manga (também a brigantina), jaqueta
  de gola e manga comprida, peitoral de chapas com ombreiras, túnica com cinto e aba, sobretudo até o joelho e
  caneleiras de ferro por cima da calça. O item diz a forma (`forma` em `itens.js`); `trocasDaRoupa` põe a camada
  certa em `_eu` e `ondeCamada` acha a camada no atlas das roupas (`NU_R`, de `NU_ROUPAS`: `nu/andarilho_roupas`,
  `arte/escamado_roupas`, `arte/casco_roupas`), que carrega depois da abertura (até lá sai camisa). Bata e manto
  continuam camisa. No Casco, a placa da coxa agora é presa na coxa e o atlas do Casco foi refeito com `base`, `trapo`
  e `calca` (sem buraco no joelho). A folha vestida dos Cascos selvagens (`arte/casco.png`) é a antiga.
  Gerar: `fazer_sprite.py --camadas --amostras=24 --quais-camadas=colete,jaqueta,placas,tunica,sobretudo,grevas
  --saida=...` (umas 40 min por raça; o Casco com `base,trapo,calca,` na frente leva uns 60).
- **v50, "Carga e máquinas" (aprovada, da proposta `docs/design/2026-12-20-expansao-proposta.md`):**
  - **Posto da Guilda** (`LUGAR.guilda`, entre o oásis e o Cemitério, com trilhas): galpão, estábulo, bandeiras, poço,
    fogueira. A **Odete da Guilda** (`odete`, `falaGuilda`) tem o Armazém (`LOJAS.guilda`: forragem, óleo, kit de reparo,
    o básico) e vende os bichos de carga.
  - **Corcunda e Garapa** (`CARGA`, `CARGAS`, no **fim** de `FERAS`): só carregam, ninguém monta. Compra por
    `compraCarga`; conversa `falaCarga` (abrir a carga como baú, fica/vem, forragem, água, enfaixar, ver como está).
    Fome, sede (bebem sozinhos perto de água, `AGUAS`) e ferimento (`passoCargas`); carga pesada deixa lento
    (`cargaRitmo`). Caídos levantam depois (não morrem). Bandido que te derruba pode levar o item mais caro da carga.
    Save: `d.cargas` (dono, modo, posição, fome, sede, ferido, a grade).
  - **Cemitério de Naves** (`LUGAR.naves`, `NAVES` em `mundo.js`): cinco naves para revirar uma vez por dia
    (`revistaNave`, `G.naveVista`), montes de sucata boa (`boa: true`, dão mais e às vezes óleo). A nave 1 tem um braço de
    Casco e a nave 3 uma perna (uma vez só, `G.q.pecasNave`).
  - **Raça Casco** (`RACAS.casco`, `maquina: true`, `ehMaquina`): não come nem bebe; a fome vira **óleo** e a sede vira
    **calor** (sobe no sol forte, desce na sombra e de noite). Não sangra (faísca e óleo), não sara sozinho: conserta com
    kit de reparo, na bancada da casa ou com a Odete. Mais forte e carrega mais, mas mais lento e cansa mais ao rolar.
    Braço e perna de Casco (`pecaCasco`) melhoram força e passo. Império desconfia (-0.3), Ferrugem gosta (+0.15).
    No painel: Óleo, Calor e Descanso. No HUD, os mostradores de óleo e calor.
  - **Cascos selvagens** (no **fim** de `BANDIDOS`, `grupo: 'cascos'`, `folha: 'casco'`): guardam as naves, lentos e
    duros; não fogem, não dormem, não mexem na fama; desmontados dão sucata, chapa, óleo e às vezes uma peça. Derrubado
    por eles, você acorda no mesmo lugar (`ev.por === 'casco'`).
  - Arte nova: `arte/casco` e `arte/casco_nu` (paleta `cores_casco.json`), `arte/corcunda`, `arte/garapa`
    (`fazer_feras.py`), e as peças `nave`, `ancora`, `mastro`, `estabulo`, `bandeira_guilda` (`fazer_cenario.py`).
- **v48, Lote 5 "o deserto vivo" (aprovado pelo Caio em 20/12/2026, os quatro grupos):**
  - **Tempestade de areia** (`tempestadeDoDia`, chance de 1 em 3 por dia a partir do 2º, `G.tormenta`; `forcaTormenta`,
    `passoTormenta`, `desenhaTormenta`): aviso antes, vista curta, mais sede e passo mais lento no vento, inimigos enxergam
    menos (`visTorm`), minimapa coberto de poeira, pegadas e rastros apagados. Abrigo atrás de pedra grande ou peça a
    oeste, ou num túnel (`abrigado`, `ABRIGA`). No fim, a areia mexida descobre um casco ou uma ossada (`areiaMexe`).
  - **Achados** (`G.achados`, salvos; `ACH`, `BILHETES`, `semeiaAchados`, `repoeAchados` todo amanhecer, `abreAchado`):
    mochila de quem não chegou, garrafa com bilhete, cofre enterrado (só aparece marcado no mapa ou de perto; precisa de
    picareta), casco e ossada. O mapa de garimpo também marca o cofre mais perto (X vermelho).
  - **Gente cruzando o mapa** (`viajantes`, `VIAGEM`, `comecaViagem(tipo?)`, `passoViajantes`; nada vai no save):
    caravana (vende água, ensina o caminho, conta notícias), mascate (loja `LOJAS.mascate`, "O fardo do mascate") e
    peregrino (lore, bênção uma vez por dia). Andam em fila, deixam rastro (`G.rastros`, some em 1 dia), acampam de noite
    com fogueira que se vê de longe (luz, aviso, ponto no minimapa).
  - **O que acontece sem você** (`cenaDeBriga`, `G.cenas`; `tocas`, `trilhaAte`, `trilhasDoDia`, `G.trilhas`;
    `passoSemVoce`, `desenhaSemVoce`): perto de metade dos amanheceres, longe de você, uma briga de bandido com hienas
    deixa corpos (`deixaCarcaca`), sangue, uma arma no chão e a pegada da hiena que fugiu indo para a toca. Cada bando de
    hienas tem uma toca (buraco com ossos), e todo dia trilhas de pegada levam até ela. Cenas e trilhas não vão no save.
  - **Detalhes:** miragem de oásis ao meio-dia que some quando você chega perto (`passoMiragem`, `desenhaMiragem`);
    pássaros ciscando que voam quando você chega ou corre (`passoAves`, `desenhaAves`, `som.revoada`); olhos que brilham
    no escuro (`desenhaOlhos`) e uivo de hiena de noite (`passoNoite`, `som.uivo`); duas luas com fase no relógio do HUD
    (`LUAS`: Lua Grande 12 dias, Lua Menina 6; `desenhaLuas`, `luar` clareia a noite). A cada 12 dias (dia 7, 19, 31...)
    as duas ficam cheias (`duasCheias`, `noiteBrava`): aviso ao anoitecer, hienas enxergam e vão mais longe, uivam mais.
  - Fogueiras de bandido no deserto (da proposta) **não** foram feitas: só os acampamentos dos viajantes.
  - Corrigido: clicar num botão de menu que já tinha fechado dava erro (`escolhe` sem `G.menu`).
- **v47 (pedidos do Caio em 20/12/2026):**
  - **Cartaz de chefe/líder** saiu do meio da tela: `#cartaz` no canto de cima à direita, entra deslizando e some em 4 s.
  - **Jogo só pausa no menu de pausa:** mochila, lojas, baús, conversas e o mapa deixam o mundo andar. `passo` roda o
    mundo sempre; `G.semMao` (menu, painel ou fala abertos) troca a entrada do jogador por `NADA` (proxy que responde 0).
    Só os `abreMenu` com `pausa: true` (pausa, opções, espaços, textos, importar) param o tempo (`pausado()`).
  - **Inimigo não larga a luta do nada:** quem apanha fica com raiva 15 s (`o.raiva`); bicho entra na briga com ameaça a
    200 px e só desiste se estiver longe de casa **e** você tiver fugido (ou muito longe de casa, ou quase morto, `f.fugiu`);
    bandido só desiste a 2200 (3200 bravo) de casa e com você a mais de 700.
  - **Dinheiro é item:** `cunha` em `itens.js` (pilha de 500, quase sem peso, não se vende). `corpo.cunhas` virou
    getter/setter (`moedasNaMochila`) que conta e mexe nas cunhas da grade; save antigo com número vira pilha.
  - **Interior da casa própria:** sala `casa` em `CASAS` (`mundo.js`), com cama (`usa:'cama'`), baú (`bauCasa`, a grade
    `G.bau`), bancada (`bancadaCasa`), prateleira, mesa e tapete; a placa da casa passa a ser a porta (`entraCasa('casa')`).
  - **Ordens de combate** (`TATICAS`: junto, frente, longe, protege, recua; `daOrdem`, `ordensDe`, `abreOrdens`): tecla O
    ou segurar Select (toque curto em Select segue abrindo o menu do personagem). Também na conversa do Joca e do contratado.
    `passoAmigo` escolhe alvo por tática e espalha a equipe (cada um pega um); `lugarNaFila` põe cada um no lugar certo
    quando não há briga; `pesoAlvo` faz bandidos e bichos preferirem quem está na linha de frente e evitarem quem fica
    fora da briga. Contratado vem com tática pelo estilo (Pequi longe, Brita frente, Ravi junto).
  - **Mochila do Joca** (`MOCHILA_JOCA`, 9×6, salva em `d.joca.grade`, mais `arma2` e `tatica`): "Abrir a mochila dele"
    abre o painel lado a lado (`aoFechar` → `arrumaJoca`: melhor arma de perto na mão, arco nas costas). Na tática
    "De longe" ele troca para o arco e gasta as flechas da mochila dele; sem flecha avisa e volta para a arma de perto.
    A palavra da tática aparece ao lado da barra do companheiro no HUD (barra do contratado também).
- **v46, Lote 4 (otimizar o que já existe, pedido do Caio em 20/12/2026):**
  - **Mapa espalhado:** os lugares do começo saíram do canto de cima à esquerda. `NOVO` em `mundo.js` diz o novo centro
    (na planta) de Poço, Cisterna, Posto 7, Acampamento, Ferrugem, Pedreira, Salina e Ossada; `estica` leva cada lugar
    inteiro (o que está no `RAIO` dele) e deixa o que é solto (sucata, veios, pedras, bichos) onde estava. `esticaVelha`
    é a de antes (usada no `MIGRA[5]`), `migraV46` converte um ponto do mapa da v45 para o da v46 (`MIGRA[7]`, save v8:
    posições do jogador, cachorro, Joca, mercenário, bandidos, chão, fogueiras e o que já foi visto em volta de cada
    lugar). As trilhas do começo são refeitas por `curva` (mesmas pontas, curva leve), com um lampião no meio de cada
    uma; pedra, arbusto e sal em cima delas saem. Mais três salinas (`SALINAS0`), 12 veios novos e 8 montes de sucata
    soltos no deserto grande, sempre no **fim** das listas (o save guarda veios e montes pela ordem).
  - **Ritmo:** sucata volta em 3 dias (`amanhecer`); ferro e sal a cada 2 dias, cobre a cada 3 (`MINERIO.cada`).
  - **Carcaças** (`G.carcacas`, salvas): bicho morto vira carcaça 1,5 s depois (o bicho fica `oculto` até voltar);
    bandido que não levantou vira carcaça quando o bando volta de manhã (`levanta`, com `morreuT` do `derruba`).
    Fresco no 1º dia, esverdeado com moscas no 2º, escurece com a ossada aparecendo até o 4º, só ossos até o 7º, depois
    some (`idadeC`, `desenhaCarcaca`, `quadroPodre` guarda o quadro tingido, `caixaCaido` mede o corpo para a ossada).
    Cheirando (meio dia a 3,5 dias), urubus rodam em cima (`desenhaUrubus`) e os carniceiros (`carniceiro` no `FERA`:
    hiena, raposa, fuçador) que passam a até 2600 vão comer (`carcacaPerto`, `f.come`); comer envelhece a carcaça.
  - **Dois bichos:** Raposa-do-sal (pequena, foge de gente, `foge`) e Fuçador (porco-da-areia de presas, `neutro`: só
    briga depois de apanhar, investe). Feitos no `fazer_feras.py` (`raposa`, `fucador`; orelha `grande`, cauda `peluda`,
    extra `presas`). Ficam no **fim** de `FERAS` (o save guarda os bichos pela ordem).
  - **Biscoito com necessidades:** `CAO.fome`, `CAO.sede`, `CAO.ferido` (`passoCao`): bebe sozinho perto de poço,
    cisterna, oásis ou cidade; com fome ou sede demais fica fraco (não briga, anda devagar); ferido anda mais devagar e
    sara em 2 dias. Na conversa: dar carne, pão, água do cantil, enfaixar a pata (trapos), fazer carinho (mostra o estado).
  - **Dano em número** na mochila e no menu do personagem ("Dano 10"); **comparação na loja** e na mochila com o que
    está em uso (`comparaCom` em `painel.js`: ▲ melhor, ▼ pior). **Mapas à venda** (`mapaRabisco`, `mapaGarimpo` em
    `itens.js`; Zuleica, Lauro, Ferrugem): revelam o lugar mais perto ainda não visto ou os 6 veios mais perto.
  - **Assalto ao cair para bandido:** além das cunhas e da comida, o mais perto leva a peça mais valiosa (roupa vestida,
    menos o trapo, ou item da mochila de valor 6+), em `b.leva` (salvo); revistar devolve.
  - **Card do Corpo saiu:** o estado e os ferimentos aparecem embaixo do boneco no menu do personagem (`persEstado`), e
    o retrato com a raça foi para a aba Treino (`trRaca`).
- Lore: as perguntas foram respondidas no fim de `docs/design/2026-12-18-lore.md` (Sefar, duas cidades, sem final...).

## Decisões do Caio (19/12/2026)
1. Os Guardas da Ferrugem ficam, e agora defendem.
2. O jogo **não tem final**: crescer em conteúdo para demorar a completar tudo.
3. A lore foi preenchida pelo Claude, a pedido dele.

## Como testar e publicar
1. Na raiz: `python3 -m http.server 8000`.
2. `python3 jogo/teste_geral.py`: precisa terminar com `FALHAS: 0` (uns 9 minutos).
   No Playwright, abra o Chromium com `executable_path='/opt/pw-browsers/chromium'` se o padrão falhar.
3. `sh tools/publica.sh "mensagem"`: sobe o carimbo, faz o commit e publica no `main`.
4. Uns 2 minutos depois, rode o teste contra o site: `URL=https://salgadocaio03-commits.github.io/rahal/ python3 jogo/teste_geral.py`.
5. As fotos do teste ficam em `jogo/prints/` e entram no git.

Dicas: o teste do fogo da Brasa Viva às vezes falha por tempo; rode de novo antes de mexer. Fontes: Cinzel nos títulos e Alegreya Sans no texto, em `fonts/`.

## Depois da análise cega (22/12/2026)
- Relatório de um avaliador que não conhecia o jogo: `docs/analise/2026-12-22-analise-cega.md`. Nota 5,5.
- Corrigidos: memória que crescia sem parar, tela preta ao cair com algo aberto, sair sem perguntar, espada recusada, ficha atrasada, barra branca.
- **O Caio recusou** (22/12/2026) as sugestões de design do avaliador: noite mais clara, sede mais lenta, menus que pausam, salvar sozinho, dicas dos comandos, começo mais gentil. Não fazer nem propor de novo.

## O mundo que muda (v55, save v11), 22/12/2026
- Aprovado pelo Caio e construído: `donos.js`, `montaDonos` em `mundo.js`, teste em `teste_mundo.py`. Plano em `docs/design/2026-12-22-mundo-que-muda.md`.
- No ar desde 22/12/2026.

**No ar desde 30/12/2026 (carimbo 86):** a luz do fogo e dos lampiões que para nas paredes e faz sombra (`luz.js`, ligada, com o botão "Sombras do fogo" nas Opções; teste em `teste_luz.py`).

**Também no carimbo 86, save v33:** os três caminhos aprovados pelo Caio (plano em `docs/design/2026-12-29-tres-caminhos.md`): a caravana própria e a produção na base, as facções com posto e traição, e a carreira solo (duelos, roda de aposta, três bichos únicos, lugares fechados, encaixes, parede de troféus e roupas únicas). O Caio recusou mestre que ensina golpe. Testes: `teste_comercio.py`, `teste_base.py`, `teste_faccoes.py`, `teste_solo.py`. Tudo desenhado e testado em 30/12/2026. **Erro achado e corrigido na revisão:** 69 animais de longe (postos na v73) não estavam na lista `gente` e ficavam invisíveis, atacando; bicho novo que entre em `FERAS` entra em `gente` sozinho pela linha depois de `UNICOS` em `jogo.js`, e `teste_mapanovo.py planta` acusa se faltar algum. Roupa de tronco, pernas ou pés precisa de `cor` na ficha, senão vestir para o desenho (`teste_solo.py roupas`).

**No ar desde 30/12/2026 (carimbo 87):** o botão "Jogar sem internet" (`offline.js`, `sw.js`, `tools/offline.py`), pedido pelo Caio para jogar num cômodo sem internet. Depois de subir o carimbo, rode `python3 tools/offline.py` antes do commit.
