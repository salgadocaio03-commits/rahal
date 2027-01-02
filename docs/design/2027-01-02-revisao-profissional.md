# Revisão profissional (02/01/2027)

Pedido do Caio: revisar o jogo como desenvolvedor, com três especialistas que não sabiam nada dele, fechar as brechas e tirar o "mvp" do endereço.
Os três olharam a versão 94, cada um com três óticas.

## O que acharam de bom (não mexer)
A abertura e a escrita; a derrota que vira história; a criação de personagem; a cidade vista de longe; o duelo que se lê; o comércio do mesmo balcão sem truque; o mundo que anda sem você.

## O que foi consertado
**Especialista 1, jogador novo (24 pontos).** O jogo se salva sozinho; a câmera começa mais longe em tela baixa; a recusa da loja aparece dentro da tela; o texto da derrota fica o tempo de ler (até 15 s); o retrato do Treino é o seu; some "mini jogo" e "teste"; quem está atrás de uma coisa grande aparece; trocar botões e tela cheia; a ajuda só aponta loja perto ou já vista; a Zuleica avisa do perigo antes; preço com "custa"; Esc ou B pula a conversa; minimapa sai da frente da fala; monte de sucata vazio sem mancha cinza; o nome escrito fica ao trocar de raça; dica de zoom e dos sinais do corpo; aviso no fim do mapa; textos.

**Especialista 2, luta e economia (19 pontos).** Flecha para em parede; inimigo dá a volta na casa; desmaiar de sede custa (fraco, e na segunda vez do dia cobram); apertar o bloqueio sem parar não apara; chefe se recompõe antes e investe contra quem atira de longe; golpe em quem dorme acorda os de perto, e o vigia que acha alguém caído dá o alarme; a banca na rua segue o mercado; a tinta azul não faz mais dinheiro do nada; trabalho na bancada dá fome, sede e sono; entregas pagam melhor; bicho grande não fica parado apanhando; a besta arma mais depressa.

**Especialista 3, brechas (18 pontos).** Todas fechadas. Testes em `teste_brechas.py`; as regras de luta e dinheiro, em `teste_justo.py`; o acabamento, em `teste_acabamento.py`.

**Minha passada.** Encerrar a própria história quando quiser (`fim.js`), tela de abertura que diz quando algo deu errado, o mundo espera quando a janela sai da frente, endereço novo com o link antigo funcionando. Moradores que empacavam na cerca do curral ou na frente da própria porta chegam ao destino (`procura` tenta uma grade mais fina; `povoado.js` percebe quem não chega mais perto). Balões de fala no tempo do mundo (numa tela de 144 quadros sumiam em pouco mais de um segundo), um por pessoa, sem cobrir o do lado. Dica que espera a briga acabar. Opções em duas colunas. Cartão com foto quando o link é mandado a alguém.

## O que ficou para o Caio decidir
1. **A Torre:** o especialista 2 acha que é ela que falta para o jogo parecer terminado. O Caio já disse que não quer fazer agora.
2. **Onde gastar dinheiro no fim:** obras no mundo (um poço na estrada, uma casa reerguida, uma rota de caravana).
3. **Facção depois do último posto:** o lugar tomado precisa de cuidado, senão alguém tenta tomar de volta.
4. **Um viajante que conta a sua história na fogueira**, de tempos em tempos.
5. **Redesenhar** o esqueleto pequeno, as marcas de trilho e as pedras de sal, que são de desenho antigo.

Não foi mexido de propósito: o ritmo dos marcos do Treino (foi aprovado por ele) e a escuridão da noite (ele pediu como era antes).
