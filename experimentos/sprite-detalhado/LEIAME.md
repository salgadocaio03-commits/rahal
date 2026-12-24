# Experimento: sprite detalhado feito em 3D no Blender

Não faz parte do jogo. Testa até onde dá para ir em detalhe com um modelo 3D convertido em pixel art.

- `fazer_sprite.py`: monta por script o andarilho (rosto delicado, com olhos escuros rentes à pele e um ponto de brilho,
  nariz pequeno, orelhas e sobrancelhas finas; cabelo
  em mechas; mãos com dedos; camiseta com gola, barra e dobras no tecido; cinto com fivela, bolsinha e faca; calça
  camuflada com bolsos laterais; botas com sola, língua e cadarço; mochila com tampa, bolso, fivelas, cantil,
  mosquetão e saco de dormir amarrado; alças com regulagem e tira no peito). Anima uma caminhada de 8 quadros em
  que o joelho e o cotovelo dobram, o tronco gira e o pé de apoio fica sempre no chão, uma corrida de 8 quadros, um
  rolamento de 4, golpes (combo de corte, corte de volta, corte forte por cima, estocada, pancada), arco puxado e solto,
  bloqueio, levar golpe, caído e agachado. Renderiza em 8 direções.
- **Armas:** faca, espada, sabre, lança, porrete, maça e arco, cada uma renderizada à parte, só nos quadros da sua
  luta, com o corpo escondido (fica só a arma, na posição certa da mão). O jogo desenha a camada por cima do corpo.
- Pós-processo de pixel art: renderiza 3 vezes maior e reduz; 5 tons por cor com a sombra puxada para o
  azul-violeta e a luz para o amarelo; contorno externo colorido (mais claro do lado da luz); linhas internas onde
  uma parte passa na frente da outra (pela profundidade do render); nenhuma borda suavizada.
- `folha.png`: 43 colunas (parado, 8 passos, 8 de corrida, golpe1 a golpe4, corteb, forte, estoca, pancada, arco,
  bloqueio, dano, caido, agachado, rola1 a rola4) e 8 linhas (baixo,
  baixo-direita, direita, cima-direita, cima, cima-esquerda, esquerda, baixo-esquerda). Cada quadro tem 160×200, com os
  pés em (80, 172). `folha.json` guarda isso, com o nome de cada coluna e os 5 tons de cada cor (para trocar a cor
  da roupa no jogo).
- `armas/<arma>.png` e `armas/armas.json`: as camadas das armas, em quadros de 300×260 com os pés em (150, 202).
- `armas/extras.png` e `armas/extras.json` (`--extras`, uns 6 minutos): o lenço de cabeça, o chapéu e o capacete, e as
  armas presas nas costas, renderizados uma vez por direção (o cabelo some para não furar o chapéu). O json guarda, para
  cada direção e cada quadro, onde ficam a cabeça e o meio das costas, para o jogo mover a peça junto com o corpo.
- `--camadas` (uma hora por raça na CPU): o jogador em camadas. Renderiza o corpo sem roupa (descalço com dedos, sem
  camisa, sem mochila) e cada peça à parte (`trapo` calção de pano rasgado, `calca` com cinto, `botas`, `camisa`,
  `mochila` com as alças), com o corpo servindo de buraco (esconde o que fica atrás dele). Cada quadro é recortado e
  tudo vai para um atlas (`nu/andarilho.png` e `.json`, com `camadas[nome]["linha,coluna"] = [x, y, w, h, dx, dy]`).
  Cada peça do modelo diz a camada dela em `o['g']` (variável `GRUPO` no `montar`).
- `render_*.png`: o render 3D antes do pós-processo, parado, em cada direção.
- `index.html`: dá para andar com ele (teclado, controle de Xbox ou clique do mouse), ver as 8 direções e o
  antes e depois.
- `prints/`: fotos da página e um GIF da caminhada.

Para gerar de novo (Blender como módulo Python, testado com bpy 5.3.1 no Python 3.13; leva uns 4 minutos na CPU):

    pip install bpy
    python3 experimentos/sprite-detalhado/fazer_sprite.py --grande

`--so=baixo,direita` gera só algumas direções, para testar mais rápido. `--paleta=cores.json` troca as cores (outra
pessoa; com a cor `bandana`, ganha um lenço no rosto), `--saida=caminho/nome` muda onde a folha é gravada e
`--colunas=parado,passo1,...` renderiza só alguns quadros. `--armas` renderiza as camadas das armas
(`--quais=espada,arco` só algumas).

## Os gestos feitos depois, cada um na sua folha

Todos usam os mesmos modelos dos personagens, com `--amostras=11`. Uma folha por gesto, para o jogo só carregar quando precisa.

- `heroi.py RACA` (andarilho, escamado, casco ou sarko) faz o corpo em camadas. `sarko` só tem `base` e `topo` próprios: a roupa é a do escamado. O retrato dele sai de `retrato.py`.
  Com `--carga` faz carregar alguém nas costas; com `--cava`, cavar (`cavar.py`); com `--ferido`, os ferimentos (`ferido.py`).
  `--camadas=nome` faz só uma peça: é o que uma roupa nova precisa, uma vez para cada gesto.
- `ferido.py NOME` faz os ferimentos de quem luta: perna, braço, costela e cabeça, parado e andando em oito quadros. Humano manca e segura o
  braço; Escamado se apoia no rabo e baixa a cabeça; Casco trava a junta, com o braço pendurado e a cabeça torta.
- `ferido_bichos.py NOME` faz o mesmo para os animais: pata, corpo e cabeça. Ave, cobra e besouro têm jeitos próprios.
- Cada folha vem com `NOME_ferido.json`, que diz a passada de cada quadro (para o pé não deslizar) e onde fica a mão.
