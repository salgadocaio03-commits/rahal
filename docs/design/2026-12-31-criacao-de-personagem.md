# Criação de personagem (plano, 31/12/2026)

Pedido do Caio: em vez de só escolher a raça ao começar um jogo, criar o personagem, "assim como no Kenshi".
**Situação: esperando o sim dele. Nada construído.** Imagem: `2026-12-31-criacao-de-personagem.png` (é um rascunho da tela, montado com os desenhos do jogo).

## O que a pessoa vê
Uma tela só, com o personagem grande no meio, vivo (respira, anda, vira para os oito lados). À esquerda, as escolhas. Tudo muda na hora.
Funciona no controle, no teclado e no mouse. Um botão sorteia, e dá para começar sem mexer em nada.

| Escolha | Humano | Escamado | Casco |
|---|---|---|---|
| Corpo | homem ou mulher | macho ou fêmea | duas montagens de chapa |
| Cor | 6 peles | 6 cores de escama | 6 pinturas, da limpa à enferrujada |
| Cabeça | 8 cabelos | 4 cristas | 4 antenas e chaminés |
| Cor da cabeça | 6 | 6 | cor da luz dos olhos |
| Rosto | barba (4), cor dos olhos | cor dos olhos | mostrador do peito |
| Marca | nenhuma, cicatriz ou tatuagem | nenhuma, cicatriz ou pintura | nenhuma, amassado ou número de série |
| Nome | sim | sim | sim |

- O nome aparece no menu do personagem e na lista de saves. As pessoas próximas (Sarko, Joca, quem confia em você) passam a usar.
- O rosto do menu passa a ser o do seu personagem, e não mais o retrato pronto da raça.
- A raça continua mudando o que já muda hoje (sede, sono, frio, óleo). O resto é só aparência: ninguém fica mais forte por causa do cabelo.

## "Antes da corrente" (opcional, é o que o Kenshi chama de começo)
O que você fazia antes de ser preso. Seis passados: carregador, caçador, ferreiro, soldado fugido, curandeiro, ladrão.
Cada um começa com dois níveis a mais em duas habilidades e com alguém no mundo que comenta. Pouca coisa, para não virar começo fácil. Todos começam no mesmo lugar, de trapo.
Os "Três começos" (um lugar de início por raça, plano antigo ainda sem o sim) ficam de fora, mas esta tela já deixa a porta aberta.

## O que fica de fora, e por quê
- Altura, gordo e magro com régua: esticar o desenho estraga o pixel art, e cada corpo pediria todas as roupas de novo.
- Trocar de aparência no meio do jogo (barbeiro): dá para fazer depois, se ele quiser.

## Como fica por baixo (para quem for construir)
- As cores já funcionam sem desenho novo: `HEROI.veste` aceita `cores` por material (`pele`, `cabelo`, `iris`, `escamas`, `crista`, `chapa`, `olho_casco`).
- Corpo novo é só `base` e `topo` (como o Sarko e o Joca em `ROUPA_DE`); a roupa da raça serve. Uns 4 a 5 MB cada, com todas as poses separadas (`_carga`, `_cava`, feridas). Cabelo novo é só `topo`, menos de 1 MB. Barba e marca são camadas, como as cicatrizes.
- Total estimado: 25 a 30 MB. A pasta tem 760 MB e o site aguenta perto de 1 GB.
- O Blender não vem instalado, mas existe como pacote do Python (`bpy`). Falta testar se roda aqui.
- Save: `eu.cara`, com conversão. Save antigo fica com a cara de hoje, sem nome.
- Tirar "ele" das falas que falam do jogador, ou trocar conforme o corpo: levantar todas antes (`imersao.js`, `prosa.js`, `conversas.js`, `respeito.js`).

## Entregas
1. A tela inteira com as cores, o nome, o rosto no menu e os passados. Usa só os desenhos que já existem.
2. Os desenhos novos: a mulher e a fêmea, cabelos, cristas, antenas, barbas e marcas. Amostra para ele aprovar antes de desenhar todas as poses.
Pode ir ao ar em duas vezes, ou tudo junto.
