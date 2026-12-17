# Experimento: mini teste jogável no deserto

Não faz parte do jogo. Um pedacinho jogável do mundo do Rahal usando a arte feita no Blender
(o andarilho de `experimentos/sprite-detalhado/` e o cenário daqui).

**Jogar:** abra `index.html` (com `python3 -m http.server 8000` na pasta do projeto, em
http://localhost:8000/experimentos/mvp-deserto/). Com `#dev` no fim do endereço, aparecem as áreas de colisão.

## O jogo
Junte cinco pedaços de sucata nos montes de ferro velho e leve até a Zuleica, no ônibus do Posto 7, para ganhar
um cantil. A sede baixa com o tempo (mais rápido correndo); o poço mata a sede. Se a sede acabar, você desmaia
e acorda no poço. Sem números na tela: a água é uma barra e a sucata, cinco espaços.

| | Teclado e mouse | Controle de Xbox |
|---|---|---|
| Andar | WASD, setas ou clique | Analógico ou direcional |
| Correr | Shift | B (segurar) |
| Usar, catar, falar | E ou clique | Y ou A |
| Pausa | Esc | Start |
| Contador de fps | F3 | |

## Arquivos
- `fazer_cenario.py`: monta no Blender as peças (pedras, sal, arbusto seco, montes de sucata, poço, barril,
  caixote e o ônibus enferrujado com toldo e bancada) e converte em pixel art com o mesmo processo do andarilho.
  Grava `arte/<peça>.png` e `arte/cenario.json` (tamanhos, pés e os tons da areia, que o chão do jogo usa).
- `arte/zuleica.png`: a Zuleica, feita com o script do andarilho e as cores de `arte/cores_zuleica.json`.
- `jogo.js` e `index.html`: o jogo (Canvas 2D, passo fixo de 1/60 s, chão de areia pintado pixel a pixel,
  poeira dos passos, areia ao vento, sons feitos na hora).
- `prints/`: fotos do jogo.

Para gerar a arte de novo (uns 10 minutos na CPU):

    python3 experimentos/sprite-detalhado/fazer_sprite.py --grande
    python3 experimentos/sprite-detalhado/fazer_sprite.py --paleta=experimentos/mvp-deserto/arte/cores_zuleica.json --saida=experimentos/mvp-deserto/arte/zuleica
    python3 experimentos/mvp-deserto/fazer_cenario.py
