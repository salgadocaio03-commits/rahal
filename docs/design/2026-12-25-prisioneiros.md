# Prisioneiros e a gaiola na base (plano, esperando o sim do Caio)

Pedido dele (25/12/2026): "Quero ter a possibilidade de capturar e aprisionar alguem, e construir a própria gaiola no acampamento. E quero que voce me ajude a desenvolver melhor isso, como conseguencias e o que fazer com a pessoa aprisionada".

**Ideia central:** prender alguém é fácil. Ficar com ele é que custa: come, bebe, fala, foge, e alguém sente falta dele.
Sem tarefa, sem aviso de missão, sem número na tela. Sem tortura: ele fala por fome, medo, conversa ou trato.

## O que já existe e será usado
- Carregar nas costas (`carrega.js`), algemas e andar na sua frente (`utensilios.js`: hoje só o procurado e o rival rendido).
- Peças da base (`PECAS` em `base.js`), baús que alimentam os contratados, vigia, ataques e a conta de longe (`resolve`).
- Opinião dos companheiros (`FATOS`), rivais (`rivais.js`), donos dos lugares, fama por grupo, e a jaula em que o próprio jogador cai (`destino.js`).

## 1. Capturar
- Vale para gente comum que briga: bandidos, soldados das Correntes e do Forte, cobradores e rivais. Chefes e moradores ficam de fora nesta primeira vez.
- Derrubado ou rendido: atar com algemas ou dois trapos. Trapo solta mais fácil. Vai andando na sua frente ou nas suas costas (com o peso que já conta).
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
