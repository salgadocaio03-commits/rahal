# Três caminhos mais fundos: comerciante, facções e carreira solo (plano, 29/12/2026)

Pedido do Caio: "Vamos melhorar a campanha do comerciante e da carreira solo e das facções também". **Aprovado em 29/12/2026,
inteiro, com os duelos e a luta de aposta de volta ("isso é legal e quero testar"). Só ficou de fora ensinar golpe novo.**
"Campanha" aqui não vira história em ordem nem lista de tarefas: é cada caminho ter começo, meio e topo. Tudo se descobre
conversando e andando, nada tranca nada, dá para misturar os três e largar quando quiser.

## O que existe hoje
- **Comerciante:** preço por lugar, mercado que cai e volta (`G.mercado`), caixa das lojas, cofre, banca por cinco dias no Ponto
  Final, cunhas postas na caravana dos outros (`dinheiro.js`), três caravanas da Guilda (`estradas.js`). Não há caravana sua.
- **Facções:** fama com sete grupos (`GRUPOS`, `RIVAL` em `jogo.js`) que muda preço, portão e conversa, e lugares que trocam
  de dono (`donos.js`). Não dá para entrar em nenhuma.
- **Solo:** 18 habilidades até o nível 30, com o último marco no 25, e 12 armas lendárias (`LENDARIAS`). Nenhuma roupa
  lendária, e nenhum lugar mostra o que você já juntou.

## Caminhos pensados
1. Uma campanha para cada um, em ordem (recusada: vira jogo linear).
2. Só ajustar números, pagar mais e bater mais forte (recusada: não dá coisa nova para fazer).
3. **Escolhida:** aproveitar o que já anda sozinho (caravanas, donos, habilidades) e deixar o jogador entrar nisso.

## Entrega 1: o comerciante com caravana própria
- **Começo:** com um bicho de carga e uma pessoa paga, no Posto da Guilda ou na loja de qualquer região, monta-se a caravana.
- **Carga:** a mesma tela de troca das lojas. Você escolhe o que vai, até onde, e o que comprar lá para trazer.
- **Caminho:** só estradas que você conhece (andou ou tem o mapa). Água e comida contam, e o Vazio é o mais perigoso e o que paga mais.
- **Ordem fixa:** repete a mesma viagem com a carga de um baú da base, até mandar parar ou faltar mercadoria.
- **Viagem:** anda de verdade no mundo, igual às da Guilda. Dá para ir junto ou mandar sozinha; longe é conta, perto é gente.
- **Perigo:** decide pela escolta e pela estrada. Assaltada longe de você, deixa os destroços no lugar e dá para recuperar o resto.
- **Notícia:** chega por boato e por quem voltou, nunca por aviso na tela.
- **Meio:** até três caravanas, e um ponto comprado (não alugado) em cada região, com quem atenda.
- **Pedido de loja:** o vendedor comenta o que falta; quem leva primeiro recebe bem mais.
- **Topo:** praça que você abastece por muito tempo melhora à vista (mais mercadoria, mais gente, banca nova), e um rival com
  nome começa a baixar preço e a pagar bandido contra você. Dá para comprar a parte dele, fazer trato ou arruinar o negócio.

### De onde vem a carga (pedido do Caio, 29/12/2026)
Quem joga como sempre jogou também precisa conseguir carga, e a base pode plantar e fabricar.
- **Andando:** quem anda com você ajuda a minerar, cortar e catar quando você faz isso; o que não couber vai para o bicho de carga.
- **Plantando:** a horta deixa de dar só legume. Você escolhe a semente: legume, erva de remédio, algodão-de-areia, tamareira
  (demora, depois dá sempre) e cacto (quase sem água). Semente se compra, se acha e varia por região.
- **Fabricando:** tear (algodão vira trapo, pano e lona), prensa (semente vira óleo), cozinha de conserva (comida que não estraga
  e vale mais) e oficina (flecha, faca, ferramenta). Forno, curtume e salga continuam, com fila de vários lotes.
- **Gente:** a pessoa contratada cuida da peça dela e o que fica pronto vai para o baú. Um catador traz o que há perto da base:
  sal, ferro, lenha, sucata. Por isso o lugar da base importa.
- **O círculo:** baú da base, ordem fixa da caravana, cidade, cunhas e o que faltava na base. Dá trabalho montar; depois anda sozinho.
- **Freio:** produção gasta água, comida e diária, e o mercado cai se você vende sempre a mesma coisa no mesmo lugar.

## Entrega 2: pertencer a uma facção
Cinco dão para entrar: Ferrugem, Império, Guilda, bandidos do Covil e Filhos do Sal. Moradores e peregrinos continuam só fama.
- **Entrada:** alguém de lá chama, quando a fama está boa. Você pode dizer não e voltar depois.
- **Uma por vez:** sair é possível; trair sai caro e eles lembram.
- **Três postos**, que se leem no emblema da roupa e no jeito como falam com você, nunca em barra ou número.

| Facção | O que só ela dá | O que cobra |
|---|---|---|
| Ferrugem | armadura e aço, cama no Forte, soldado que anda com você | nada de contrabando; o Império fecha a cara |
| Império | portas da Arca, água, papel que faz guarda obedecer | dízimo, e fechar os olhos para o que as Correntes fazem |
| Guilda | desconto em bicho, escolta mais barata, cofre sem taxa | entregar o que prometeu; bandido marca você |
| Bandidos do Covil | pedágio dividido, esconderijo, comprador para tudo | cidade desconfia, cartaz com a sua cara |
| Filhos do Sal | guias no sal, água escondida, gente que esconde você | não vender ninguém às Correntes, nunca |

- **Serviço:** sem quadro e sem lista. Você pergunta ao chefe se falta gente, ele conta o que está acontecendo, você vai ou não.
- **Topo:** chamar gente para tomar um lugar junto com você (usa `donos.js`), decidir quem fica lá e ver a cidade mudar.
- Quem manda na Arca, por que a Guilda nega a rota das Dunas e os outros mistérios continuam sem resposta.

## Entrega 3: a carreira solo
- **Quatro mestres, em duelo:** um contra um, difíceis, cada um com um jeito de lutar. Quem vence fica com a arma ou a roupa
  dele. Nenhum ensina golpe: a luta é a mesma de sempre.
- **Luta de aposta:** de noite, numa roda no chão, sem morte. Você põe cunhas em si ou nos outros.
- **A sua arma ganha história:** escolhida uma, ela aguenta até três encaixes, feitos no Bento, na Forja ou na bancada. As peças
  vêm de lugares e bichos difíceis (dente, casco, vidro de raio, ferro do céu) e aparecem no desenho. A luta continua igual.
- **Lugares fechados:** cofres e salas antigas que pedem gazua, corda, luz ou fôlego, com as melhores coisas lá dentro.
- **Seis peças de roupa lendárias**, cada uma num lugar difícil, com um efeito que muda o jeito de jogar.
- **Três bichos únicos**, velhos e enormes, cada um numa região, que se acham pelo rastro e pelo medo dos outros.
- **A parede:** na sua casa ou base, suportes para armas, roupas e troféus. O lugar vazio mostra só a sombra do que falta.
- **Andar só:** sem ninguém junto, os outros demoram mais para notar você; você dorme leve e percebe emboscada antes. A gente do mundo comenta.

## Regras das três
- O mundo não escala com o jogador. Nada de número novo na tela durante o jogo. Tudo no controle, teclado e mouse.
- Save novo a cada entrega, com conversão do antigo; nada do que o jogador tem se perde.
- Cada entrega tem teste próprio, passa pelos testes de peso e do jogo inteiro, e só vai ao ar com o sim do Caio.
- Desenhos novos no Blender: emblemas e fardas, as plantas e máquinas da base, o rival, os três bichos, as seis roupas e a parede.

## Ordem
Comerciante, facções, solo. As facções mexem na caravana (escolta, pedágio), então a caravana vem antes; e parte das roupas
lendárias mora nas facções, então o solo vem por último.
