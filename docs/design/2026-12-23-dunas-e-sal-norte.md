# Mar de Dunas (v64 no código; a v63 virou a base) e norte do Sal Branco (v65)

**Plano APROVADO pelo Caio em 23/12/2026.** Dunas em construção (ele avisou que a versão leve foi publicada). Save v19. Peças novas no dobro da resolução. Nada vai ao ar sem o sim dele. Mapa em `2026-12-23-dunas-e-sal-norte.png`. Nada aqui é tarefa: sem aviso, sem lista, sem trancar nada.
O Caio recusou encher os vazios do mapa: as Dunas continuam vazias.

## Entrega 1: Mar de Dunas. O lugar onde o chão muda
1. **O vento muda o lugar.** A cada tempestade de areia, umas coisas somem debaixo da duna e outras aparecem: carroças da Caravana
   perdida, baús, ossadas, pedaços de ferro do céu. Quem volta depois do vento acha outro lugar. As pegadas somem bem mais rápido.
2. **Fácil de se perder.** Sem estrada. Umas estacas velhas com pano azul marcam a rota que a Guilda diz que nunca existiu; o vento
   cobre algumas. O mapa de papel não guarda o chão das Dunas, só os lugares achados.
3. **O povo que não para.** Umas seis pessoas com tendas e dois bichos de carga. Mudam de lugar a cada dois dias. De noite dá para achar
   pela fogueira. Vendem água cara, compram ferro do céu, sabem o que o vento descobriu. Quem rouba deles não os acha mais.
4. **O que vive embaixo.** Enorme, nunca aparece inteiro: a areia sobe, a duna anda, um lombo passa. Sente passo de quem corre e barulho
   de luta. Andar devagar ou subir na pedra salva. Não dá para matar. Quem é pego perde coisas e acorda longe, cuspido na beira.
5. **Os lugares de hoje ganham o que ver:** Caravana perdida (o diário da caravana, em pedaços), Posto abandonado (abre por dentro,
   único abrigo certo, poço seco), Osso do Mundo (sombra, e de quem é o osso ninguém concorda).

## Entrega 2: norte do Sal Branco. Um lugar para subir e um para descer
1. **Farol Tombado.** Entra pela porta caída e anda por dentro, torto. Da ponta, a câmera se afasta e o mapa de papel ganha o que se vê
   dali. De noite dá para acender a lamparina: caravanas perdidas acham o caminho, e bandidos também.
2. **Mina Funda.** Três andares para baixo, cada um mais escuro. A luz gasta (lamparina e óleo). No escuro, o som conta. Sal rosa no
   fundo. As Correntes largaram a mina de repente; as ferramentas ficaram no chão e as paredes contam um pedaço.
3. **O que tem no fundo:** Nada-sal no segundo andar (quem corre chama). No terceiro, um preso que ficou para trás e não quer subir.
4. **O desabamento.** Cavar demais no mesmo lugar solta pedra; a saída pode fechar e há outra, agachado.

## Fora, de propósito
O que a Torre é, de onde vem a água da Arca e por que a Guilda queria a rota: dependem das respostas do Caio sobre a história.

## Como construir
- Um arquivo por entrega (`dunas.js`, `salnorte.js`), estado em `G.dunas` e `G.funda`, saves v19 e v20 com conversão dos antigos.
- O que o vento move sai de uma lista fixa de lugares e do dia: não pesa e não enche o save. Nada muda perto do jogador.
- Mina, farol e posto usam o interior que já existe (`CASAS`, camada `eu.sub`). Peças novas no fim da lista de `terras.js`.
- Povo e bicho fora do `donos.js`. Medir 60 fps nas Dunas com vento forte. Teste próprio para cada entrega.

## Desenhos novos (a outra conta; até lá o jogo usa peças parecidas, como no Verde)
- Dunas: tenda desmontável, estaca com pano azul, carroça meio enterrada, lombo do bicho e areia subindo, seis pessoas.
- Sal: farol por dentro, lamparina do farol, escada de mina, escora, vagonete, parede de sal rosa, o preso.

## Dunas: o que está pronto (23/12/2026, `dunas.js`, `teste_dunas.py`)
Os cinco itens da Entrega 1 funcionam, com peças e caras emprestadas. O vento muda uns 30 dos 75 lugares por vez, nunca a menos de 1500 px.
O bicho repara em quem corre uns 5 s; em cima das lajes, no posto, no osso e junto do povo ele não pega.

### Peças para a outra conta desenhar (no dobro da resolução, com versão pequena; a provisória está em `ESPERA`, `terras.js`)
O jogo troca sozinho quando o arquivo chega. Tamanho e pé são os da versão pequena; no dobro, tudo vezes dois.

| Nome | Tamanho | Pé (x, y) | O que é |
|---|---|---|---|
| `estaca_azul` | 70×220 | 35, 200 | estaca torta de madeira, pano azul desbotado com um nó |
| `laje_duna` | 430×210 | 215, 118 | pedra lisa e baixa no chão, onde cabe uma pessoa em pé (é o lugar seguro: precisa parecer firme) |
| `carroca_enterrada` | 320×170 | 160, 146 | carroça de caravana afundada até as rodas, com areia na frente |
| `bau_duna` | 130×84 | 65, 74 | baú com a tampa de fora |
| `ferro_duna` | 210×150 | 105, 122 | pedaço de ferro do céu, escuro, saindo da areia |
| `tenda_povo` | 416×352 | 208, 300 | tenda desmontável de pano azul, baixa e larga |
| `fardo_povo` | 190×190 | 95, 160 | fardos amarrados com corda, pano azul |
| `lombo_duna` | 720×420 | 360, 350 | o lombo do bicho, sem cabeça nem cauda; o jogo mostra só de cima para baixo, saindo da areia |
| `poco_seco` | 352×400 | 176, 314 | o poço, sem água: areia lisa no fundo |

Pessoas (seis, folhas como as de `gente10.py`): `zaira` (velha que manda), `sadi` (lê as dunas), `mirra` (vende água), `uba` (cuida dos
dois bichos), `tome` (viajante que nunca chegou), `nur` (criança). Todos com pano azul. As caras provisórias estão em `DE_QUEM` (`jogo.js`).

## Ordem
Dunas primeiro (a ordem que o Caio deu), testadas e publicadas com o sim dele; depois o norte do sal.

## Desenhos que já chegaram (23/12/2026)
- Ligados no jogo: `lombo_duna`, `tenda_povo` e a `zaira`. Faltam 7 peças (estaca_azul, laje_duna, carroca_enterrada, bau_duna,
  ferro_duna, fardo_povo, poco_seco) e 5 pessoas (sadi, mirra, uba, tome, nur).
- Para ligar uma peça: o nome em `NITIDAS` (`nitido.js`). Para ligar uma pessoa: o nome em `COM_ARTE` (`arte.js`) e tirar a linha dela de
  `DE_QUEM` (`jogo.js`).
- O lombo entra na fila de desenho com as pessoas (`DUN.lombo`), então quem está mais perto da câmera aparece na frente dele. A versão nítida
  é pedida desde que o bicho começa a rondar (`DUN.solta`). Teste: `teste_dunas.py desenho`.
- Só publicar depois que tudo entrar e todos os testes, inclusive o geral, passarem na versão final, com o sim do Caio.
