# Rahal: regras de trabalho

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
| `js/pessoa.js` | Pessoa desenhada por esqueleto (do protótipo), com agachar e cache de poses. |
| `js/render.js` | Desenho com PixiJS: chão, camada única de sombra, objetos por ordem de y, mapa de luz da noite, gigantes na borda, névoa e vinheta. Zoom com 4 níveis inteiros. |
| `js/hora.js` | Relógio do mundo (1 s = 1 minuto), cor por hora, escuridão e sol. |
| `js/ambiente.js` | Vento, poeira, bolas de feno, insetos e capim que se curva. |
| `js/mapa.js` | Mapa de papel: só mostra o que foi descoberto. |
| `js/gigantes.js` | A Arca, a Ferrugem e a Torre: silhuetas da borda e a cena pintada do mirante. |
| `js/menus.js` | Menus em HTML que funcionam no controle e no mouse. |
| `js/entrada.js` | Teclado, mouse e controle (Gamepad API), vibração e rótulos dos botões. |
| `js/som.js` | Sons feitos na hora (WebAudio): vento, passos por tipo de chão, cliques, rádio. |
| `js/salvar.js` | Saves com versão, 3 espaços, exportar e importar, e as Opções. |
| `tools/versao.py` | Carimba a versão em tudo. |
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

## Próximas etapas da Fase 1 (aprovadas)
3. A fuga da mina. 4. Posto 7 e a cidade do sal (mochila, loja, moradores, conversas, fome, sede, sono,
posto avançado da Ferrugem). 5. Acabamento (ar tremendo de calor, testes de estresse, revisão deste arquivo).

## Backlog (ideias que o Caio não pediu; só entram se ele quiser)
- Marcar pontos no mapa de papel com o controle.
- Tempestade de areia de verdade, que esconde o mapa por um tempo.
- Pegadas na areia que o vento apaga.
- Bonequinho do corpo num canto da tela, que mostra as partes feridas sem números.
