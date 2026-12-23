# Desenhos do norte do Sal Branco (Entrega 2)

O plano está em `2026-12-23-dunas-e-sal-norte.md`. Aqui ficam os nomes, os tamanhos e o que cada desenho mostra, para quem for ligar no jogo.
Nada disto está ligado ainda. Peças: `experimentos/mvp-deserto/fazer_nitido8.py`. Pessoa: `experimentos/sprite-detalhado/gente12.py`.

| Nome | O que é | Tamanho (versão pequena) | Pé | Situação |
|---|---|---|---|---|
| `lamparina_farol` | A luz do farol, apagada: vidro em anéis, um lado quebrado, máquina de girar, óleo e caderno no chão | 240×320 | 120,262 | aprovado em 23/12/2026 |
| `lamparina_acesa` | A mesma, acesa. Mesmo quadro e mesmo pé: uma troca pela outra sem pulo | 240×320 | 120,262 | aprovado em 23/12/2026 |
| `parede_rosa` | Parede do fundo da mina: sal em camadas, veio de cubos, picareta cravada, lamparina no prego, 27 riscos de conta | 524×330 | 262,270 | aprovado em 23/12/2026 |
| `preso_sal` (pessoa) | O preso que não quer subir: parado, andando, agachado e caído. A venda da testa foi refeita em pano, com nó atrás | 440×512 por quadro | igual aos outros | aprovado em 23/12/2026 |
| `farol_dentro` | A torre deitada, aberta na frente: é o chão e a parede da sala num desenho só | 1260×610 | 630,410 | aprovado em 23/12/2026 |
| `escada_mina` | A descida: boca de vigas no chão, poço escuro, escada e sarilho de corda | 240×300 | 120,220 | aprovado em 23/12/2026 |
| `escada_sobe` | A mesma escada vista do andar de baixo, subindo até o buraco do teto (sem ela não há como mostrar a volta) | 200×330 | 100,290 | aprovado em 23/12/2026 |
| `escora` | Dois troncos e a viga que seguram o teto; dá para passar por baixo, entre x -90 e 90 | 346×290 | 173,250 | aprovado em 23/12/2026 |
| `vagonete_sal` | Vagonete parado no trilho, cheio de sal rosa, com a marca das Correntes | 290×230 | 145,170 | aprovado em 23/12/2026 |

## Para ligar o farol por dentro
Medidas a partir do pé, em pontos da versão pequena (x para a direita, y para baixo):
- Desenhar por baixo de todo mundo, no lugar do chão e da parede que a sala pintaria. Chão livre: x de -540 a 540, y de -90 a 145.
- Entrada: a porta caída, na frente, em x -400, y 150.
- A lamparina (`lamparina_farol` / `lamparina_acesa`) fica em pé na chapa redonda: x 468, y 20.
- Obstáculos: colchão (x 0 a 120, y -110 a -60), caixote (x 122 a 178, y -110 a -70), latas (x 285 a 340, y -105 a -60), entulho do fundo (x abaixo de -520).
- A sala da luz (x acima de 398) é o lugar de onde se olha o mapa.
