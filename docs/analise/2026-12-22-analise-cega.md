# Crítica independente do jogo "Rahal" (versão de navegador)

Como ler: **[Fato]** é algo que vi, medi ou li no código. **[Opinião]** é o meu julgamento.
As fotos ficam em f/`.

## Como avaliei
- **Jogado de verdade, só com teclas:** título, criação, abertura, menus, Posto 7, primeira conversa, primeira loja, tarefa da sucata, poço, ida ao acampamento, primeira luta, queda, volta mancando, Cisterna, fim do primeiro dia, salvar e carregar. Foram cerca de 8 minutos de jogo seguido, mais trechos repetidos. É menos que os 15 a 20 pedidos: a aba foi derrubada duas vezes por falta de memória e refiz partes.
- **Ajuda que um jogador não teria:** usei as posições internas dos lugares e dos montes de sucata para guiar o boneco. Por isso, não medi quanto tempo alguém levaria para achar as coisas sozinho.
- **Visto por atalho (teletransporte, hora e vida mudadas):** todos os outros lugares, a cidade, o bar, a forja, a noite, lutas um contra um, hienas, Couraça e o Capataz (só aproximação).
- As lutas foram feitas por um programa simples que aperta teclas, não por uma pessoa.
- Uma descrição do projeto apareceu sozinha no meu contexto. Não a usei como critério.
- Gênero em que julguei: mundo aberto de sobrevivência visto de cima, com luta de fôlego e esquiva.

## Resumo em 5 linhas
1. Há um mundo com identidade, bons textos e belas cenas de dia e no pôr do sol. É o que mais dá vontade de continuar.
2. O jogo tem sistemas demais para o quanto os primeiros minutos ensinam e recompensam.
3. O começo pune muito: a segunda tarefa manda um novato quase nu contra um acampamento inteiro com chefe.
4. Dois problemas precisam vir antes de tudo: a memória que cresce sem parar e a tela preta travada ao cair com um menu aberto.
5. A noite é escura demais para jogar. Hoje é um protótipo promissor (5,5 de 10), não um jogo pronto para o público.

## Notas
| Área | Nota | Por quê |
|---|---|---|
| Primeira impressão | 7 | Título e abertura fortes; depois, um boneco quase nu na areia, sem ensinar nenhuma tecla |
| Clareza do que fazer | 4 | Uma frase indica o ônibus; os comandos ficam escondidos na sétima aba de um menu |
| Ritmo e motivação | 5 | Boa curiosidade, mas muita caminhada e pouca recompensa no primeiro dia |
| Movimento e câmera | 6 | Responde bem; a visão inicial é perto demais |
| Combate | 6 | Boa base de fôlego, esquiva e ferimentos; confuso contra grupos e ilegível à noite |
| Sobrevivência | 4 | A sede manda no ritmo e continua subindo em conversas e lojas |
| Economia e progressão | 5 | Aperto no início e, pelos preços, sobra rápida depois; subir de nível muda pouco |
| Exploração e mundo | 6 | 17 lugares e regiões distintas, com muito vazio repetido entre eles |
| Personagens e texto | 8 | Falas curtas, com voz própria. A melhor área |
| Missões | 5 | Pequenas e bem escritas, mas a segunda está fora da ordem de dificuldade |
| Inimigos e chefes | 5 | Boa variedade no papel; muitos usam o mesmo corpo |
| Interface e menus | 5 | Bonita e completa, mas não pausa, esconde o perigo e tem ações sem confirmação |
| Legibilidade e acessibilidade | 3 | Noite quase sem contraste; sem troca de teclas, tamanho de letra ou dificuldade |
| Controle | 7 | Andar, menus e abas funcionaram no controle simulado, com os botões certos na tela |
| Arte | 7 | Cenário e pôr do sol bons; pinturas e jogo parecem obras diferentes |
| Áudio | sem nota | Não ouvi |
| Estabilidade técnica | 3 | Memória e tela preta; por outro lado, nenhum erro de código apareceu |
| Originalidade | 6 | A mistura é conhecida; o mar que secou e os povos dão personalidade |

## Os 5 maiores acertos
1. **Texto.** [Fato] "Água do poço é de graça. O resto se paga." (Zuleica); "Ela carrega a conversa, eu carrego a água." (Ishka). [Opinião] Duas linhas bastam para conhecer a pessoa.
2. **Clima visual de dia e no entardecer.** Fotos `M_cid3.png` e `N_18.5.png`.
3. **Cair não é fim de jogo.** [Fato] Caí no acampamento, perdi a comida, acordei horas depois e saí sem ser atacado de novo. [Opinião] Gera história em vez de frustração.
4. **A base da luta funciona.** [Fato] Um contra um com a faca inicial, só apertar golpe venceu uma vez e perdeu outra; esquivar na hora certa mudou muito o resultado. [Opinião] Há habilidade a aprender.
5. **Consequências que se cruzam.** Pé descalço queima, perna ferida impede correr, roupa protege do sol e do frio, arma tem alcance e peso. [Opinião] Dá valor a coisas simples, como uma bota.

## Os 10 maiores problemas, do mais grave ao menos grave

### 1. A memória cresce sem parar
- [Fato] Correndo 36 segundos a partir do poço, a aba foi de 1,8 para 6,2 GB. O sistema a encerrou duas vezes, com outros programas abertos na máquina.
- [Fato] O jogo guarda uma cópia inteira da folha de desenhos (44 MB) para cada combinação de roupa e cor. Contei 10 cópias no início, 39 após 14 segundos de corrida e 64 numa sessão mais longa, cerca de 2,8 GB só nisso. Não há limpeza (`CACHE_FOLHA`, em `jogo.js`).
- [Opinião] Num computador comum, isso pode travar ou fechar o navegador. O valor total pode ser diferente com placa de vídeo; o acúmulo de cópias, não.
- **Sugestão:** pintar só os quadros usados, limitar a quantidade guardada e descartar quem está longe. Meta: menos de 1 GB após 30 minutos.

### 2. Cair com conversa ou menu aberto deixa a tela preta e o jogo parado
- [Fato] Desmaiei de sede conversando com a Dona Celeste. A tela ficou toda preta e o relógio parou por mais de 10 segundos. Só voltou depois que apertei teclas às cegas e fechei os painéis. Foto `P_travou.png`.
- [Fato] A causa está no código: a cena do desmaio só anda quando não há menu aberto (`if (livre) eventoPasso(dt)`, linha 4737).
- **Sugestão:** ao cair, fechar qualquer conversa ou menu.

### 3. A noite é ilegível
- [Fato] O contraste entre o personagem e a areia é de cerca de 2 para 1 de dia e de 1,05 para 1 das 22h às 3h. Às 20h e às 5h é 1,24. São uns 9 minutos reais por dia. O novato não tem lampião. Fotos `N_22.png` e `25_3_4.png`.
- [Fato] Medi no dia 1; pelo código, a lua cheia clareia até 30%. Os túneis sem luz têm o mesmo problema.
- **Sugestão:** clarear o fundo, pôr um contorno claro no jogador e nos inimigos e uma luz fraca em volta do jogador. Oferecer ajuste de brilho.

### 4. A segunda tarefa é uma armadilha para o novato
- [Fato] Depois da sucata, a Zuleica pede uma caixa que está no acampamento do Brasa. Cheguei com faca e um trapo; três inimigos chegaram perto e caí 2,5 segundos após o primeiro golpe. Cada acerto tirou de 26% a 38% da vida. Foto `22_l2.png`.
- [Fato] A perna ferida impediu de correr. No ritmo medido, voltaria a correr sozinha em cerca de 4 minutos reais, sem tala.
- **Sugestão:** pôr antes um bandido sozinho. Fazer a Zuleica avisar do perigo e sugerir ir de madrugada ou agachado.

### 5. O jogo não ensina a jogar
- [Fato] Nos primeiros minutos não aparece como andar, correr, bater, esquivar ou abrir a mochila. A lista existe, mas é a sétima aba de um menu que ninguém disse como abrir. Fotos `05_inicio.png` e `p7.png`.
- **Sugestão:** quatro ou cinco dicas curtas, uma por vez, na hora em que forem úteis, com opção de desligar.

### 6. O mundo corre enquanto você lê, compra ou arruma a mochila
- [Fato] Uma conversa e uma visita à loja gastaram uns 30 minutos do jogo, e a sede foi de 0,28 para 0,35. Com a ficha aberta, um bandido levou minha vida de cheia a zero em cerca de 8 segundos. O menu cobre tudo, não avisa do ataque e mostrava "Inteiro" em verde com metade da vida. Foto `Z_inv_luta.png`.
- **Sugestão:** pausar em conversas e lojas. Se a mochila tiver de ser perigosa, usar meia tela e fechá-la ao levar dano.

### 7. A sede manda no jogo
- [Fato] Pelo código, um novato sem roupa correndo ao meio-dia vai de saciado a desmaiado em uns 3 minutos reais. No meu teste, a sede subiu de 15% para 68% em menos de 3 minutos.
- [Opinião] Vira interrupção, não decisão.
- **Sugestão:** cortar a velocidade pela metade e fazer a sede baixa atrapalhar aos poucos.

### 8. Perder progresso é fácil
- [Fato] "Voltar ao início" fica no menu de pausa e sai na hora, sem perguntar. Perdi progresso duas vezes. O jogo só salva sozinho ao dormir, e só depois de você já ter escolhido um espaço.
- **Sugestão:** confirmar a saída e salvar sozinho ao chegar a lugares e ao sair.

### 9. Pouca recompensa no início e crescimento fraco depois
- [Fato] Terminei o primeiro dia com zero de dinheiro, com fome e sem as 2 cunhas para dormir. Cada sucata vende por 1.
- [Fato] Depois inverte: a roupa mais cara que vi na tabela custa 46, a casa 60, e um único procurado paga de 40 a 80. Cada nível dá só cerca de 1,2% de dano ou 1,5% de vida.
- **Sugestão:** garantir uma primeira roupa ou uma noite de sono na primeira meia hora. Dar uma vantagem nova a cada 5 níveis e criar gastos grandes para depois.

### 10. Muito vazio e muita repetição
- [Fato] Atravessar o mapa correndo levaria uns 3 minutos e 40 segundos sem parar (cálculo). Entre os lugares, há quase só areia e arbustos. O mesmo poço e o mesmo ônibus aparecem em vários lugares; quase todos têm o mesmo corpo e a mesma mochila.
- [Fato] O bar e a forja são salas escuras e quase vazias, mesmo às 10h. Fotos `H_bar.png` e `H_forja.png`.
- **Sugestão:** reduzir as distâncias, criar um marco visível a cada 15 a 20 segundos de corrida e variar os corpos dos personagens principais.

## Defeitos que dá para repetir
1. **Tela preta travada:** deixe a sede quase cheia, fale com alguém e espere. (Problema 2.)
2. **Memória:** comece um jogo e corra para nordeste por 30 segundos, com o gerenciador de tarefas aberto.
3. **Sair sem perguntar:** Esc, seta para cima, Enter.
4. **Espada recusada com espaço para ela:** derrube um bandido de espada e reviste, com cantil e flechas na mochila. Aparece "Não cabe na mochila", embora "Segunda arma" esteja vazia. Foto `I_pega.png`.
5. **"Inteiro" com a vida pela metade:** abra a ficha durante uma luta.
6. **Alcance curto por baixo e por cima:** fique logo abaixo de um monte de sucata, com o boneco já por cima do desenho. O aviso de catar não aparece até você andar mais um pouco. Foto `18_b.png`.
7. **Texto fora de hora:** desmaiei às 19h15 com "O sol vence. Tudo escurece."
8. **Barra de rolagem branca do navegador** dentro dos menus. Fotos `p1_pers.png` e `p6.png`.

Observação: as letras do jogo não carregaram porque a pasta de fontes não veio na cópia que recebi. Não conto isso como defeito.

## O que eu cortaria ou deixaria para depois
- Parte do tamanho do mapa e novos lugares.
- Alguns dos sete grupos de fama. No primeiro dia, todos aparecem como barras paradas.
- Uma ou duas entre fome, sede, sono, sol, frio e areia quente nas primeiras horas.
- Sistemas de fim de jogo (carga, caravanas, preço por lugar), até a primeira hora estar boa.

## Se houvesse só um mês
- **Semana 1:** memória, tela preta, confirmação ao sair e salvamento automático.
- **Semana 2:** noite legível, pausa em conversas e lojas, sede mais lenta, visão inicial mais aberta.
- **Semana 3:** refazer os primeiros 20 minutos: dicas, inimigo sozinho, primeira roupa e só depois o Brasa.
- **Semana 4:** pôr de 5 a 8 pessoas que nunca viram o jogo para jogar, sem ajudar, e corrigir onde pararem.

## Originalidade e público
[Opinião] Lembra Kenshi na liberdade, na dureza e na mochila em grade, e jogos de luta com fôlego e esquiva. O que é próprio é o mar seco, a Arca, os Filhos do Sal e o tom das falas. Público provável: quem gosta de sobrevivência dura e de descobrir o mundo sozinho. Hoje, mesmo esse público pode desistir antes de chegar à cidade.

## O que não consegui avaliar
- **Som.** Pelo código, há música e efeitos gerados na hora, com volumes separados para música e sons. Não sei se é agradável ou se cansa.
- **Velocidade num computador real.** Uma medida aqui deu cerca de 57 quadros por segundo, sem placa de vídeo. É só uma medida.
- Vibração e sensação de um controle de verdade.
- A luta completa contra o Capataz e a Couraça, as missões longas e o final.
- Companheiros, casa própria, bichos de carga, caravanas e tempestade de areia.
- As raças Escamado e Casco jogadas do início.
- A aparência com as letras originais.
- Diversão ao longo de horas: isso só pessoas jogando respondem.
