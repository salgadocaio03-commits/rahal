# Passagem: onde paramos (20/12/2026)

Leia isto e o `CLAUDE.md` antes de tudo. O trabalho atual é todo no **mini jogo** `experimentos/mvp-deserto/`,
publicado em https://salgadocaio03-commits.github.io/rahal/experimentos/mvp-deserto/ (o site sai do branch `main`).

## Estado
- Versão no ar: carimbo `?v=42`. Save na versão 7 (`SAVE_V` em `experimentos/mvp-deserto/salvar.js`, com `MIGRA`;
  a v7 trouxe `treino`, os atributos e habilidades).
- Última entrega (19/12/2026, pedidos do Caio):
  - Sem vídeos: menu, abertura, sono e diário só com imagens com zoom lento. Título com **Carregar jogo**.
  - Menu de Opções com largura fixa. Quadros do equipamento sem nada vazando; cunhas como símbolo e valor.
  - **HUD novo** com moldura de madeira: medalhão do coração com vida (com rastro do que perdeu) e fôlego, mostradores
    redondos de fome, sede, sono, cantil, flechas e lampião, rosto do Joca. **Minimapa redondo** no canto de baixo à
    esquerda (Opções → Minimapa), com o nome do lugar.
  - **Treino** (nova aba do menu): Força, Agilidade e Resistência, e nove habilidades (Lâminas, Lanças, Clavas, Arco,
    Bloqueio, Esquiva, Furtividade, Mineração, Comércio). Sobem fazendo, de 1 a 30, devagar depois do começo.
    Código em `jogo.js`: `TREINO`, `treina(k, q)`, `tk(k)`, `efeitosTreino`, `passoTreino`.
  - **Combate: cada golpe acerta um alvo só** (`acerta` em `jogo.js`: o travado/alvo da briga, senão o mais à frente e
    mais perto). A investida da Couraça continua pegando vários.
  - **Guardas defendem:** os dois da Ferrugem (lança) e os dois do portal do Ponto Final (espada) brigam com bandido ou
    bicho que chegue a 560 do posto (`passoGuarda`, `ameacaDoPosto`), revidam e voltam ao posto. Caídos, levantam
    depois da briga. Joca e guardas viram para o alvo antes de golpear (`miraNoGolpe`); com bicho, esperam o bote.
  - Hienas mais fortes. A Presa da Ossada saiu do chão: cai da primeira Couraça derrubada.
  - **Ponto Final novo:** casas no dobro do tamanho (pixel dobrado em código, `preparaPecas` em `mundo.js`), muralha
    nos quatro lados com o portal ao norte como única entrada, e as três lojas em casas de verdade espalhadas (forja do
    Bento a oeste, Lauro a leste, Íris ao sul), cada uma com balcão na porta e placa pendurada. Ruas sem casas no meio.
- **v42, Caminho A (mais deserto, 20/12/2026):** Vila do Trilho a leste do portal (Velha Joana com loja e cama,
  Tobias, poço, fogueira), Oásis da Palmeira Torta ao sul (lago para beber, tamareiras, hienas com a Hiena-mãe e o
  esqueleto do chefe da estação com a chave), trilhos (`FERRO`) até a Estação Velha, e a boca para os **Túneis da
  Estação** (camada de baixo: `eu.sub`, salas em `SALAS`, `TUNEL`, `dentroTunel` em `mundo.js`; colisão presa nas salas
  em `empurra`). Lá embaixo: as Correntes, os Escamados Sesh e Varo presos, o chefe **O Capataz** (3 fases em
  `fasesDoChefe`: apito com dois reforços a 66%, fúria com raio a 33%; lendária Elo Partido) e o cofre do trem.
  Missão **A meia âncora** (Dimas → Joana → esqueleto → cofre → entregar ao Ruço ou esconder com a Tonha) e
  **Os Escamados das Correntes**. **Quadro do Ponto Final** com 4 procurados (`QUADRO`): revistar dá a prova, o quadro paga.
- Lore: as perguntas foram respondidas no fim de `docs/design/2026-12-18-lore.md` (Sefar, duas cidades, sem final...).

## Decisões do Caio (19/12/2026)
1. Os Guardas da Ferrugem ficam, e agora defendem.
2. O jogo **não tem final**: crescer em conteúdo para demorar a completar tudo.
3. A lore foi preenchida pelo Claude, a pedido dele.

## Como testar e publicar
1. Na raiz: `python3 -m http.server 8000`.
2. `python3 experimentos/mvp-deserto/teste_mvp.py`: precisa terminar com `FALHAS: 0` (uns 9 minutos).
   No Playwright, abra o Chromium com `executable_path='/opt/pw-browsers/chromium'` se o padrão falhar.
3. `sh tools/publica_mvp.sh "mensagem"`: sobe o carimbo, faz o commit e publica no `main`.
4. Uns 2 minutos depois, rode o teste contra o site: `URL=https://salgadocaio03-commits.github.io/rahal/experimentos/mvp-deserto/ python3 experimentos/mvp-deserto/teste_mvp.py`.
5. As fotos do teste ficam em `experimentos/mvp-deserto/prints/` e entram no git.

Dicas: o teste do fogo da Brasa Viva às vezes falha por tempo; rode de novo antes de mexer. Fontes: Cinzel nos títulos e Alegreya Sans no texto, em `fonts/`.
