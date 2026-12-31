# Criação de personagem (plano 2, 31/12/2026)

Pedido do Caio: em vez de só escolher a raça, criar o personagem, "assim como no Kenshi". Viu o plano 1 e disse: "pode melhorar bastante, quero algo bem completo".
**Situação: plano 2 esperando o sim. O jogo ainda não mudou.** Já aprovado no plano 1: os seis passados e fazer em partes.
Imagem: `2026-12-31-criacao-de-personagem.png` (tela de rascunho; os personagens são desenhos novos de `experimentos/sprite-detalhado/amostras_cara.py`).

## A tela
Cinco abas, o personagem grande e vivo no meio, e o retrato ao lado. Tudo muda na hora, no controle, teclado e mouse.
Dá para girar, trocar a roupa de prova (trapo, viajante, armadura) e o gesto (parado, andando, correndo, lutando).
Sortear tudo ou só uma aba; doze personagens prontos para quem tem pressa; guardar até dez criações, para usar em outro jogo novo ou passar como texto.

| Aba | Humano | Escamado | Casco |
|---|---|---|---|
| Raça | o que muda em sede, sono, frio e óleo, escrito em palavras | igual | igual |
| Corpo | homem ou mulher | macho ou fêmea | duas montagens |
| Altura e porte | duas réguas de nove passos | igual | igual |
| Cor | 12 peles | 12 escamas, com barriga à parte e 3 manchas | 12 pinturas, com segunda cor e quanto enferrujou |
| Rosto | 6 formatos, 5 narizes, 5 bocas, 5 sobrancelhas, 8 cores de olho, 3 idades | 4 focinhos, 8 olhos | 4 visores, 8 luzes |
| Cabeça | 16 cabelos, 12 cores, mecha de outra cor | 8 cristas e chifres | 8 antenas, plumas e serras |
| Barba | 8 | 4 barbatanas do queixo | 4 grades da boca |
| Marcas | 6 cicatrizes, 8 tatuagens e pinturas, sardas | 6 cicatrizes, 8 pinturas | 6 amassados e soldas, número de série |
| Enfeite | brinco, tapa-olho, colar, argola | argola no chifre, colar | plaquinha, fita |
| Voz | 6 (o som que faz ao apanhar e fazer força) | 6 | 6 |

Todo cabelo serve em homem e mulher.

## Antes da corrente
- **Quem você era (seis, aprovados):** carregador, caçador, ferreiro, soldado fugido, curandeiro, ladrão. Dois níveis a mais em duas habilidades e alguém no mundo que comenta.
- **Por que te prenderam (novo):** dívida, briga, contrabando, engano ou não lembra. Não dá poder: muda uma fala dos guardas e quem reconhece você.
- Todos começam no mesmo lugar, de trapo.

## Depois de criar
- O retrato é o do seu personagem no menu e na lista de saves. O nome aparece nos dois, e quem é próximo passa a usar.
- **Barbeiro:** nas cidades, pagando: cabelo, barba, cor, tatuagem e enfeite. O resto não muda.
- Aparência não deixa ninguém mais forte: altura e porte não mudam golpe, peso nem alcance.
- Save antigo fica com a cara de hoje e ganha uma ida de graça à tela, se quiser.

## O que já foi testado
- O programa de desenho roda aqui (`pip` do `bpy`, no Python do ambiente de testes). Uma amostra de corpo inteiro e retrato leva menos de um minuto.
- 16 amostras: 10 humanos (corpo de mulher, tranças, dreads, crespo, moicano, meio raspado, coque, barbas, idade), 3 Escamados, 3 Cascos.
- Altura (de 0,92 a 1,07) e largura (de 0,90 a 1,12) por escala do desenho pronto: fica bem parado e não gasta espaço. O plano 1 dizia que não dava; estava errado.

## O que falta provar, antes de desenhar tudo
- Corpo de mulher com cada roupa do Humano por cima: os recortes das roupas foram feitos com o corpo de homem.
- Altura e largura com arma na mão, montado, carregando alguém e nos companheiros; a âncora da mão tem de escalar junto.
- Pesa quanto por quadro com mais camadas (`quadroComRoupa` guarda pronto, então deve pesar só na primeira vez).

## Por baixo (para quem for construir)
- Separar `base` em corpo e cabeça. Nova ordem: corpo, cabeça (formato × idade), barba, marca, cabelo (`topo`, some com chapéu; o que cai abaixo do chapéu fica em outra camada).
- Nariz, boca e sobrancelha quase não se veem no mapa: ficam só no retrato, que é uma imagem por peça. No mapa vale o formato do rosto.
- Um cabelo tem 937 desenhos (todas as poses, carregar, cavar e feridas) e 0,8 MB; uns 30 minutos por núcleo. Reserva de 60 a 90 MB no total. O site tem 660 MB, o limite é perto de 1 GB.
- Cores por `cores` do `HEROI.veste`; `eu.cara` no save, com conversão.
- Falas que chamam o jogador de "ele", "rapaz", "amigo": levantar todas (a Benzedeira diz "esse rapaz") e trocar conforme o corpo escolhido.

## Entregas
1. **A tela completa e o que não pede desenho por pose:** abas, cores, altura e porte, retrato em peças, nome, voz, passados, motivo, sortear, prontos, guardar.
2. **Humano:** mulher, rostos, cabelos, barbas, marcas e enfeites. Primeiro a prova com as roupas, para ele ver.
3. **Escamado e Casco**, do mesmo jeito.
4. **O barbeiro** e as falas que reagem à sua cara.
Cada uma vai ao ar só com o sim dele. Opção que ainda não tem desenho não aparece na tela.
