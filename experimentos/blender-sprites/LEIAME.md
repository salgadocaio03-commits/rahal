# Experimento: sprites feitos em 3D no Blender

Não faz parte do jogo. Testa se dá para fazer os sprites do Rahal com um modelo 3D simples
renderizado de cima em 3/4 e convertido em pixel art.

- `fazer_sprites.py`: monta o andarilho low-poly, anima a caminhada de 4 quadros, renderiza as 4 direções
  e faz o pós-processo (quadros de 18x26, sem suavização, 3 tons por cor, contorno escuro de 1 pixel).
- `folha.png`: a folha de sprites. Colunas: parado, passo 1 a 4. Linhas: baixo, cima, esquerda, direita.
- `index.html`: o personagem andando nas 4 direções sobre grama, mais a folha ampliada.
- `prints/`: fotos da página, a comparação lado a lado e um GIF da caminhada.

Para gerar de novo (Blender como módulo Python, testado com bpy 5.3.1 no Python 3.13):

    pip install bpy
    python3 experimentos/blender-sprites/fazer_sprites.py

Com `--grande`, guarda também os renders 4x maiores (antes do pós-processo), para comparar.
Para ver a página: `python3 -m http.server 8000` na pasta do projeto e abrir
http://localhost:8000/experimentos/blender-sprites/
