# Experimento: mini jogo no deserto

Não faz parte do jogo. Um pedaço jogável do mundo do Rahal com a arte feita no Blender (o andarilho de
`experimentos/sprite-detalhado/` e o cenário e as pessoas daqui), usando as mesmas ideias do jogo principal.

**Jogar:** https://salgadocaio03-commits.github.io/rahal/experimentos/mvp-deserto/
(ou `python3 -m http.server 8000` na pasta do projeto e http://localhost:8000/experimentos/mvp-deserto/;
com `#dev` no fim do endereço, aparecem as áreas de colisão).

## O que tem
- **Lugares:** o poço (começo), o Posto 7 com o ônibus da Zuleica, a Cisterna da Dona Celeste com a barraca e a
  esteira, o acampamento dos bandidos com barraca e fogueira, a ossada gigante, trilhas com lampiões e 14 montes de sucata.
- **Dia e noite:** 1 segundo = 1 minuto. Cor do céu por hora, noite escura com a luz dos lampiões, da fogueira e do
  seu lampião de mão. Sol e lua num arco no canto mostram a hora sem número. Ar tremendo de calor perto do meio-dia.
- **Corpo:** fome, sede, sono e fôlego em barras sem números, que só aparecem quando apertam. Vida, sangramento
  (pinga sangue na areia) e enfaixar com trapos. Sem água você desmaia; com sono demais cai no sono onde estiver.
- **Mochila e lojas:** sucata é o dinheiro. Cantil com quatro goles (enche no poço e na torneira), pão, carne seca,
  tâmaras, trapos, lampião. A Zuleica e a Dona Celeste vendem coisas diferentes.
- **Luta:** golpe, golpe forte, bloquear e esquivar, com faca. Os bandidos te veem (menos de noite e com você
  agachado; mais se o seu lampião estiver aceso no escuro), perseguem, bloqueiam, batem e fogem quando estão mal.
  Derrubado por eles, você acorda na trilha sem a sucata e sem comida (roubado). Bandido caído dá para revistar.
- **O Rastejante:** um bicho enorme debaixo da areia, em volta da ossada. Caça pela vibração: correr chama,
  ficar parado ou agachado faz ele perder o rastro.
- **Gente com rotina:** a Zuleica e a Dona Celeste trabalham das 6 às 20 e somem à noite; a Dona Celeste anda entre a
  barraca, a torneira e os caixotes. Os bandidos rondam de dia e sentam na fogueira à noite.
- **Conversas com escolhas e tarefas:** o cantil da Zuleica, a caixa de ferramentas roubada e a engrenagem da Dona
  Celeste, anotadas no Diário (na pausa).
- **Dormir:** na esteira da cisterna (paga ou de graça depois da engrenagem) ou em qualquer lugar quando o sono
  apertar, com risco de ser roubado perto do acampamento. De manhã os montes voltam e os bandidos se levantam.
- **Mapa de papel** só com o que você já viu. **Saves** com número de versão (`SAVE_V` e `MIGRA` em `salvar.js`),
  3 espaços, exportar e importar como texto. **Opções** com um interruptor para cada efeito e contador de fps.

| | Teclado e mouse | Controle de Xbox |
|---|---|---|
| Andar | WASD, setas ou clique | Analógico ou direcional |
| Correr | Shift | B (segurar) |
| Agachar | Ctrl ou C | LB |
| Usar, catar, falar | E ou clique | Y |
| Golpe | J ou clique no bandido | A |
| Golpe forte | K | X |
| Bloquear | L ou botão direito (segurar) | RB (segurar) |
| Esquivar | Espaço | B (um toque) |
| Mochila | Tab ou I | Select |
| Mapa | M | RT |
| Pausa | Esc | Start |
| Contador de fps | F3 | |

## Arquivos
- `jogo.js`: estado, relógio, jogador, luta, bandidos, Rastejante, moradores, conversas, menus, saves e desenho.
- `mundo.js`: lugares, peças, chão de areia pintado pixel a pixel, colisão e o que já foi descoberto.
- `entrada.js`, `som.js`, `itens.js`, `salvar.js`: controles, sons feitos na hora, itens e lojas, saves.
- `fazer_cenario.py`: monta no Blender as peças (pedras, sal, arbusto, sucata, poço, barril, caixote, ônibus,
  barraca, fogueira, lampião, cisterna, ossada, caixa de ferramentas, esteira) e converte em pixel art com o mesmo
  processo do andarilho. Grava `arte/<peça>.png` e `arte/cenario.json`.
- `arte/zuleica.png`, `arte/celeste.png`, `arte/bandido.png`: feitas pelo script do andarilho com as cores de
  `arte/cores_*.json` (o bandido tem lenço no rosto).
- `teste_mvp.py`: o teste completo (Playwright). `prints/`: fotos do jogo.

Para gerar a arte de novo (uns 25 minutos na CPU):

    python3 experimentos/sprite-detalhado/fazer_sprite.py --grande
    python3 experimentos/sprite-detalhado/fazer_sprite.py --paleta=experimentos/mvp-deserto/arte/cores_bandido.json --saida=experimentos/mvp-deserto/arte/bandido
    python3 experimentos/sprite-detalhado/fazer_sprite.py --paleta=experimentos/mvp-deserto/arte/cores_zuleica.json --colunas=parado,passo1,passo2,passo3,passo4,passo5,passo6,passo7,passo8 --saida=experimentos/mvp-deserto/arte/zuleica
    python3 experimentos/sprite-detalhado/fazer_sprite.py --paleta=experimentos/mvp-deserto/arte/cores_celeste.json --colunas=parado,passo1,passo2,passo3,passo4,passo5,passo6,passo7,passo8 --saida=experimentos/mvp-deserto/arte/celeste
    python3 experimentos/mvp-deserto/fazer_cenario.py

Para testar: `python3 experimentos/mvp-deserto/teste_mvp.py` (com o servidor ligado).
