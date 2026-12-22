# Mapa maior (PROPOSTA, esperando a resposta do Caio)

**Segunda proposta (22/12/2026), desenho: `amostras/mapa_maior_proposta2.png`. Nada foi construído.**
O Caio aprovou a ideia, as regiões e a ordem, mas pediu **maior ainda**: mais deserto entre as regiões e regiões maiores. "Com o
tempo vamos melhorando as regiões e como elas interagem." Falta o sim dele neste tamanho. A primeira (60000×40000) está em
`amostras/mapa_maior_proposta.png`.

**Por quê:** o Caio pediu o mapa maior para a próxima atualização (22/12/2026), já com dono por região. Tudo sandbox: nenhuma
tarefa, aviso ou lista; os lugares se descobrem andando ou por boato.

## Tamanho
De 40000×28000 para **100000×68000** (6 vezes a área). Cresce só para o **leste** e para o **sul**: nenhum lugar de hoje muda de
posição. Atravessar de oeste a leste: 17 minutos andando (hoje 7). Centro (x, y) e raio de cada região: Cinzas 80000,12000
(15500×9500); Cânions 48500,32500 (13500×8000); Tempestade 86500,38500 (11500×10000); Baía Seca 37500,56500 (15500×9000);
Verde 9500,49500 (8800×9500); Sal Branco cresce para o leste, 46500,10200 (9000×8000); Mar de Dunas: todo o sudeste.
**Para o vazio não ser chato:** paradas com água ou abrigo ao longo das estradas novas, a uns 2 ou 3 minutos uma da outra;
caravanas, patrulhas, bichos, achados e ruínas entre elas. Fora da estrada, vazio de verdade, para quem for preparado.

## Regiões
| Região | Onde | Dono no começo | O que muda no jogo | Lugares |
|---|---|---|---|---|
| Cânions Vermelhos | meio do mapa | ninguém: bando e bichos | sombra de dia, corredores estreitos, emboscada, eco | A Passagem (atalho), Vila na Pedra, Ninho da Mãe-dos-Cânions, Covil do bando |
| As Cinzas | nordeste, depois do Sal Branco | Ferrugem | ar pesado (fôlego volta devagar), patrulhas, muito ferro | Forte da Ferrugem, Ferro-velho, Forja dos Trilhos, Vila Queimada |
| Baía Seca | sul | Império da Arca | estrada vigiada, sucata boa, água limpa e cara | A Arca (Cidade Branca), Os de Baixo, Porto Seco, Almirante encalhado |
| A Tempestade | leste | ninguém | vista curta, roupa e corpo se gastam | A Torre, Mosteiro dos Peregrinos, Máquinas paradas |
| Mar de Dunas | sudeste | ninguém | vazio de propósito: sem água, sem estrada | Caravana perdida, Posto abandonado, Osso do Mundo |
| O Verde | sudoeste | ninguém | mato alto, água, bichos novos | Cidade engolida, Lago fundo, Trepadeira |
| Sal Branco (cresce) | nordeste do mapa de hoje | Filhos do Sal e Correntes | como hoje, mais fundo e mais vazio | Farol Tombado, Mina Funda |

Os donos entram na conta diária do `donos.js`. A Arca, o Forte e o Mosteiro nunca trocam de mão; as beiradas e estradas, sim.

## Caminhos pensados
- **A (recomendado):** o mapa inteiro cresce de uma vez, com chão, clima, bicho, estradas e achados em todas as regiões, e **uma
  região por entrega ganha a parte grande**. O save só é convertido uma vez.
- **B:** crescer um pedaço por entrega. Cada entrega é menor, mas converte o save e refaz mapa e estradas toda vez.
- **C:** tudo pronto numa entrega só. Demora muito e os problemas só aparecem no fim.

## Entregas (caminho A)
1. Mapa em 100000×68000 e **Cânions completos**. Arca e Forte de portão fechado, Torre com a tempestade que faz voltar.
2. As Cinzas e o Forte da Ferrugem.
3. A Arca: passe, fama ou disfarce (decisão do Caio de 20/12/2026), Os de Baixo, Guarda Dourada.
4. A Torre e o Mosteiro.
5. O Verde (já estava no design de 16/12/2026, §5; só com o sim do Caio agora).

## Cuidados técnicos
- **Túneis da Estação:** a folha deles (`TUNEL.box`, 30400–39600 × 20400–27600) ocupa o lugar dos Cânions e em cima é parede. Mudar
  para fora do mapa visível, com a boca no mesmo lugar, e converter no save quem estiver lá dentro.
- Save v12: guardar `visto` compactado (a grade vai de 28 mil para 170 mil casas); `visto` (grade `GW`×`GH` muda), posições nos túneis. Mapa de papel e minimapa usam `MW`/`MH`.
- Os sorteios de `espalha` usam `MW`/`MH`: fixar os limites antigos para o deserto de hoje não mudar de cara.
- Peso: o chão só é pintado perto da câmera e hoje há 1140 objetos; medir de novo com uns 5000 a 7000, abertura do jogo e 60 fps.
- Testes: conversão de saves antigos, chegar a pé em cada lugar, estradas sem parede, 150 dias, memória, todos os testes atuais.
