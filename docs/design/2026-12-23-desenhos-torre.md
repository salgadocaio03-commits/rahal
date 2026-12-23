# Desenhos da Torre

O plano é `2026-12-23-torre.md` (branch `claude/admiring-cori-8ta7j4`, seções 2, 4 e 5). Aqui ficam os nomes, os tamanhos e o que cada desenho mostra, para quem for ligar no jogo.
**Nada disto está ligado.** Tudo sai de `experimentos/mvp-deserto/fazer_nitido9.py`. A folha com tudo: `2026-12-23-amostra-torre.png`. As dez pessoas ficam para depois.
Tamanhos e pés são da versão pequena (`arte/`); a nítida (`arte/nitido/`) tem o dobro. As duas listas `cenario.json` já têm os números.

| Nome | O que é | Tamanho | Pé | Situação |
|---|---|---|---|---|
| `radio_velho` | O rádio do ônibus da Zuleica (e o do Mosteiro): madeira, mostrador aceso, remendo azul no pano, em cima de um caixote | 130×150 | 65,128 | espera o sim |
| `casco_abrigo` | Meia proa tombada: por dentro, fogueira apagada, mantas enroladas, caneca, lona remendada e riscos de quem esperou | 620×420 | 310,310 | espera o sim |
| `vagao_deitado` | Vagão caído de lado, rodas viradas para cá; entre elas, um toldo listrado, uma cama e uma fogueira apagada | 580×330 | 290,230 | espera o sim |
| `aterro_trem` | Um lance do aterro: morro comprido de pedra, dormentes podres, trilho nenhum | 560×540 | 280,360 | espera o sim |
| `aterro_nicho` | O mesmo lance com um nicho cavado do lado oeste, com telhado de tábua: o abrigo | 560×540 | 280,360 | espera o sim |
| `aterro_ponta` | Onde a linha acabou: carrinho de mão largado, dormentes novos que ninguém usou, estaca com pano | 560×540 | 280,360 | espera o sim |
| `boca_cano` | O cano meio engolido pela areia, com a grade torcida de um lado (é por ali que se entra) e um fio de água | 440×380 | 220,300 | espera o sim |
| `serra_sal` | Montanha de sal grande, com vários picos | 800×560 | 400,470 | espera o sim |
| `serra_sal2` | Outra, menor, para a fila não se repetir | 660×420 | 330,350 | espera o sim |
| `roda_fechada` | Uma das dez rodas, fechada: haste recolhida, sal seco em volta | 190×260 | 95,215 | espera o sim |
| `roda_meio` | A mesma no meio da volta (só para o movimento) | 190×260 | 95,215 | espera o sim |
| `roda_aberta` | A mesma aberta: haste para fora com a rosca à mostra, pingos e poça | 190×260 | 95,215 | espera o sim |
| `bomba_alta`, `bomba_baixa` | A bomba com o êmbolo em cima e embaixo: trocar uma pela outra é o baque | 300×430 | 150,350 | espera o sim |
| `lousa` | A chamada do turno: o mesmo dia (um rabisco e um 7) em toda linha e a última coluna vazia. Fora o 7, nada se lê | 230×240 | 115,212 | espera o sim |
| `porta_voz` | A porta que não abre: a maçaneta foi tapada, e o ferro está gasto onde encostam o ouvido | 300×330 | 150,285 | espera o sim |
| `horta_torre` | Dois canos cortados ao meio virados em canteiro: tomate, folhas, cebolinha, água pingando | 330×250 | 165,185 | espera o sim |
| `cama_turno` | Cama de ferro feita, sem uma ruga, com as botas no lugar (quarto do turno) | 240×190 | 120,145 | espera o sim |
| `cama_mosteiro` | A do Mosteiro: madeira e manta roxa, sandálias e tigela de água | 240×190 | 120,145 | espera o sim |
| `torre_1` | A Torre por fora, pé: porta, cano que sai para o oeste, monte de sal a leste | 700×620 | 350,450 | espera o sim |
| `torre_2` | O meio: varandas, canos, a bica que cospe o sal | 700×600 | 350,1050 | espera o sim |
| `torre_3` | O alto: varanda, garras e a bacia do fogo | 700×640 | 350,1690 | espera o sim |
| `torre_fogo1`, `torre_fogo2`, `torre_fogo3` | O fogo do alto, em três desenhos que se revezam | 260×300 | 130,1750 | espera o sim |

## Como montar a Torre
- **Todos os pedaços têm o mesmo pé**: desenhe `torre_1`, `torre_2`, `torre_3` e um dos fogos no mesmo ponto do mundo. Os três se encostam certinho, sem repetir nem faltar linha.
- O pé dos pedaços de cima cai fora da imagem deles (1050 de 600, 1690 de 640). É de propósito, porque eles ficam muito acima do chão. Quem procura "o que está perto da tela" precisa olhar a altura inteira: 1690 pontos acima do pé, mais a chama.
- A Torre inteira tem uns 1700 pontos de altura, umas onze pessoas. Com a tela no zoom normal só se vê o pé; ela aparece inteira no olho, com a câmera longe.
- Porta: 112 de largura, na frente. O fogo pode trocar de desenho umas seis vezes por segundo (1, 2, 3, 2). Ele já se inclina para a direita, como na pintura da abertura.
- O sal que cai da bica está parado no desenho. Se quiser movimento, solte grãos a partir de x 155, 850 acima do pé.

## Como montar o aterro
- Cada lance encosta no seguinte andando **150 para a direita e 240 para baixo**. Desenhe de cima para baixo. A emenda parece uma dobra da pedra.
- Fila: quantos `aterro_trem` precisar, um `aterro_nicho` por abrigo e `aterro_ponta` no fim de baixo.
- Quem fica atrás da linha do meio some por trás do morro; para esbarrar, use uma faixa inclinada, não um retângulo.

## Decisões que tomei sem perguntar
1. **Rodas sem cor de aviso.** No plano, a figura usa vermelho e azul para fechada e aberta. No jogo nada está escrito, então a diferença está na coisa: haste para dentro e sal seco, ou haste para fora e água. Um trapo amarrado no aro também mostra a posição.
2. **Dez rodas, um desenho.** São dez iguais; repetir a mesma peça é o certo.
3. **Bomba em dois desenhos**, para o baque ter movimento. No jogo são três: comece cada uma num tempo diferente.
4. **Duas camas**, uma do turno e uma do Mosteiro, porque os dois lugares têm camas que ninguém usa.
5. **Fogo separado da Torre**, para poder se mexer e apagar sem redesenhar nada.
6. **Cor da Torre** tirada da pintura da abertura: escura, arroxeada, janelas laranja.
7. **O 7 da lousa** lembra as sete rodas abertas, sem dizer nada. Se não gostar, é só pedir para tirar.
8. **A porta da voz não explica nada**: não há letra, desenho nem fresta.

## O que foi testado
- Todas as peças têm as duas versões e nenhuma corta na borda (os pedaços da Torre só terminam na emenda, de propósito).
- Postas no jogo de verdade, só no navegador do teste: a Torre inteira ao entardecer, o caminho e as peças de dentro, em zoom afastado. Zero erros. Nenhum arquivo do jogo foi mudado. As serras apareceram só em parte; `roda_meio`, `torre_fogo2` e `torre_fogo3` não entraram nessa prova.
- **Não** testado: andar, esbarrar, entrar, a troca dos desenhos em movimento, noite fechada e a velocidade no PC do Caio.
