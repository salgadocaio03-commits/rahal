# O que está pendente (23/12/2026)

Complementa `docs/PASSAGEM.md`. Levantado a pedido do Caio, dos documentos, do Backlog e da conversa. Ao terminar ou recusar um item, tire daqui.

## Em construção (ordem pedida pelo Caio em 23/12/2026)
1. **O Verde (v62):** publicado em 23/12/2026. As 16 peças desenhadas foram ao ar junto com as Dunas.
2. **A base:** publicada em 23/12/2026. Falta acertar os preços jogando.
3. **Mar de Dunas e norte do Sal Branco:** plano aprovado em `design/2026-12-23-dunas-e-sal-norte.md`. **Dunas publicadas em 23/12/2026** (save v19), com os desenhos todos ligados. O norte do sal (save v20), o dia de 31 minutos e os 28 itens (save v21) foram ao ar no mesmo dia, com o carimbo 64.

4. **A evolução do personagem (v67, save v22):** plano aprovado em 23/12/2026 (`design/2026-12-23-habilidades.md`) e publicado em 24/12/2026 (carimbo 65). Falta acertar o ritmo jogando.

## Esperando resposta
- **Da revisão profissional (02/01/2027):** cinco ideias para o Caio escolher, no fim de `design/2027-01-02-revisao-profissional.md` (obras no mundo para gastar dinheiro, facção que precisa de cuidado, viajante que conta a sua história, redesenhar peças antigas; a Torre só se ele pedir).
- **A têmpera (itens raros na forja):** no ar desde 02/01/2027 (carimbo 93). Acertar jogando: os preços dos banhos (60 a 180) e a força de cada um. Entrega 2 (escudo, roupa e flecha): não começada.
- **Perder braço ou perna (save v36):** no ar desde 02/01/2027. Acertar jogando: o prazo de dois dias, os preços (25, 180, 650, 1800) e o ritmo de quem se arrasta.
- **Quatro miudezas (save v34):** no ar em 31/12/2026 (carimbo 88). Acertar jogando: o preço da escolta e o quanto os bandidos têm medo.
- **Criação de personagem (save v35):** plano 2 aprovado em 31/12/2026 ("faz tudo e depois revisa"). No ar em 01/01/2027 (carimbo 89), junto com o jogo mais liso. Arte completa (três raças, seis corpos) e bateria inteira passada em 01/01/2027.
- **Espaço do site:** em 01/01/2027 as 563 fotos de teste (`jogo/fotos`, 111 MB) saíram do projeto, com o sim do Caio; o site fica com uns 790 MB, e o GitHub Pages aceita perto de 1.000. Ainda há 28 MB em `jogo/prints`, também só de teste.
- **Teste antigo a rever:** `teste_bichos.py`, "o pé anda na mesma medida do corpo", já falhava na versão 87 com alguns animais (cão, Mula-de-ferro e outros mudam de uma rodada para outra). Falta saber se é o jogo ou a medição.
- **O Vazio e as notas dos mapas (save v29):** publicados em 25/12/2026 (carimbo 74). Segue a entrega 3 (base estratégica e caravana). Acertar jogando: a sede ao meio-dia, a areia fofa e os preços do barril (95) e da tenda (120).
- **O mapa novo (save v28):** publicado em 25/12/2026 (carimbo 73). Seguem as entregas 2 (O Vazio) e 3 (base estratégica e caravana). Falta o Caio dizer se as distâncias e os preços dos mapas estão bons.
- **Prender gente (save v27):** publicado em 25/12/2026 (carimbo 72). Falta publicar os desenhos dos moradores presos e acertar preços e tempos jogando.
- **Desempenho:** publicado em 23/12/2026. O F3 no PC do Caio (24/12/2026): 144 fps, pior travada de 8 ms. Resolvido.
  Memória numa hora passeando pelo mapa todo: era uns 1,4 GB e agora fica entre 1,7 e 2,2 GB (navegador inteiro), sem subir sem parar; é o preço de as folhas ficarem abertas. As nítidas somam no máximo uns 70 MB. Ainda pesa: chegar de repente num lugar longe (carregar um save, acordar em outro ponto) pinta o chão na hora, até uns 0,3 s.
- **Sombra do protagonista:** hoje ela fica parada numa pose só enquanto ele anda (já era assim). Arrumar muda o visual e pesa um pouco: só com o sim.
- **Construções no dobro da resolução:** a outra conta desenha (branch `claude/blissful-archimedes-54l6r4`). O jogo já aceita e carrega só as de perto (`nitido.js`); as 38 primeiras já entraram (estilo aprovado pelo Caio); cada nome novo entra em `NITIDAS`. Amostra em `design/2026-12-23-amostra-casa.png`.
  São 117 peças, umas 64 grandes.

## Desenhos aprovados pelo Caio em 23/12/2026, falta ligar no jogo
- **Peças da Torre** (24 desenhos, branch `claude/blissful-archimedes-54l6r4`, `docs/design/2026-12-23-desenhos-torre.md`). Entram com as entregas da Torre. Faltam as dez pessoas.
- **Os 30 itens novos** (branch `claude/vigilant-knuth-y7zfio`, `docs/design/2026-12-23-itens-novos.md`, com a ficha de cada um). Dunas e Torre por último.
- Ajustes que eu sugeri e ele não pediu (aprovou como está): base da serra de sal mais cinza e rosada; ícones maiores para soqueira, gazuas, agulha, chá e tinta.

## Aprovado, as Dunas já foram ao ar (feito no branch `claude/relaxed-newton-1t0ak7`, em conferência)
- **Dia de 31 minutos** (o Caio aprovou em 23/12/2026). Hoje o dia dura 24 (1 s = 1 minuto do jogo) e cruzar o mapa leva uns 17. Só o dia claro
  (7h às 18h) estica, de 11 para 18 minutos de verdade; entardecer, noite e amanhecer ficam com os mesmos 13, tão escuros e perigosos quanto hoje.
  - Fome, sede, sono, sangue e cansaço seguem o tempo de verdade: não podem ficar mais lentos (ele recusou sede mais lenta).
  - Num lugar só: a conta do `G.min += dt` em `jogo.js`. Tudo o que soma `dt` como se fosse minuto precisa ser revisto.
  - Reajustar o que conta por dia ou hora: diárias, caravanas, dívida da Lua, obra e horta da base, lojas, plantões, tempestade, vento das Dunas.
  - Passa em `teste_dias.py` (150 dias), nos outros testes e no de desempenho. O save não muda de formato.

## Grande, na fila
- **A Torre:** fazer a parte grande da região e aumentar o mapa de novo (o Caio acha o ideal). A história já tem resposta. Falta a proposta com o mapa desenhado.
- **Três começos** (um por raça) e os companheiros das outras raças. Plano na PASSAGEM. Falta o sim.

## História: respondida, falta pôr no jogo (`analise/2026-12-22-lore-e-historia.md`, partes 3 a 6)
O Caio disse sim às cinco em 23/12/2026. O jogador nunca lê a verdade pronta: descobre em pedaços, se quiser.
1. A Torre: um turno que nunca foi rendido; fechar mata de sede quem vive do cano, deixar aberta seca os poços. Sem escolhido e sem botão certo.
2. A água da Arca vem da Torre por um cano; quase ninguém sabe.
3. A aba Mundo conta o que cada um diz, e uns contradizem os outros. A abertura fica como está.
- **Entrou em 25/12/2026** (`segredo.js`): a água que vem da Torre, o turno que ninguém rendeu, e as versões de cada um. O que é o bicho de baixo, a quarta batida do sino e o fim da Torre continuam sem resposta.
4. O rádio do ônibus da Zuleica funciona: uma voz distante, em pedaços.
5. "Rahal" foi o nome do ofício de quem ia a pé render a Torre: uma única pista, nunca explicada.

## O companheiro igual a você (aprovado em 24/12/2026, três entregas; o Joca virou o Sarko)
1. Peso e ritmo: no ar desde 24/12/2026 (carimbo 66).
2. Corpo e menu iguais: feito em 24/12/2026 (`joca.js`), junto com as feridas desenhadas de todo mundo (`feridas.js`). Ele só não treina o que ainda não tem como fazer sozinho (minerar, vender, construir, cozinhar, forjar, arremessar): isso vem quando der para jogar com ele.
3. Jogar com o Sarko ou com o Joca: um botão troca quem você controla.

O Joca voltou em 24/12/2026, preso no Covil do pedágio, e anda junto com o Sarko (`teste_dois.py`).

## Pequeno
- Escolta paga da Guilda.
- Uma ou duas ruínas sem explicação por região nova.
- O mundo nota que você ficou forte (bandido fraco desiste, gente cumprimenta).
- **Perder um membro e a peça mecânica:** pedido do Caio em 01/01/2027. Plano em `docs/design/2027-01-01-perder-membro.md`, aprovado no mesmo dia. **No ar desde 02/01/2027 (carimbo 93), com o sim dele.**
- Retrato do Casco pintado (os outros dois são pintura); folha vestida dos Cascos selvagens com a coxa nova.
- Backlog do `CLAUDE.md`: marcar pontos no mapa, pegar tudo de um corpo de uma vez, bonequinho do corpo na tela.

- Escrever a tempestade da Torre como lugar de verdade: hoje ela faz voltar (entra com a Torre).

## Só o Caio pode conferir
- O jogo no PC dele (60 fps), no controle de Xbox de verdade, o som de ouvido, e se o começo e os preços estão no ponto.

## Decisão em aberto
- Resolvido em 02/01/2027: este é o jogo (raiz do site); a versão 0.4.0 ficou em `antigo/`.
