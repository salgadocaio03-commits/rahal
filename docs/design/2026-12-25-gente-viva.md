# Gente viva: companheiros, o segredo do mundo e rivais com nome (plano, 25/12/2026)

Pedido do Caio: fazer as ideias 1, 2 e 3. **Esperando o sim para construir.** Uma entrega só para o jogador (save v26), construída em três partes.
Regras que valem para tudo: sandbox; nada vira missão, aviso ou lista; sem números na tela; o mundo não escala com o jogador; controle, teclado e mouse.

## Como é hoje
- `prosa()` em `jogo.js`: lista fixa por pessoa (`PROSA`), roda em círculo, sem resposta do jogador.
- `joca_diz`: seis assuntos por companheiro; "um fala, o outro escuta". Sarko e Joca nunca conversam entre si.
- Rival: `donos.js` traz de volta quem **fugiu de você** (`marcado`, nome "O Riscado", até 3 vezes). Quem te **derruba** não é lembrado.
- História aprovada em 23/12 (`analise/2026-12-22-lore-e-historia.md`): nenhuma das 12 falas, 6 bilhetes, 6 descrições e 4 boatos está no jogo. O rádio do ônibus é citado e não existe.

## Parte 1. Companheiros e conversas vivas (módulo novo `prosa.js`, estado `G.prosa`)
1. **Na estrada:** Sarko e Joca conversam em balões de 2 a 4 falas, conforme lugar, hora, clima, carga e o que acabou de acontecer. Com um só, ele puxa assunto com você. Calam na luta, agachado, com inimigo perto e durante conversa. Não repetem até a lista rodar; no máximo uma a cada poucos minutos.
2. **Na fogueira, à noite:** "Sentar perto do fogo" abre conversa mais longa, com 2 ou 3 respostas suas. Cada um tem uma história em cinco noites. Depois delas, conversas curtas sobre os dias.
3. **Memória:** guardam até 12 fatos (largou caído, carregou nas costas, deu água, quem venceram, primeira vez em cada região) e citam depois, uma vez cada.
4. **Laço e opinião (escondidos):** cada um reage ao que você faz. Muda o jeito de falar e o cumprimento, nunca aparece medidor.
   - Sarko: contra negócio com as Correntes e largar gente presa; a favor de soltar e de dividir água.
   - Joca: contra furtar de gente pobre e peso demais por dias; a favor de pagar o que deve e ajudar caravana.
   - Podem ir embora, só depois de duas conversas claras em dias diferentes. Levam o que vestem e devolvem o resto. Dá para achar (Sarko nas Fendas, Joca com a Odete) e conversar para voltar.
5. **Responder nas conversas:** as pessoas principais (Tonha, Celeste, Zuleica, Bento, Anselmo, Vela, Kesh, Lua, Dimas, Joana, Osha, Odete) ganham perguntas suas e respostas que dependem do que você fez.
6. **Na rua:** pares de moradores conversam em balões quando você passa, às vezes sobre você, usando `G.fama` (de máscara não te reconhecem).

## Parte 2. O segredo do mundo
1. As 12 falas, 6 bilhetes (cada um na sua região), 6 descrições e boatos em par, já aprovados.
2. O rádio do ônibus da Zuleica: de madrugada nomes, de tarde números, no resto chiado. Muito raro, o seu nome.
3. A aba Mundo vira "o que me contaram": quem disse, com versões que se contradizem. A abertura fica como está.
4. Sinais no cenário: pregos na Cisterna, muro que pinga na Arca, camas no Mosteiro.
5. Consertos das contradições da seção 2 do relatório (direção da Torre, cartório, símbolo do bando).
6. "Rahal" como ofício: uma pista só, nunca explicada. Sarko e Joca comentam pedaços, cada um com a sua opinião.

## Parte 3. Rivais com nome (`rivais.js`, estado `G.riv`)
1. Bandido ou soldado comum que **te derruba** pode virar rival: ganha nome, apelido pelo jeito que venceu, e passa a usar o que tomou de você. No máximo três vivos.
2. Ele cresce **por ter vencido**, não pelo seu nível: melhor arma, mais manha, um ou dois comparsas. Tem teto, abaixo dos chefes.
3. Contam no bar e na estrada; ele reage a quem você é (lembra da luta, da máscara, do companheiro que o feriu).
4. Encontros raros, nunca dois seguidos, longe de cidade. Quando ele está perdendo pode fugir, render-se ou oferecer trato. Você escolhe: matar, poupar, tomar tudo, entregar à Ferrugem.
5. Vencido, devolve o que é seu. Poupado, pode sumir, trair ou aparecer para ajudar uma vez.
6. O sistema do "Riscado" entra neste, para não haver dois iguais.

## Fica de fora
Voz gravada, namoro, medidor de amizade, missões de companheiro, a Torre.

## Testes
Módulos com teste próprio (`teste_prosa.py`, `teste_segredo.py`, `teste_rivais.py`), save v25 para v26 com save de verdade, conversas por `teste_conversas.py`, controle de Xbox, 150 dias, desempenho e a bateria completa.
