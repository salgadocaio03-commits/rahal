# Prisioneiros e a gaiola na base (aprovado em 25/12/2026, construído; o ar espera o sim do Caio)

Pedido dele (25/12/2026): "Quero ter a possibilidade de capturar e aprisionar alguem, e construir a própria gaiola no acampamento. E quero que voce me ajude a desenvolver melhor isso, como conseguencias e o que fazer com a pessoa aprisionada".

**Ideia central:** prender alguém é fácil. Ficar com ele é que custa: come, bebe, fala, foge, e alguém sente falta dele.
Sem tarefa, sem aviso de missão, sem número na tela. Sem tortura: ele fala por fome, medo, conversa ou trato.

## O que já existe e será usado
- Carregar nas costas (`carrega.js`), algemas e andar na sua frente (`utensilios.js`: hoje só o procurado e o rival rendido).
- Peças da base (`PECAS` em `base.js`), baús que alimentam os contratados, vigia, ataques e a conta de longe (`resolve`).
- Opinião dos companheiros (`FATOS`), rivais (`rivais.js`), donos dos lugares, fama por grupo, e a jaula em que o próprio jogador cai (`destino.js`).

## 1. Capturar
- Vale para gente comum que briga: bandidos, soldados das Correntes e do Forte, cobradores e rivais. **Mudou com o sim dele:** chefes e moradores entram também. Ficam de fora crianças, os Cascos (máquina), quem passa em caravana e quem anda com você.
- Derrubado ou rendido: atar com algemas ou dois trapos. Trapo solta mais fácil. Vai atrás de você, na corrente, ou nas suas costas (com o peso que já conta).
- Um de cada vez pelo caminho. Guarda da cidade que vê um soldado amarrado reage; bandido amarrado, não.

## 2. A gaiola
- Peça nova na aba Posto: madeira, ferro e chapa. Cabe um. No máximo três na base.
- Desenho próprio (Blender), com a pessoa visível dentro: sentada, em pé na grade, deitada de noite. A porta abre e fecha.
- Come e bebe dos baús e da talha, como os contratados. Dá para tirar as coisas dele antes.

## 3. O que fazer com ele
| Escolha | O que rende | O que custa |
|---|---|---|
| Entregar (Ferrugem ou portal do Ponto Final) | Cunhas e fama com eles | O bando dele fica sabendo |
| Pedir resgate | O bando manda alguém com cunhas ou mercadoria | Pode ser pago ou pode ser emboscada |
| Fazer falar | Cofre enterrado, hora da ronda, trilha de contrabando, um pedaço do segredo do mundo | Leva dias; com raiva ele mente e manda você para uma armadilha |
| Trocar | O bando devolve o que um rival levou, ou solta o Joca do Covil | Só com quem tem valor para eles |
| Ganhar a confiança | Depois de dias bem tratado, aceita trabalhar na base, pago como os outros | Pode ser fingimento: some uma noite com o que couber no bolso |
| Vender para as Correntes | O melhor dinheiro | A pior escolha: fama cai com moradores e Fendas; o Sarko, que ia ser vendido assim, não perdoa fácil |
| Soltar | Ele lembra: pode avisar de um ataque ou virar as costas numa briga | Pode voltar com raiva |

## 4. As consequências
- **Ele tem um jeito** (medroso, orgulhoso, esperto, leal) que se percebe pelas falas e muda o que funciona com ele.
- **Tratar mal ou bem fica visível:** com fome e sede ele se encolhe, para de responder e pode morrer. O corpo fica lá, e quem trabalha para você comenta.
- **Fuga:** cadeado que cede, trapo que solta, noite sem vigia. Você acha a grade aberta e rastros na areia, e dá para seguir.
- **O bando vem buscar:** em alguns dias, de noite, e vão direto para a gaiola. Vigia, muro e portão ajudam. Preso das Correntes ou do Forte traz gente mais dura.
- **Companheiros:** o Sarko e o Joca já estiveram numa jaula. Os dois comentam no dia em que ela fica pronta, e cada escolha pesa na opinião deles. Descontente fica claro na cara e no menu, como agora.
- **Contratados** que não gostam do que veem pedem a conta.
- **O mundo:** quem prende e entrega ganha um nome; quem vende gente ganha outro. Conversas e boatos mudam.

## 5. Entregas
1. Capturar qualquer um que briga, a gaiola, cuidar, soltar e entregar.
2. Resgate, fazer falar, trocar, confiança e venda.
3. Fuga, bando que vem buscar, companheiros, contratados e boatos.

As três saem juntas, depois de testadas. Save v27: o save atual continua valendo. Longe da base, uma conta leve por dia (como os contratados), para não pesar.

## Testes
Cada escolha até o fim; cada fuga e ataque; prisioneiro com fome; carregar o save com alguém preso, no caminho e na gaiola; desmontar a gaiola cheia; controle de Xbox; 150 dias; desempenho; bateria completa.

## O que ele acrescentou ao aprovar (25/12/2026)
"Pode construir tudo, inclua chefes e moradores ja, e crie o iten de algema ou trapos para ser vendido (...) a algema funciona como uma corrente para que a gente possa carregar a pessoa ou então so puxa la". "Todos os personagens que combatem ao inves de cair mortos ele caem inconscientemente como o personagem principal e nesse meio tenpo a gente pode matar ou aprisionar".
- **Quem perde a luta apaga** (`acordaEm`, 3 a 5 horas do jogo; chefe, 10). Perto dele o botão de usar primeiro revista, depois abre: pôr nas costas, prender, enfaixar, acabar com a vida, deixar. Se ninguém fizer nada, ele acorda e vai embora mancando, e volta outro dia com a mesma cara.
- **Três jeitos de prender:** dois trapos (umas 4 horas do jogo), amarras (item novo, corda, quase o dia) e algemas (não afrouxam e voltam para a sua mão).
- **Morador:** pancada na nuca, agachado, por trás e sem ninguém vendo. Nunca morre; quem viu cobra; quem volta lembra de você, menos se você estava de máscara.
