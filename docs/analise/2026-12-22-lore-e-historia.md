# Rahal: a lore, o que falta nela e uma proposta

22/12/2026. Para o Caio ler e aprovar. **Nada foi mudado no jogo.**

**Como ler as marcas**
- **[EXISTE]**: já está no jogo ou nos documentos de design.
- **[INVENÇÃO]**: ideia minha, só vale com o seu sim.

**Em cinco linhas**
- O mundo já tem boa história e ótimas falas. O que falta é um segredo que ligue tudo e faça valer a pena juntar pistas.
- Muitas pistas já estão no jogo, soltas: os canos, o livro do Cobrador, a palavra "volta", o número sete, o pano azul.
- A proposta quase não cria coisa nova. Ela dá um motivo comum ao que já existe.
- O segredo: **a Torre não ficou sem dono. Ficou sem ninguém para render o turno.**
- Nada vira missão. Quem não prestar atenção joga igual e não perde nada.

---

## 1. A lore de hoje, em uma página

Tudo nesta seção é **[EXISTE]**.

**O que aconteceu.** Aqui era mar. O Reino de Sefar mandava nele, com naves e um trem. A água salgou, o Reino ergueu a Torre para tirar o sal, e a Torre bebeu o mar em três gerações. A última frota encalhou e virou a Arca. Quem estava dentro ficou com a água e se chamou de Império.

**Hoje.** Passaram uns duzentos anos. A Arca bate as cunhas e cobra o Dízimo. As Correntes vendem gente para as minas de sal. A Ferrugem arranca trilho, faz arma e promete água para todos. Os Filhos do Sal querem que a Torre pare. Os Peregrinos querem chegar nela.

**Você.** Ninguém. Fugiu de uma mina. O rádio fala nomes, às vezes o seu, mas fala o de muita gente.

| Assunto | Onde o jogador encontra |
|---|---|
| Reino, Secagem, Torre, Império, Correntes, "Você" | Abertura e diário, liberados no minuto zero (`historia.js`) |
| A Arca por dentro, passe, cunhas | Velho Anselmo, no bar |
| Dízimo, livro preto, "alguém tem que pagar os canos" | O Cobrador, no portal, de três em três dias |
| A Torre e o rádio | Irmã Vela, o peregrino da estrada, o Mosteiro |
| A meia âncora, o Senhor da Ferrugem | Dimas, Joana, o esqueleto do oásis, o cofre do trem |
| O trem | Tonha, Joana, Tobias, Estação Velha, a placa "Linha 4" |
| Filhos do Sal | Kesh, Ishka, Pequi, Osha, Tesh, Rukh, Sira, Nila, Oru |
| A água das Fendas e a bomba | O chão que bate, o jarrão, a gruta, a Raspagem |
| Cascos | Odete, o Cemitério de Naves, o diário |
| Cânions | Jandira, Mestre Tibo, Irani |
| Os de Baixo | Zinco |
| O mundo que muda | Boatos, bandeiras, guardas, Nair, Onofre, Ruk, Dalva, Jari |
| Vidas pequenas | Nove bilhetes, nas garrafas e mochilas perdidas |
| As cinco ruínas | Sem texto. Continuam assim. Este relatório também não explica |

**O que já é forte e deve ficar:** a água calada das Fendas. O jogador ouve um baque no chão, acha a bomba, fecha o registro, e a vila muda. Ninguém pediu. É o modelo para todo o resto.

---

## 2. Buracos e contradições

Caminhos sem pasta são de `experimentos/mvp-deserto/`. "Lore" é `docs/design/2026-12-18-lore.md`.

### O jogo contradiz o jogo ou o design

| # | O problema | Onde | Conserto sugerido |
|---|---|---|---|
| 1 | A Vela manda olhar para o **sul** e a Osha diz que a Torre fica "lá no sul". No mapa maior ela está a **leste e um pouco ao sul** | `jogo.js:2554`, `jogo.js:2794`, `terras.js:14` | Trocar por "leste" nas duas falas |
| 2 | A lore põe a Cidade Branca "longe ao leste". No mapa ela está ao **sul** | Lore:212, `terras.js:12` | Corrigir o documento, não o jogo |
| 3 | O rádio velho é prometido no diário, mas **não existe** no mini jogo. Nem o rádio do ônibus, que três textos mandam escutar. Só o do Mosteiro funciona | `historia.js:25`, `jogo.js:2165`, `2555`, `4220`; `povo.js:67` | É o maior buraco. Ver a seção 4 |
| 4 | "Você" é escravo fugido das minas para **as três raças**. O Casco é "propriedade" e não deveria ter o mesmo começo | `historia.js:24`, `historia.js:104` | Uma linha diferente por raça, até virem os três começos |
| 5 | "Ninguém voltou da Torre" e, no Mosteiro, "o vento devolveu alguns" | `historia.js:17`, `jogo.js:2556`, `povo.js:26` | Ótima briga de versões. Só tirar a certeza do diário |
| 6 | A última estação é o Ponto Final, mas o fim dos trilhos é a Estação Velha | `historia.js:11`, `historia.js:69`, `jogo.js:2608`, `2615` | A linha tem duas pontas. Ver "O trem" na seção 3 |
| 7 | O Reino acabou há uns 190 anos, mas o último trem passou há **sessenta**, com o cofre do Reino | Lore:181, `jogo.js:2972` | O pessoal da linha continuou trabalhando. Ver a seção 3 |
| 8 | Osha tem 104 trocas de pele, uma por ano, e lembra da lama. O avô do Oru pescava ali. O mar acabou há 190 anos | `jogo.js:2594`, `2793`, `2809` | O fundo do Sal Branco secou bem depois do resto, há uns cem anos |
| 9 | Tudo era mar, mas há trilho, túnel, ônibus e posto no fundo dele | `historia.js:11`, `mundo.js:304`, `jogo.js:2513` | Foram feitos atrás da água que fugia. Ver a seção 3 |
| 10 | A Tonha pede cunhas para o "cartório da **Ferrugem**" para vender uma casa numa cidade **livre** | `jogo.js:3427` | "pro cartório da praça" |
| 11 | A Zuleica fala da Ferrugem como uma torre longe onde "ainda tem gente". Ela é vizinha do Posto da Ferrugem | `jogo.js:2511` | Trocar por algo que a Zuleica veria mesmo da porta do ônibus |
| 12 | A fama com os **bandidos** usa o símbolo das **Correntes**. A Lua diz que nunca negocia com as Correntes | `jogo.js:3268`, `jogo.js:2509` | Dar um símbolo próprio ao bando |
| 13 | "Quem não paga fica sem água", mas há poço de graça em todo canto | `historia.js:49`, `jogo.js:3052`, `terras.js:46` | O poço está baixando. Ver a seção 3 |
| 14 | A lore chama as luas de Mãe e Brasa. O código usa Lua Grande e Lua Menina | Lore:218, `jogo.js:4421` | O jogador não vê nenhum dos nomes. Os dois podem valer: gente fala "Menina", bandido fala "Brasa" |
| 15 | "Os de Baixo" é uma favela **grudada** no casco. No mapa fica um pouco afastada do muro | Lore:95, `terras.js:12` | Dizer que ali é só a "ponta" da favela, até a entrega da Arca |

### O que falta

1. **O segredo é contado antes de existir.** A abertura diz que a Torre bebeu o mar (`historia.js:101`). Quando a Ishka cochicha isso no bar (`jogo.js:2595`), o jogador já sabia.
2. **O diário fala como um deus.** Ele dá a verdade, não o que alguém acredita. Sem dúvida, não há o que descobrir.
3. **A criança-rei nunca aparece no jogo.** Nenhuma fala, nenhum boato.
4. **O Senhor da Ferrugem é só discurso dos outros.** Falta um hábito, um defeito, um gesto dele.
5. **As terras novas quase não têm história.** Vila Queimada, Almirante encalhado, Caravana perdida, Posto abandonado, Porto Seco, Máquinas paradas, Farol Tombado e a Cidade engolida são só cenário. O Verde e as Dunas não têm ninguém e não têm boato.
6. **Quase todo boato é dica de jogo.** Poucos se contradizem. E mundo vivo é gente errada com convicção.
7. **Os nove bilhetes se sorteiam em qualquer lugar.** Um bilhete do deserto pode sair no Verde.
8. **Há aviso de "Anotado no diário" e lista de tarefas antigas** (`jogo.js:3263`, `3495` em diante). Vêm de antes da sua regra do sandbox. Nada desta proposta usa isso.

---

## 3. A proposta

### 3.1 A verdade por trás do mundo (só para nós)

Tudo aqui é **[INVENÇÃO]**, montado em cima de peças que já existem. O jogo nunca conta isto inteiro.

**A Torre tinha turno.** Uma equipe de gente, Filhos do Sal e Cascos cuidava dela. De tempos em tempos vinha outra equipe a pé render a primeira. Quem fazia esse caminho tinha um nome de ofício: **rahal**, o que anda. Era um trabalho, não um destino.

**Desligar tinha regra.** A Torre puxa água por dez registros. Para fechar os dez, a ordem precisava do selo inteiro: a metade do rei e a metade do almirante. Por isso o selo era partido. A meia âncora nunca foi coroa. **É a ordem de parar a Torre.** Todos brigam por ela pelo motivo errado.

**A ordem nunca veio.** Em cada uma das três gerações alguém propôs parar. Em cada uma, as cidades que bebiam dela disseram "ano que vem". Não houve vilão. Houve sede e conta de chegar.

**O último turno fechou a porta por dentro.** Cansou de esperar. Fechou três registros sem ordem e viu, longe, uma cidade secar por causa disso. Parou no sete. Depois virou para fora o sal que a Torre cospe e fez a tempestade, para ninguém entrar e abrir de novo. E passou a mandar pelo rádio, todo dia, o jeito de fechar o resto.

**É isto que o Mosteiro escuta.** A voz conta de trás para frente e para no sete **[EXISTE]**, porque sete registros ainda estão abertos. A segunda palavra é "volta" **[EXISTE]**. Os Peregrinos entendem "volte". É **volta de registro**, a mesma que você dá na bomba da Raspagem **[EXISTE: "a roda dá mais três voltas e para"]**.

**A outra voz vem da Arca.** Pela lei de Sefar, a rendição tem de ser chamada pelo nome, todas as noites, até aparecer. Ninguém aparece. A Arca chama mesmo assim, há duzentos anos, porque parar seria admitir que abandonou a equipe. Os nomes saem **do livro do Cobrador**. É só por isso que o rádio diz o seu: você já foi dívida de alguém. Sem profecia, como manda a lore.

**A Arca não faz água. Recebe.** As máquinas dela limpam a água de verdade, e gastam sal nisso **[EXISTE]**. Mas a água chega por um cano, da Torre. "Alguém tem que pagar os canos" **[EXISTE]**. Se a Torre parar, a Arca seca. O Almirantado sabe. O povo de dentro, não.

**A Torre ainda bebe.** Acabou o mar, ela puxa a água de baixo. Os poços do deserto descem um pouco por ano. O Dízimo ainda parece bravata, mas um dia não será.

**Por que não é simples.** Fechar a Torre devolve a água do fundo, devagar, e mata de sede quem vive do cano, começando pelos de Baixo. Manter aberta seca os poços, começando pelas Fendas. Não existe botão certo.

### 3.2 O que nunca será dito

- O que são as cinco ruínas. Nem aqui.
- Quem ainda respira no rádio, nem há quanto tempo.
- Se o Senhor da Ferrugem é herdeiro.
- Por que a água das Fendas canta.
- O que era o bicho da Ossada, nem o do Osso do Mundo.
- Qual lado está certo sobre a Torre.
- E o jogo nunca explica o próprio título com todas as letras.

### 3.3 Três segredos menores [INVENÇÃO]

**A criança-rei é um cargo.** Quando um menino cresce, põem outro. Quem viu o rei há cinquenta anos viu um menino; quem viu ontem, também. O boato oficial de que a criança morreu **[EXISTE na lore]** continua valendo, e os dois podem estar certos.

**Os meninos que crescem precisam ir para algum lugar.** Alguns vão para a Guarda Dourada, sem explicação. O Senhor da Ferrugem foi capitão dela **[EXISTE]** e guarda uma metade do selo desde criança. Ele lembra de uma janela e de gente se curvando. Pode ser memória ou vontade. Nem ele sabe **[EXISTE: "nem ele mesmo"]**.

**O trem correu atrás do mar.** Quando a praia fugia, o Reino estendia a linha. Cada estação foi porto por uns anos. A Linha 4 é a quarta esticada e aponta para o Sal Branco, onde o mar morreu por último. Uma ponta é o Ponto Final, a outra é a Estação Velha. Quando o Reino acabou, o pessoal da linha seguiu trabalhando sozinho, de farda, por mais de cem anos. O último trem levava a metade do almirante para o leste, para alguém terminar o serviço. Não chegou. A **Guilda** nasceu dessa gente: daí o pano azul e a roda no selo **[os dois EXISTEM; a origem é INVENÇÃO]**.

### 3.4 Linha do tempo

| Quando | O que houve | Marca |
|---|---|---|
| Muito antes | Os Filhos do Sal vivem no mar raso | EXISTE |
| 400 anos atrás | Nasce o Reino de Sefar | EXISTE |
| 260 | A Torre é erguida. Filhos do Sal mostram onde a água é funda | EXISTE / a segunda parte é INVENÇÃO |
| 250 a 190 | A Secagem. O trem persegue a praia | EXISTE / o trem é INVENÇÃO |
| Uns 190 | O último turno fecha a porta e a tempestade começa. A frota vira a Arca | INVENÇÃO / EXISTE |
| 150 | Cunhas, Dízimo, cidades livres | EXISTE |
| Uns 100 | O fundo do Sal Branco acaba de secar | INVENÇÃO (conserta Osha e Oru) |
| Uns 70 | O cano velho estoura no oeste. O Verde começa a crescer | INVENÇÃO |
| 60 | O último trem | EXISTE |
| Depois do trem | A avó da Jandira cava a primeira casa nos Cânions | a data é INVENÇÃO |
| 40 | As Correntes abrem as minas. O Abade começa a escutar | EXISTE |
| 23 | A Guilda perde uma caravana nas Dunas e cala | INVENÇÃO |
| 20 | O capitão expulso funda a Ferrugem | EXISTE |
| Hoje | Você foge | EXISTE |

### 3.5 No que cada um acredita

A crença principal de cada grupo já existe, salvo onde marquei. A coluna "o que não querem ouvir" é toda **[INVENÇÃO]**.

| Quem | O que diz | Onde brigam entre si | O que não querem ouvir |
|---|---|---|---|
| **Império da Arca** | Nós fazemos a água. Sem nós, o mundo acaba | O povo acredita, o Almirantado não | A água vem de fora |
| **Os de Baixo** | Um dia a gente sobe | Subir, ou derrubar a escada? | Se a Torre parar, eles secam primeiro |
| **Ferrugem** | O selo faz um rei, e o rei abre a água | Os velhos querem água, os novos querem guerra | O selo fecha. Não abre |
| **Correntes** | Só cobramos dívida | O Capataz e os que tinham medo dele | A lista deles é o livro do Cobrador |
| **Cidades livres** | O Reino morreu. Deixem a gente em paz | Pagar o Dízimo ou esconder comida | O poço está baixando |
| **Filhos do Sal** | A Torre é uma ferida | Os velhos esperam, os novos querem ir lá | Foi gente deles que mostrou onde furar |
| **Peregrinos** | A Torre chama. Lá é melhor | "Volta" é promessa ou é instrução? | O Mosteiro era a casa onde a rendição esperava. Eles são netos de quem não entrou |
| **Guilda** | A estrada é de quem anda | Fechar ou abrir o sul | A caravana perdida, e quem a mandou |
| **Bandidos** | Todo mundo cobra. A gente cobra de frente | O bando do Brasa tem fome. O do Cascalho tem preço | Que uma bandeira limpa faz a mesma coisa |

**As três raças**
- **Humanos** contam a história em anos e em reis. Acham que o mundo acabou. Para eles a Secagem é passado.
- **Filhos do Sal** contam em trocas de pele. O mundo não acabou, foi roubado, e o ladrão ainda está de pé. Alguns têm vergonha do que os avós mostraram ao Reino **[INVENÇÃO]**.
- **Cascos** esperam ordem **[EXISTE]**. Para eles o Reino não caiu: só está demorando a responder. Os selvagens cansaram de esperar. Um Casco acordado precisa decidir o que fazer sem ordem, e isso já é uma história inteira.

### 3.6 A história de cada região

Em cada uma: o que houve, o que já se vê, o que se conta e uma mudança possível. O que houve é **[INVENÇÃO]**. O que se vê é **[EXISTE]**.

**Terras do começo.** Foram os primeiros portos a ficar sem água.
- *Se vê:* o ônibus, a Cisterna, a Ossada, o balcão feito de porta de vagão.
- *Se conta:* a Celeste diz que o bicho andava no céu; o diário diz que era do mar. Ninguém ganha essa discussão.
- *Pode mudar:* as marcas da água na parede da Cisterna vão ficando mais altas que a água.

**Sal Branco.** O ponto mais fundo. O mar morreu aqui por último, há uns cem anos. O Farol Tombado guiou barco de verdade e, no fim, guiou gente a pé.
- *Se vê:* as Fendas, a Raspagem, a Mina Funda, o farol.
- *Se conta:* a Osha diz que o mar foi bebido. O Tesh diz que mar morto se vende por bloco.
- *Pode mudar:* já muda, com a bomba. Com ela parada, um dia a poça ao pé do farol pode ter água de manhã.

**Cânions Vermelhos.** Quando o mar baixou, a água fugiu por aqui e cortou a pedra. Bem depois veio gente da linha, sem trem e sem emprego, e cavou casas.
- *Se vê:* a Vila na Pedra, a Passagem, o ninho, o Covil.
- *Se conta:* o Mestre Tibo diz que foi o vento que fez o arco. A Irani jura que achou uma concha lá em cima, onde só cabra vai.
- *Pode mudar:* se a Mãe cair, as cabras descem e ficam gordas. No outro ano não há capim.

**As Cinzas.** Era a fundição do Reino. O casco da Torre nasceu aqui e a cinza é escória de gerações. A Ferrugem não escolheu o lugar pela guerra, escolheu pelo entulho.
- *Se vê:* o Forte, a Forja dos Trilhos, o Ferro-velho, a Vila Queimada com o poço seco.
- *Se conta:* a Ferrugem culpa o Império pela Vila Queimada e o Império culpa a Ferrugem. **O poço secou e os moradores queimaram as próprias casas antes de ir embora**, para ninguém cobrar imposto delas. Um poço seco no meio da praça é toda a prova.
- *Pode mudar:* cada trilho que falta na linha aparece como arma na Forja.

**Baía Seca.** O porto da frota. As naves foram empilhadas, menos uma. A tripulação do **Almirante** votou contra: não queria morar em cima dos outros. Ficou sem água e sem nome na história oficial.
- *Se vê:* o muro branco, Os de Baixo, o Porto Seco, a nave encalhada sozinha, longe da Arca.
- *Se conta:* a Arca diz que a nave do Almirante caiu heroicamente. Os de Baixo dizem que foi a única que prestava.
- *Pode mudar:* no portão, a fila de quem trocou tudo por água cresce ou some conforme as caravanas chegam.

**O Verde.** O cano da Torre passava pela Arca e seguia até uma cidade rica no oeste. Um dia estourou. A água doce subiu pela rua, depois o mato. O povo saiu por medo de doença, porque a Arca avisou que a água estava envenenada. Não estava.
- *Se vê:* a Cidade engolida, o Lago fundo, a Trepadeira.
- *Se conta:* "Quem bebe de lá cria folha no pulmão." Quem bebeu não voltou para desmentir. Só não quis voltar.
- *Pode mudar:* se as caravanas passarem a trazer água e madeira de lá, a Arca põe guarda na estrada.

**Mar de Dunas.** Nunca teve ilha, porto nem nada. A Guilda tentou abrir ali uma rota até a Torre, para comprar água sem a Arca. Mandou uma caravana grande, com a mestra Lucinda. O Posto abandonado seria a primeira parada. O poço não deu água.
- *Se vê:* quatro carroças, a bandeira da Guilda, o posto de poço seco, o Osso do Mundo.
- *Se conta:* a Guilda diz que nunca houve rota no sul. As estacas com pano azul dizem que houve **[estacas nas Dunas são INVENÇÃO]**.
- *Pode mudar:* o vento cobre e descobre as carroças. O bilhete da mestra só aparece depois de uma tempestade.

**A Tempestade e a Torre.** O Mosteiro era a casa da rendição: enfermaria, sino e camas. Por isso "sempre curou" **[EXISTE]**. As Máquinas paradas empurravam a água para o oeste.
- *Se vê:* para-raios, areia virada vidro, máquinas, o vento que empurra você para trás.
- *Se conta:* a Vela diz que lá é melhor. O Abade diz que é porta fechada. O Casco para na beira e não entra: ninguém mandou.
- *Pode mudar:* só na entrega da Torre. Até lá, o vento varia e o rádio também.

---

## 4. Como o jogador descobre

**Regra de ouro:** cada segredo tem pelo menos três pistas, de três tipos, em lugares diferentes. Nenhuma basta. Nenhuma avisa que é pista.

**1. Ambiente.** Marcas de prego na parede da Cisterna. O muro da Arca úmido do lado do nascente. Manchas de mato em linha reta entre a Arca e o Verde. Uma fila de camas iguais no Mosteiro, todas arrumadas, nenhuma usada.

**2. Objetos.** O texto do item muda de sentido depois. A roda no selo da Guilda parece de carroça, até você ver um trem. A meia âncora tem letras cortadas no verso.

**3. Conversas.** Cada pessoa sabe um pedaço, e mal. Ninguém diz "vá até lá". Quem já falou do assunto pode mudar de ideia: o Dimas fala diferente se a âncora foi para a Ferrugem ou para a Tonha.

**4. Boatos em par.** Sempre duas versões, em dias diferentes, sem o jogo dizer qual presta.

**5. O rádio.** A melhor ferramenta, e hoje falta. Sugiro primeiro o rádio **do ônibus**, no Posto 7: de madrugada, um chiado com nomes; de tarde, números. Às vezes um nome é de alguém que você conhece. Raramente, e sem destaque, é o seu. Se ninguém escutar, nada se perde.

**6. Coisas que mudam.** O dono do lugar muda **[EXISTE]**. O preço da água conta o resto: quando sobe na cidade, algo aconteceu com o cano, o poço ou a caravana.

**7. O diário vira caderno de ouvido.** Em vez de "a Torre bebeu o mar", escrever "a Osha diz que a Torre bebeu o mar". Uma página pode ter duas versões, uma embaixo da outra. Sem marca de completo.

**Como as pistas se somam, no caso da Torre:**

| Pista | Onde | Marca |
|---|---|---|
| "Conta de trás para frente. Para no sete" | Rádio do Mosteiro | EXISTE |
| "A segunda palavra é volta" | Abade | EXISTE |
| A bomba para depois de três voltas | Raspagem | EXISTE |
| "Tem que pagar os canos" | Cobrador | EXISTE |
| "Volta é de registro" | Abade, outro dia | INVENÇÃO |
| "...AS DEZ" no verso do bronze | Meia âncora | INVENÇÃO |
| O muro que pinga do lado do nascente | Zinco | INVENÇÃO |

Quem juntar dez, sete e volta entende sozinho. O jogo não confirma. Essa pessoa vai contar para outra, e é assim que o Rahal fica maior.

**O que não fazer:** abrir porta com pista, dar recompensa por descobrir, juntar as pistas numa tela, ou fazer alguém resumir a história no fim.

**Ordem de trabalho, do mais barato ao mais caro**
1. Corrigir as falas da seção 2 e pôr as amostras abaixo. É só texto.
2. Bilhetes por região e boatos em par.
3. O diário em voz de gente.
4. O rádio do ônibus.
5. O resto, junto com a entrega de cada região.

---

## 5. Amostra pronta para usar

Tudo nesta seção é **[INVENÇÃO]**. Os personagens e os itens já existem.

### Doze falas

Cada linha é um balão.

**Velho Anselmo**
> Eu vi o rei, da vez que entrei na Arca. Um menino numa janela. Eu ainda tinha todos os dentes.
> Outro dia passou um homem de lá e disse que também viu o menino. Menino comprido, esse.

**Tobias**
> Por que o trilho vai para lá? Lá não tem nada. Nunca teve.
> Meu avô contava que o avô dele assentava dormente atrás da praia. Chegavam, e ela já tinha saído.

**Dona Celeste**
> Meu pai marcava a água na parede da cisterna. Um prego por ano.
> O último prego dele fica acima da minha cabeça. Eu parei de pregar.

**Osha**
> Você nunca perguntou quem mostrou ao Reino onde furar. Ninguém de cima acha água funda sozinho.
> Agora varre essa porta para mim. Já falei demais.

**O Cobrador do Dízimo**
> O livro sobe para a Arca quando enche. Tem gente lá que lê os nomes em voz alta, a noite inteira.
> Para quem? Não perguntei. O meu também está escrito.

**Irmã Vela**
> Ontem o rádio disse "Vela". Fiquei de pé no escuro, com a mala na mão.
> Depois ele disse mais quatro Velas. Desfiz a mala.

**Abade Severo**
> Meu mestre dizia que "volta" é promessa. O mestre dele dizia que é volta de torneira.
> Pediram que ele cuidasse da horta. Foi uma horta muito boa.

**Noviça Lúmen**
> De madrugada são nomes. De tarde são números. E não é a mesma boca!
> Escrevi isso no caderno. O Abade pediu a folha emprestada. Faz um mês.

**Jandira**
> Minha avó chegou aqui com a colher de pedreiro e um apito de latão. Da colher ela falava o dia todo.
> Do apito, nunca. Meu irmão soprou uma vez. Ela saiu na porta e olhou para o norte.

**Zinco**
> Encosta a mão naquele muro, do lado do nascente, antes do sol. Molhado.
> Dizem que a água é feita lá dentro. Engraçado. Pinga do lado de fora.

**Dimas**
> O Senhor usa a metade dele no pescoço. Atrás tem letra. Perguntei o que estava escrito.
> Ele disse que era o nome dele. Eu sei ler, andarilho. Não era.

**Odete**
> Esse selo? Todo mundo acha que é roda de carroça.
> Roda de carroça não tem friso. Mas passa logo esse fardo, que o Quirino já está gritando.

### Seis bilhetes e achados

1. **Mosteiro, colado no fundo de uma caixa**
   > "Chamada da rendição. Presentes: nenhum. Repetir amanhã." (A mesma folha, com a mesma letra, umas quarenta vezes.)
2. **Vila Queimada, garrafa no poço seco**
   > "Levem as panelas e a porta. O resto eu queimo. Ninguém cobra imposto de cinza."
3. **O Verde, maço de cartas nunca entregues, com o selo da Arca rompido**
   > "Mãe, aqui tem água no chão. NO CHÃO. É a quinta carta. Alguém está lendo antes da senhora."
4. **Mar de Dunas, debaixo de uma carroça**
   > "Dia 9. A Lucinda diz que falta um dia. Dia 10. A Lucinda diz que falta um dia. Dia 11. Ninguém perguntou."
5. **Estação Velha, caderneta de bordo**
   > "Sem o cofre cabia mais um vagão de gente. O chefe disse não. Depois sentou no cofre e ficou olhando a plataforma."
6. **Almirante encalhado, riscado a prego na madeira**
   > "Votamos. 61 ficam, 14 sobem. Quem subiu levou a água. Quem ficou levou a tarde, que estava bonita."

### Seis descrições de itens

Para trocar as de hoje. A parte útil continua.

- **Meia âncora de bronze:** Metade do selo real de Sefar. Pesa mais do que parece. No verso, letras cortadas ao meio pelo próprio bronze: "...AS DEZ".
- **Cunhas:** Cobre batido, com um furo no meio. Pesam quase nada e guardam-se até no baú. Nas mais velhas, alguém raspou o rosto do rei com um prego.
- **Fardo da Guilda:** Lona azul, corda cruzada e um selo de chumbo com uma roda. Só compra quem não pergunta de onde veio. O nó é de gente que amarrava carga em coisa muito mais rápida que um bicho.
- **Bronze de navio:** Lasca de hélice, verde do mar que não existe mais. Numa ponta há marca de serra: alguém começou a cortar e desistiu.
- **Lata de óleo:** Óleo grosso de máquina. Para um Casco é comida: solta as juntas. Na tampa, a instrução de fábrica: "Aplicar e aguardar ordem."
- **Vidro de raio:** Onde o raio cai na areia, a areia vira isto. Os Peregrinos dizem que guarda a luz. Os Filhos do Sal dizem que guarda a sede.

### Quatro boatos, em dois pares

**A Vila Queimada**
- A: "A Ferrugem botou fogo numa vila inteira, lá nas Cinzas. Meu cunhado viu a bandeira."
- B: "Que Ferrugem, o quê. Foi a Arca, por três Dízimos atrasados. Meu cunhado viu a farda."

**O Verde**
- A: "Para lá do sul, no oeste, tem mato mais alto que gente. A água é doente. Quem bebe cria folha no pulmão."
- B: "Conheço um que foi beber no Verde. Mandou dizer que está gordo. Mandou dizer também que não procurem por ele."

---

## 6. O que decidir com o Caio

> **Decidido em 23/12/2026: o Caio disse sim às cinco.** A verdade (3.1) e o que nunca será dito (3.2) valem como lore oficial, só para nós:
> no jogo, tudo aparece em pedaços, na boca de quem conta, sem missão, lista ou aviso.

**1. Você aceita a verdade da Torre: um turno que nunca foi rendido e um selo que serve para fechar, não para reinar?**
Recomendo **sim**. Liga rádio, Torre, Arca, Ferrugem, Cascos e Peregrinos sem criar escolhido. É a decisão de que as outras dependem.

**2. A Arca recebe a água da Torre por um cano, em vez de fazer sozinha?**
Recomendo **sim**. É uma mudança na lore que você aprovou, por isso pergunto. As máquinas continuam existindo e gastando sal. Muda só de onde a água vem, e quase ninguém no mundo sabe.

**3. O diário pode deixar de dar a verdade e passar a contar o que cada pessoa diz?**
Recomendo **sim**, e manter a abertura como está. Ela é bonita e passa a ser a versão que todo mundo aprendeu, não a última palavra.

**4. Posso pôr um rádio que funciona, começando pelo do ônibus no Posto 7?**
Recomendo **sim**. O jogo já manda escutar e hoje não há nada para ouvir. O rádio de bolso fica para os três começos, só para o humano.

**5. "Rahal" pode ter sido, no passado, o nome do ofício de quem ia a pé render a Torre?**
Recomendo **sim, com cuidado**: uma única pista perdida, nunca explicada, e valendo para qualquer um que anda. Se achar perto demais de "o escolhido", tiramos e o resto continua de pé.

---

## 7. O que foi e o que não foi verificado

- **Lido:** todos os documentos de design, o CLAUDE.md, a história, o povo, os donos, as terras, os Cânions, os animais só nos textos, e as falas, bilhetes, boatos e itens do código do mini jogo. Da PASSAGEM, só o começo. Do pedido de artes, só os trechos de lore.
- **Conferido com conta:** as direções no mapa (do Ponto Final, a Torre fica a leste e um pouco ao sul; a Arca, ao sul).
- **Não testado:** não joguei. As falas novas não foram vistas no balão do jogo, então o tamanho delas na tela precisa ser conferido.
