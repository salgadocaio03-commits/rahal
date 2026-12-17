# Experimento: sprite detalhado feito em 3D no Blender

Não faz parte do jogo. Testa até onde dá para ir em detalhe com um modelo 3D convertido em pixel art.

- `fazer_sprite.py`: monta por script o andarilho (rosto delicado, com olhos escuros rentes à pele e um ponto de brilho,
  nariz pequeno, orelhas e sobrancelhas finas; cabelo
  em mechas; mãos com dedos; camiseta com gola, barra e dobras no tecido; cinto com fivela, bolsinha e faca; calça
  camuflada com bolsos laterais; botas com sola, língua e cadarço; mochila com tampa, bolso, fivelas, cantil,
  mosquetão e saco de dormir amarrado; alças com regulagem e tira no peito). Anima uma caminhada de 8 quadros em
  que o joelho e o cotovelo dobram, o tronco gira e o pé de apoio fica sempre no chão, mais golpe de faca (4 quadros,
  a faca só aparece na mão durante o golpe), bloqueio, levar golpe, caído e agachado. Renderiza em 8 direções.
- Pós-processo de pixel art: renderiza 3 vezes maior e reduz; 5 tons por cor com a sombra puxada para o
  azul-violeta e a luz para o amarelo; contorno externo colorido (mais claro do lado da luz); linhas internas onde
  uma parte passa na frente da outra (pela profundidade do render); nenhuma borda suavizada.
- `folha.png`: 17 colunas (parado, 8 passos, golpe1 a golpe4, bloqueio, dano, caido, agachado) e 8 linhas (baixo,
  baixo-direita, direita, cima-direita, cima, cima-esquerda, esquerda, baixo-esquerda). Cada quadro tem 160×200, com os
  pés em (80, 172). `folha.json` guarda isso, com o nome de cada coluna.
- `render_*.png`: o render 3D antes do pós-processo, parado, em cada direção.
- `index.html`: dá para andar com ele (teclado, controle de Xbox ou clique do mouse), ver as 8 direções e o
  antes e depois.
- `prints/`: fotos da página e um GIF da caminhada.

Para gerar de novo (Blender como módulo Python, testado com bpy 5.3.1 no Python 3.13; leva uns 4 minutos na CPU):

    pip install bpy
    python3 experimentos/sprite-detalhado/fazer_sprite.py --grande

`--so=baixo,direita` gera só algumas direções, para testar mais rápido. `--paleta=cores.json` troca as cores (outra
pessoa; com a cor `bandana`, ganha um lenço no rosto), `--saida=caminho/nome` muda onde a folha é gravada e
`--colunas=parado,passo1,...` renderiza só alguns quadros.
