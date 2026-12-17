# Experimento: sprites feitos em 3D no Blender

Não faz parte do jogo. Testa se dá para fazer os sprites do Rahal com um modelo 3D simples
renderizado de cima em 3/4 e convertido em pixel art.

- `fazer_sprites.py`: monta o andarilho low-poly, anima a caminhada de 4 quadros, renderiza as 4 direções
  e faz o pós-processo seguindo a configuração atual do jogo:
  - quadro de 84x96 com os pés no ponto (42, 90), igual ao das pessoas do jogo (`js/pessoa.js`);
  - 1 unidade do Blender = 1 pixel do mundo (tile de 32); o boneco tem uns 70 pixels de altura, como o andarilho do jogo;
  - câmera quase de frente (20° acima do horizonte) e luz de cima à esquerda, como o desenho do jogo;
  - 3 tons por cor com a mesma conta do jogo (`sh(cor, -0.3)` e `sh(cor, +0.18)`, em `js/core.js`);
  - sem suavização e contorno de 1 pixel na cor `OL` do jogo, pelos 4 vizinhos.
- `folha.png`: a folha de sprites. Colunas: parado, passo 1 a 4. Linhas: baixo, cima, esquerda, direita.
- `index.html`: o personagem andando nas 4 direções sobre grama, no zoom padrão do jogo (3x), com o andarilho
  do próprio jogo parado ao lado para comparar o tamanho, mais a folha ampliada.
- `prints/`: fotos da página, a comparação lado a lado e um GIF da caminhada.

Para gerar de novo (Blender como módulo Python, testado com bpy 5.3.1 no Python 3.13):

    pip install bpy
    python3 experimentos/blender-sprites/fazer_sprites.py

Com `--grande`, guarda também os renders 4x maiores (antes do pós-processo), para comparar.
Para ver a página: `python3 -m http.server 8000` na pasta do projeto e abrir
http://localhost:8000/experimentos/blender-sprites/
