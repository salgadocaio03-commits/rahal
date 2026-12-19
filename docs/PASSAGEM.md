# Passagem: onde paramos (19/12/2026)

Leia isto e o `CLAUDE.md` antes de tudo. O trabalho atual é todo no **mini jogo** `experimentos/mvp-deserto/`,
publicado em https://salgadocaio03-commits.github.io/rahal/experimentos/mvp-deserto/ (o site sai do branch `main`).

## Estado
- Versão no ar: carimbo `?v=40`. Save na versão 6 (`SAVE_V` em `experimentos/mvp-deserto/salvar.js`, com `MIGRA`).
- Última entrega: mapa duas vezes maior (40000×28000). As posições no código são de uma "planta" menor e passam por
  `estica()` (em `mundo.js`): cada lugar fica igual por dentro, mas a distância entre os lugares dobra. Posição nova
  escrita à mão no código deve passar por `estica()` (ou `pos()` em `jogo.js`).
- Antes disso: revisão geral de erros (derrubado por bicho, nota do diário por cima de aviso, saves quebrados ou antigos).
- Arte do Muse já integrada (menu com vídeo, retratos, cenas do diário "Mundo", símbolos, abertura). Pedidos de arte em
  `docs/design/2026-12-18-artes-para-o-muse*.md`; originais em `docs/arte-muse/`.
- Lore em `docs/design/2026-12-18-lore.md`.

## Perguntas em aberto com o Caio
1. Tirar ou não os dois Guardas da Ferrugem do lado do Mestre Ruço (no Posto da Ferrugem). Ele reclamou de
   "inimigos do lado do comerciante"; eles não são inimigos, só vigiam.
2. O jogo não tem fim ("zerar"). Foi sugerido um final (chegar à Cidade Branca ou uma escolha grande sobre o Império);
   só fazer se ele pedir.
3. Perguntas da lore ainda sem resposta (estão no fim do documento da lore).

## Como testar e publicar
1. Na raiz: `python3 -m http.server 8000`.
2. `python3 experimentos/mvp-deserto/teste_mvp.py`: precisa terminar com `FALHAS: 0` (uns 9 minutos).
   No Playwright, abra o Chromium com `executable_path='/opt/pw-browsers/chromium'` se o padrão falhar.
3. `sh tools/publica_mvp.sh "mensagem"`: sobe o carimbo, faz o commit e publica no `main`.
4. Uns 2 minutos depois, rode o teste contra o site: `URL=https://salgadocaio03-commits.github.io/rahal/experimentos/mvp-deserto/ python3 experimentos/mvp-deserto/teste_mvp.py`.
5. As fotos do teste ficam em `experimentos/mvp-deserto/prints/` e entram no git.

Dicas: o teste do fogo da Brasa Viva às vezes falha por tempo; rode de novo antes de mexer. Vídeos precisam ser WebM
(o Chromium dos testes não toca H.264). Fontes: Cinzel nos títulos e Alegreya Sans no texto, em `fonts/`.
