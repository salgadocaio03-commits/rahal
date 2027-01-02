// Rahal: itens no estilo Kenshi. Cada item ocupa um retângulo na grade da mochila e tem peso.
// Equipamento por lugar do corpo: duas armas, cabeça, tronco, pernas, pés e a mochila (que define o tamanho da grade).
// O dinheiro são as cunhas: desde a v47 são um item na mochila (dá para guardar no baú), e corpo.cunhas lê e muda essa pilha. A sucata é um material: cata nos montes e vende.

// classe da arma: lamina (combo de cortes + golpe forte por cima), lanca (estocadas longas), clava (pancadas pesadas), arco
export const ITENS = {
  // armas
  faca: { nome: 'Faca', tipo: 'arma', classe: 'lamina', w: 1, h: 2, kg: 0.4, val: 10, dano: 0.10, vel: 1.3, alc: 74, arco: 0.35, fol: 0.08, eq: 0.10,
    desc: 'Curta e rapidíssima. Faz sangrar.' },
  espada: { nome: 'Espada', tipo: 'arma', classe: 'lamina', w: 1, h: 4, kg: 1.6, val: 70, dano: 0.17, vel: 1.0, alc: 100, arco: 0.3, fol: 0.12, eq: 0.16,
    desc: 'Reta e equilibrada. Combo de cortes e um golpe forte por cima.' },
  sabre: { nome: 'Sabre', tipo: 'arma', classe: 'lamina', w: 1, h: 4, kg: 1.3, val: 85, dano: 0.15, vel: 1.12, alc: 96, arco: 0.05, fol: 0.11, eq: 0.14,
    desc: 'Lâmina curva: o corte pega um arco mais largo.' },
  lanca: { nome: 'Lança', tipo: 'arma', classe: 'lanca', w: 1, h: 6, kg: 2.2, val: 60, dano: 0.17, vel: 0.95, alc: 150, arco: 0.8, fol: 0.12, eq: 0.15,
    desc: 'Alcança longe. Estoca reto: ruim para quem está do lado.' },
  porrete: { nome: 'Porrete cravejado', tipo: 'arma', classe: 'clava', w: 1, h: 3, kg: 2.0, val: 16, dano: 0.21, vel: 0.85, alc: 84, arco: 0.25, fol: 0.15, eq: 0.3,
    desc: 'Pesado. Quebra a guarda e tira o equilíbrio.' },
  maca: { nome: 'Maça de ferro', tipo: 'arma', classe: 'clava', w: 2, h: 3, kg: 3.6, val: 110, dano: 0.29, vel: 0.72, alc: 88, arco: 0.25, fol: 0.2, eq: 0.42,
    desc: 'Muito lenta. Quando acerta, derruba quase todo mundo.' },
  arco: { nome: 'Arco curto', tipo: 'arma', classe: 'arco', w: 2, h: 4, kg: 1.0, val: 80, dano: 0.22, vel: 1, alc: 720, fol: 0.08, eq: 0.08, puxa: 0.8, voa: [460, 320, 1.3],
    desc: 'Segure o golpe para puxar a corda e solte para atirar. Corda puxada até o fim vale mais que dois tiros afobados.' },
  // v85: mais armas de longe. puxa: segundos até a corda cheia; voa: [velocidade, quanto a puxada soma, segundos no ar]; arma: segundos para armar de novo
  arcoLongo: { nome: 'Arco longo', tipo: 'arma', classe: 'arco', maos: 2, w: 2, h: 6, kg: 1.9, val: 240, dano: 0.35, vel: 1, alc: 1000, fol: 0.1, eq: 0.12, puxa: 1.3, voa: [560, 420, 1.35], mira: 1150,
    desc: 'Da altura de quem usa. A corda demora a chegar no fim, mas a flecha vai longe e chega pesada. De perto, atrapalha.' },
  besta: { nome: 'Besta', tipo: 'arma', classe: 'arco', maos: 2, w: 3, h: 4, kg: 4.2, val: 330, dano: 0.42, vel: 1, alc: 800, fol: 0.04, eq: 0.55, puxa: 0.16, voa: [900, 0, 0.95], arma: 1.7, fura: 0.45, rompe: 1.6, cheia: true,
    desc: 'O arco é mola de caminhão. Armada, atira na hora e entra em chapa. Desarmada, são dois segundos de joelho no chão com a corda na mão.' },
  // um arco por bioma, cada um com um jeito. perto/longe: corte a mais de perto ou de longe; manso: em quem ainda não te viu; solto: atira andando
  arcoChifre: { nome: 'Arco de chifre', tipo: 'arma', classe: 'arco', maos: 2, bioma: 'canions', w: 2, h: 4, kg: 1.2, val: 150, dano: 0.17, vel: 1, alc: 560, fol: 0.07, eq: 0.1, puxa: 0.6, voa: [480, 260, 1.05], perto: 1.4, mira: 760,
    diz: 'Mais forte de perto', desc: 'Dois chifres de bode-de-fenda colados com breu. Curto, para atirar de cima de uma ponte estreita. De perto bate feito coice; de longe a flecha cansa.' },
  arcoCipo: { nome: 'Arco de cipó', tipo: 'arma', classe: 'arco', maos: 2, bioma: 'verde', w: 2, h: 5, kg: 0.8, val: 170, dano: 0.22, vel: 1, alc: 700, fol: 0.07, eq: 0.08, puxa: 0.85, voa: [470, 320, 1.3], manso: 1.8,
    diz: 'Muito mais forte em quem ainda não te viu', desc: 'Quatro cipós trançados, com folha nascendo no meio. A corda não estala. Quem não te viu continua sem saber de onde veio.' },
  arcoMola: { nome: 'Arco de mola', tipo: 'arma', classe: 'arco', maos: 2, bioma: 'cinzas', w: 2, h: 4, kg: 3.6, val: 230, dano: 0.25, vel: 1, alc: 740, fol: 0.12, eq: 0.14, puxa: 1.05, voa: [520, 380, 1.15], fura: 0.55,
    diz: 'Fura armadura', desc: 'Folhas de mola de vagão presas com braçadeira. Pesa, dói no ombro, e a flecha não quer saber se tem chapa na frente.' },
  arcoMastro: { nome: 'Arco de mastro', tipo: 'arma', classe: 'arco', maos: 2, bioma: 'baia', w: 2, h: 5, kg: 2.1, val: 200, dano: 0.25, vel: 1, alc: 720, fol: 0.1, eq: 0.3, puxa: 1, voa: [500, 340, 1.2], rompe: 2,
    diz: 'Abre a guarda e desequilibra', desc: 'Lasca de mastro com cabo de navio na corda. A flecha chega empurrando: quem está atrás do escudo sente do mesmo jeito.' },
  arcoOsso: { nome: 'Arco de osso', tipo: 'arma', classe: 'arco', maos: 2, bioma: 'dunas', w: 2, h: 4, kg: 0.7, val: 160, dano: 0.15, vel: 1, alc: 640, fol: 0.05, eq: 0.06, puxa: 0.5, voa: [500, 280, 1.15], solto: true,
    diz: 'Rápido, e dá para atirar andando', desc: 'Costela amarrada com fio azul. O povo do pano atira andando, porque parado na duna ninguém fica. Flecha leve, uma atrás da outra.' },
  arcoEspinha: { nome: 'Arco de espinha', tipo: 'arma', classe: 'arco', maos: 2, bioma: 'sal', w: 2, h: 6, kg: 1.7, val: 270, dano: 0.27, vel: 1, alc: 1250, fol: 0.1, eq: 0.12, puxa: 1.4, voa: [600, 480, 1.45], longe: 0.45, mira: 1350,
    diz: 'Quanto mais longe, mais forte', desc: 'A espinha inteira de um Nada-sal, com os espinhos para fora. Na planície branca tudo se vê de longe, e a flecha dele só ganha força no caminho.' },
  arcoRaio: { nome: 'Arco de cobre', tipo: 'arma', classe: 'arco', maos: 2, bioma: 'tempestade', w: 2, h: 5, kg: 1.6, val: 300, dano: 0.2, vel: 1, alc: 720, fol: 0.09, eq: 0.1, puxa: 1, voa: [500, 340, 1.25], efCheia: 'raio',
    diz: 'Com a corda cheia, a flecha dá choque', desc: 'Fio de cobre enrolado de ponta a ponta, com vidro nas pontas. Os irmãos juram que ele guarda um pouco de cada tempestade. A mão formiga.' },
  cintoFacas: { nome: 'Cinto de facas', tipo: 'arma', classe: 'arco', tiro: 'faca', municao: 'facaArr', qTiro: ['golpe1', 'golpe2'], soEu: true, discreta: true, w: 2, h: 2, kg: 0.4, val: 75, dano: 0.125, vel: 1, alc: 360, fol: 0.035, eq: 0.08, puxa: 0.3,
    desc: 'Três bainhas atravessadas no peito. As facas saem uma atrás da outra, de perto. Depois é ir buscar cada uma.' },
  facaArr: { nome: 'Facas de arremesso', tipo: 'municao', w: 1, h: 2, kg: 0.2, val: 7, max: 6, desc: 'Uma chapa só, sem guarda, com uma fita no fim para achar na areia. Vai no cinto de facas.' },
  flechaFerro: { nome: 'Flechas de ferro', tipo: 'municao', w: 1, h: 2, kg: 0.07, val: 2, max: 20, desc: 'Ponta comprida de quatro quinas. Passa pela fresta da chapa. Em quem está sem armadura, é uma flecha como as outras.' },
  flechaFogo: { nome: 'Flechas de fogo', tipo: 'municao', w: 1, h: 2, kg: 0.06, val: 3, max: 20, desc: 'Trapo com óleo amarrado na ponta. O corte é menor, mas quem leva pega fogo. Na chuva apaga no ar, e não sobra nada para recolher.' },
  picareta: { nome: 'Picareta', tipo: 'arma', classe: 'clava', ferramenta: true, w: 1, h: 3, kg: 3.0, val: 36, dano: 0.12, vel: 0.8, alc: 80, arco: 0.25, fol: 0.15, eq: 0.2,
    desc: 'Para tirar minério da pedra. Basta estar na mochila. Na mão, é uma arma ruim e pesada.' },
  flecha: { nome: 'Flechas', tipo: 'municao', w: 1, h: 2, kg: 0.04, val: 0.5, max: 20, desc: 'Ponta de chapa, pena de urubu. Dá para recolher depois.' },
  // roupas: def = quanto do golpe segura naquela parte; cor = como fica no desenho
  lenco: { nome: 'Lenço de cabeça', tipo: 'roupa', slot: 'cabeca', w: 1, h: 1, kg: 0.1, val: 4, frio: 0.05, def: 0.03, sol: 0.25, desc: 'Enrolado na cabeça, protege do sol: a sede sobe mais devagar.' },
  chapeu: { nome: 'Chapéu de aba', tipo: 'roupa', slot: 'cabeca', w: 2, h: 2, kg: 0.3, val: 9, frio: 0.03, def: 0.04, sol: 0.4, desc: 'Sombra boa. A sede sobe bem mais devagar no sol.' },
  veuB: { nome: 'Véu branco', tipo: 'roupa', slot: 'cabeca', w: 1, h: 2, kg: 0.2, val: 70, frio: 0.08, def: 0.03, sol: 0.45, desc: 'Cobre a cabeça e metade do rosto. Na Arca usam contra a poeira. E contra perguntas.' },
  elmoD: { nome: 'Elmo dourado', tipo: 'roupa', slot: 'cabeca', w: 2, h: 2, kg: 1.9, val: 190, frio: 0.05, def: 0.36, sol: 0, desc: 'Latão polido por fora, um número gravado por dentro. Quem usava cuidava muito bem dele.' },
  capaceteF: { nome: 'Capacete da Ferrugem', tipo: 'roupa', slot: 'cabeca', w: 2, h: 2, kg: 2.1, val: 85, frio: 0.05, def: 0.34, sol: -0.1, desc: 'Chapa preta com respiro de cano na frente. De longe, quem usa um desses é todo mundo igual.' },
  capacete: { nome: 'Capacete de sucata', tipo: 'roupa', slot: 'cabeca', w: 2, h: 2, kg: 1.8, val: 60, frio: 0.05, def: 0.3, sol: -0.1, desc: 'Uma panela velha com borda rebitada. Segura pancada na cabeça, mas esquenta.' },
  turbante: { nome: 'Turbante de viagem', tipo: 'roupa', slot: 'cabeca', w: 2, h: 1, kg: 0.3, val: 30, frio: 0.12, def: 0.05, sol: 0.5, desc: 'Muitas voltas de pano claro com uma faixa azul. O melhor contra o sol do meio-dia.' },
  capuz: { nome: 'Capuz de peregrino', tipo: 'roupa', slot: 'cabeca', w: 2, h: 2, kg: 0.4, val: 26, frio: 0.22, def: 0.04, sol: 0.35, desc: 'Roxo, como o dos Peregrinos da Torre. Cai até os ombros.' },
  oculos: { nome: 'Óculos de areia', tipo: 'roupa', slot: 'cabeca', w: 2, h: 1, kg: 0.2, val: 40, frio: 0, def: 0.03, sol: 0.1, desc: 'Lentes grossas numa tira de couro. A areia do vento não entra nos olhos.' },
  colete: { nome: 'Colete de couro', tipo: 'roupa', slot: 'tronco', forma: 'colete', w: 2, h: 2, kg: 2.0, val: 45, frio: 0.25, sol: 0.1, def: 0.16, cor: '#7a5032', desc: 'Couro grosso. Segura corte e pancada leve.' },
  jaqueta: { nome: 'Jaqueta de lona', tipo: 'roupa', slot: 'tronco', forma: 'jaqueta', w: 2, h: 2, kg: 1.2, val: 20, frio: 0.3, def: 0.1, cor: '#5c6a58', sol: 0.1, desc: 'Leve e fresca. Protege pouco.' },
  placas: { nome: 'Peitoral de chapas', tipo: 'roupa', slot: 'tronco', forma: 'placas', w: 2, h: 3, kg: 6.0, val: 160, frio: 0.12, sol: -0.15, def: 0.32, cor: '#8a8c88', lento: 0.06, desc: 'Chapas de ferro velho rebitadas. Pesado e quente.' },
  calca: { nome: 'Calça de couro', tipo: 'roupa', slot: 'pernas', w: 2, h: 2, kg: 1.6, val: 20, frio: 0.2, def: 0.12, cor: '#6a4a30', desc: 'Grossa nas coxas.' },
  grevas: { nome: 'Caneleiras de ferro', tipo: 'roupa', slot: 'pernas', forma: 'grevas', w: 2, h: 2, kg: 3.2, val: 75, frio: 0.08, def: 0.22, cor: '#7c7e7a', lento: 0.03, desc: 'Chapa nas canelas. Barulhentas.' },
  botas: { nome: 'Botas reforçadas', tipo: 'roupa', slot: 'pes', w: 2, h: 2, kg: 1.4, val: 18, frio: 0.1, def: 0.08, cor: '#3a2618', desc: 'Sola grossa: correr cansa um pouco menos.' },
  // roupas do Ponto Final (Dona Íris): mais bonitas, algumas boas no sol, outras na briga
  tunica: { nome: 'Túnica de linho', tipo: 'roupa', slot: 'tronco', forma: 'tunica', w: 2, h: 2, kg: 0.6, val: 24, frio: 0.15, def: 0.04, cor: '#d6cbb0', sol: 0.3, desc: 'Clara e larga: o sol escorrega nela. Protege pouco de lâmina.' },
  bata: { nome: 'Bata bordada', tipo: 'roupa', slot: 'tronco', w: 2, h: 2, kg: 0.7, val: 48, frio: 0.15, def: 0.05, cor: '#a63c2c', sol: 0.15, desc: 'Vermelha, com bordado de fio de sal nas mangas. Roupa de festa no Ponto Final.' },
  manto: { nome: 'Manto de peregrino', tipo: 'roupa', slot: 'tronco', w: 2, h: 3, kg: 1.1, val: 62, frio: 0.3, def: 0.07, cor: '#5c405e', sol: 0.35, capa: 'capa', desc: 'Roxo desbotado, igual ao dos Peregrinos da Torre. Fresco e comprido.' },
  sobretudo: { nome: 'Sobretudo de viajante', tipo: 'roupa', slot: 'tronco', forma: 'sobretudo', w: 2, h: 3, kg: 2.4, val: 95, frio: 0.5, def: 0.15, cor: '#46566a', sol: 0.05, desc: 'Lona dupla, azul de fábrica velha. Aguenta vento de areia e um corte ou outro.' },
  mantoB: { nome: 'Manto branco da Arca', tipo: 'roupa', slot: 'tronco', forma: 'tunica', w: 2, h: 3, kg: 1.2, val: 150, frio: 0.25, def: 0.06, cor: '#ece6d8', sol: 0.4, desc: 'Branco de verdade, sem uma mancha. Aqui fora ninguém consegue isso.' },
  trajeSeda: { nome: 'Traje de seda', tipo: 'roupa', slot: 'tronco', forma: 'sobretudo', w: 2, h: 2, kg: 0.6, val: 320, frio: 0.15, def: 0.03, cor: '#7a4a86', sol: 0.25, desc: 'Escorre na mão feito água. Não protege de nada, só de porteiro.' },
  couracaD: { nome: 'Couraça dourada', tipo: 'roupa', slot: 'tronco', forma: 'placas', w: 2, h: 3, kg: 5.4, val: 380, frio: 0.1, sol: 0, def: 0.35, cor: '#d2a240', lento: 0.05, desc: 'Peitoral da guarda da Arca. Brilha tanto que se vê de longe. É esse o defeito.' },
  fardaF: { nome: 'Farda da Ferrugem', tipo: 'roupa', slot: 'tronco', forma: 'placas', w: 2, h: 3, kg: 5.2, val: 150, frio: 0.2, sol: -0.1, def: 0.29, cor: '#8e4a26', lento: 0.05, desc: 'Peitoral cor de ferrugem com um número riscado por cima de outro número. Já foi de mais de uma pessoa.' },
  brigantina: { nome: 'Brigantina de rebites', tipo: 'roupa', slot: 'tronco', forma: 'colete', w: 2, h: 3, kg: 4.4, val: 215, frio: 0.25, sol: 0.1, def: 0.27, cor: '#6e3426', lento: 0.03, desc: 'Couro vermelho por fora, placas rebitadas por dentro. Quase tão boa quanto as chapas, bem mais leve.' },
  // contrabando: só quem vive fora da lei compra e vende (a Lua e a Armaria da Ferrugem). O Cobrador do Império toma o que achar.
  erva: { nome: 'Erva-de-sal', tipo: 'contrabando', ilegal: true, w: 1, h: 1, kg: 0.1, val: 18, max: 8, desc: 'Folha seca que se masca para esquecer a sede. A Arca proíbe: diz que ela amolece o povo.' },
  polvora: { nome: 'Pólvora em saco', tipo: 'contrabando', ilegal: true, w: 1, h: 1, kg: 0.6, val: 26, max: 5, desc: 'Pó preto que cheira a ovo podre. Só o Império pode ter. A Ferrugem paga bem por ela.' },
  fardo: { nome: 'Fardo da Guilda', tipo: 'contrabando', ilegal: true, w: 2, h: 2, kg: 9, val: 58, desc: 'Lona azul, corda cruzada e um selo de chumbo com uma roda. Só compra quem não pergunta de onde veio. O nó é de gente que amarrava carga em coisa muito mais rápida que um bicho.' },
  ferroArca: { nome: 'Lingote da Arca', tipo: 'contrabando', ilegal: true, w: 1, h: 2, kg: 2.2, val: 40, max: 3, desc: 'Ferro bom, com o selo da Arca batido em cima. Roubado de alguma caravana. Ninguém honesto toca nisso.' },
  // v49: carga e máquinas
  forragem: { nome: 'Forragem', tipo: 'forragem', w: 1, h: 2, kg: 0.8, val: 2, max: 6, desc: 'Feno de capim-do-sal e palma picada. Comida de bicho de carga.' },
  oleo: { nome: 'Lata de óleo', tipo: 'oleo', w: 1, h: 1, kg: 0.5, val: 6, max: 5, desc: 'Óleo grosso de máquina. Para um Casco é comida: solta as juntas. Na tampa, a instrução de fábrica: "Aplicar e aguardar ordem."' },
  kitReparo: { nome: 'Kit de reparo', tipo: 'reparo', w: 2, h: 1, kg: 1.2, val: 22, max: 3, desc: 'Rebites, arame, chapa fina e uma chave torta. Conserta o corpo de um Casco (gasta também um pedaço de sucata).' },
  bracoCasco: { nome: 'Braço de Casco', tipo: 'pecaCasco', parte: 'braco', w: 2, h: 3, kg: 6.0, val: 110, desc: 'Um braço inteiro, de pistão e chapa, arrancado de um porão. Um Casco instala no lugar do dele e bate mais forte.' },
  pernaCasco: { nome: 'Perna de Casco', tipo: 'pecaCasco', parte: 'perna', w: 2, h: 3, kg: 7.0, val: 110, desc: 'Uma perna de mola dura. Um Casco instala no lugar da dele e anda mais ligeiro.' },
  chapaCasco: { nome: 'Chapa de Casco', tipo: 'material', w: 2, h: 2, kg: 2.5, val: 22, max: 4, desc: 'Chapa rebitada e grossa, tirada de um Casco selvagem. O Bento e a Ferrugem pagam bem.' },
  tanga: { nome: 'Trapo de pano', tipo: 'roupa', slot: 'pernas', w: 1, h: 1, kg: 0.2, val: 0, frio: 0.03, def: 0, cor: '#8a7656', curta: true, desc: 'Um pano de saco amarrado na cintura. Foi o que sobrou da prisão.' },
  bombacha: { nome: 'Bombacha de linho', tipo: 'roupa', slot: 'pernas', w: 2, h: 2, kg: 0.5, val: 18, frio: 0.12, def: 0.04, cor: '#c8b894', desc: 'Larga e fresca. Corre-se bem com ela.' },
  camisaCarga: { nome: 'Camisa de carregador', tipo: 'roupa', slot: 'tronco', w: 2, h: 2, kg: 0.8, val: 14, frio: 0.18, def: 0.05, cor: '#a2452c', sol: 0.15, desc: 'Pano grosso cor de telha, gasto nos ombros onde a alça da mochila passa.' },
  calcaCarga: { nome: 'Calça de carregador', tipo: 'roupa', slot: 'pernas', w: 2, h: 2, kg: 1.0, val: 14, frio: 0.18, def: 0.07, cor: '#5f5f54', desc: 'Lona cinza, joelho remendado. Já andou mais que muita caravana.' },
  calcaAzul: { nome: 'Calça de lona azul', tipo: 'roupa', slot: 'pernas', w: 2, h: 2, kg: 1.0, val: 26, frio: 0.2, def: 0.08, cor: '#3c4c66', desc: 'Lona grossa, tingida de azul. Rara por aqui.' },
  sandalias: { nome: 'Sandálias de couro', tipo: 'roupa', slot: 'pes', sola: true, w: 2, h: 1, kg: 0.3, val: 6, frio: 0.02, def: 0.02, cor: '#9a6a3e', desc: 'Leves. Areia quente entra pelos lados.' },
  botasCano: { nome: 'Botas de cano alto', tipo: 'roupa', slot: 'pes', w: 2, h: 2, kg: 1.8, val: 50, frio: 0.15, def: 0.12, cor: '#5c2c1c', desc: 'Couro tingido até o joelho. Bonitas e duras.' },
  // mochilas: grade e quanto peso aguenta
  bolsos: { nome: 'Mochila velha', tipo: 'mochila', slot: 'mochila', w: 2, h: 2, kg: 0.5, val: 1, gw: 6, gh: 4, carga: 14, desc: 'Remendada. Cabe pouca coisa.' },
  mochLona: { nome: 'Mochila de lona', tipo: 'mochila', slot: 'mochila', w: 2, h: 3, kg: 1.0, val: 42, gw: 8, gh: 5, carga: 22, desc: 'Mais espaço e alças largas.' },
  mochCouro: { nome: 'Mochila de couro', tipo: 'mochila', slot: 'mochila', w: 3, h: 3, kg: 1.6, val: 140, gw: 10, gh: 6, carga: 32, desc: 'Grande e firme. Dá para levar uma loja nas costas.' },
  // v66: os itens novos (utensilios.js). gesto: que golpe o corpo faz, quando não é o da classe; tiro: o que sai da mão; qTiro: [armando, soltando]
  // maos: 2 ocupa as duas mãos (o escudo vai para as costas); soEu: o Sarko e os contratados não sabem usar
  funda: { nome: 'Funda', tipo: 'arma', classe: 'arco', tiro: 'pedra', qTiro: ['pancada1', 'pancada2'], soEu: true, w: 1, h: 2, kg: 0.2, val: 8, dano: 0.05, vel: 1, alc: 420, fol: 0.05, eq: 0.12, arco: 0.5,
    desc: 'Uma tira de couro e uma pedra do chão. Mata pouco, mas o barulho cai onde você quiser.' },
  corrente: { nome: 'Corrente quebrada', tipo: 'arma', classe: 'clava', gesto: 'lamina', passa: true, desarma: true, semBloqueio: true, w: 2, h: 2, kg: 2.4, val: 70, dano: 0.15, vel: 0.85, alc: 110, arco: 0.1, fol: 0.14, eq: 0.16,
    desc: 'A que prendia alguém. Dá a volta no bloqueio, e um golpe forte leva a arma da mão do outro. Não serve para se defender.' },
  soqueira: { nome: 'Soqueira', tipo: 'arma', classe: 'clava', gesto: 'lamina', mole: true, poupa: true, discreta: true, w: 1, h: 1, kg: 0.5, val: 45, dano: 0.09, vel: 1.35, alc: 62, arco: 0.4, fol: 0.07, eq: 0.12,
    desc: 'Some dentro da mão. Quem cai acorda depois, com dor de cabeça. Em chapa, só dói no dedo.' },
  furador: { nome: 'Furador de trilho', tipo: 'arma', classe: 'lanca', fura: 0.15, w: 1, h: 3, kg: 0.9, val: 190, dano: 0.15, vel: 1.05, alc: 66, arco: 0.6, fol: 0.1, eq: 0.1,
    desc: 'Prego de dormente, afiado dos quatro lados. Acha a fresta em qualquer armadura.' },
  facasGemeas: { nome: 'Facas gêmeas', tipo: 'arma', classe: 'lamina', gesto: 'gemeas', maos: 2, semBloqueio: true, leve: true, soEu: true, w: 2, h: 2, kg: 0.8, val: 220, dano: 0.09, vel: 1.15, alc: 74, arco: 0.35, fol: 0.09, eq: 0.09,
    desc: 'Uma em cada mão: dois cortes no lugar de um. O corpo fica solto para esquivar, e sem nada para segurar golpe.' },
  arpao: { nome: 'Arpão de cabo', tipo: 'arma', classe: 'lanca', tiro: 'arpao', qTiro: ['estoca1', 'estoca3'], w: 2, h: 5, kg: 3, val: 160, dano: 0.15, vel: 0.85, alc: 150, arco: 0.8, fol: 0.14, eq: 0.16,
    desc: 'De perto, uma lança. O golpe forte arma o braço: solte, e ele vai com o cabo atrás. O que ele fisgar vem até você. Ou leva você junto.' },
  zarabatana: { nome: 'Zarabatana', tipo: 'arma', classe: 'arco', tiro: 'dardo', municao: 'dardo', qTiro: ['arco1', 'arco2'], maos: 2, semBloqueio: true, soEu: true, w: 1, h: 5, kg: 0.5, val: 150, dano: 0.01, vel: 1, alc: 460, fol: 0.03, eq: 0, arco: 0.5,
    desc: 'Um cano de cipó e um sopro. Não faz som nenhum. O sono demora uns instantes a chegar.' },
  dardo: { nome: 'Dardos', tipo: 'municao', w: 1, h: 2, kg: 0.02, val: 4, max: 12, desc: 'Espinho com um chumaço de paina e uma gota verde na ponta. Não encoste na gota.' },
  boleadeira: { nome: 'Boleadeiras', tipo: 'arma', classe: 'arco', tiro: 'boleadeira', qTiro: ['pancada1', 'pancada2'], soEu: true, w: 2, h: 2, kg: 1.1, val: 70, dano: 0, vel: 1, alc: 340, fol: 0.08, eq: 0, arco: 0.5,
    desc: 'Três pedras, três cordas. Abraça as pernas de quem corre. Depois é ir buscar.' },
  escudo: { nome: 'Escudo de escotilha', tipo: 'escudo', w: 3, h: 3, kg: 4.5, val: 120, desc: 'Tampa de escotilha com uma alça de cinto. Vai no braço da segunda arma: o bloqueio pesa menos da metade, e flecha não passa. Correr com ele cansa.' },
  pa: { nome: 'Pá', tipo: 'arma', classe: 'clava', ferramenta: true, w: 1, h: 4, kg: 2.2, val: 38, dano: 0.11, vel: 0.85, alc: 88, arco: 0.25, fol: 0.14, eq: 0.2,
    desc: 'Desenterra o que é dos outros e enterra o que é seu: com ela na mão, agache num chão mole. Cavar faz barulho.' },
  mascara: { nome: 'Máscara de respiro', tipo: 'roupa', slot: 'cabeca', w: 2, h: 2, kg: 0.8, val: 95, frio: 0.08, def: 0.06, sol: 0.1, tapa: true, desc: 'Dois vidros e um filtro de carvão. No ar pesado, você respira inteiro. E ninguém sabe quem é: nem quem gosta, nem quem odeia.' },
  panoAzul: { nome: 'Pano azul', tipo: 'roupa', slot: 'cabeca', w: 2, h: 2, kg: 0.3, val: 80, frio: 0.1, def: 0.04, sol: 0.55, desc: 'Oito voltas, só os olhos de fora. A boca seca mais devagar. É deles: use com respeito.' },
  poncho: { nome: 'Poncho', tipo: 'roupa', slot: 'tronco', forma: 'poncho', w: 2, h: 3, kg: 1, val: 70, frio: 0.35, def: 0.05, cor: '#a4643c', sol: 0.2, desc: 'Lã de cabra com duas listras. Ninguém vê o que você tem embaixo, e a primeira arma demora um instante a sair.' },
  casacoMuda: { nome: 'Casaco de muda', tipo: 'roupa', slot: 'tronco', forma: 'muda', w: 2, h: 3, kg: 1.4, val: 170, frio: 0.2, def: 0.26, defClava: 0.04, cor: '#b6b48a', sol: 0.2, desc: 'Peles trocadas dos Filhos do Sal, costuradas uma na outra. Fio nenhum corta. Pancada passa direto. Eles reparam em quem veste.' },
  roupaCriado: { nome: 'Roupa de criado', tipo: 'roupa', slot: 'tronco', forma: 'criado', w: 2, h: 3, kg: 0.7, val: 140, frio: 0.15, def: 0.03, cor: '#7f8a90', sol: 0.15, desc: 'Cinza, avental branco, bolso para o pano. Na Arca, ninguém olha duas vezes para quem está servindo.' },
  botasFeltro: { nome: 'Botas de feltro', tipo: 'roupa', slot: 'pes', w: 2, h: 2, kg: 0.6, val: 110, frio: 0.15, def: 0.03, cor: '#6a6a72', gasta: 2, sola: true, desc: 'Sola de lã batida. Andar com elas é como andar agachado. Areia quente atravessa.' },
  sandaliaDuna: { nome: 'Sandálias de duna', tipo: 'roupa', slot: 'pes', w: 2, h: 2, kg: 0.5, val: 90, frio: 0.02, def: 0.02, cor: '#4f76b4', gasta: 2, sola: true, desc: 'Largas feito pata. Na duna, quem corre com elas pisa como quem anda. Em chão firme, atrapalham.' },
  armacao: { nome: 'Armação de carga', tipo: 'mochila', slot: 'mochila', w: 3, h: 4, kg: 4, val: 160, gw: 12, gh: 9, carga: 64, desc: 'Madeira, lona e cinto de testa. Leva uma casa. Com ela não se corre nem se rola: o botão de rolar larga tudo no chão, e ela espera ali.' },
  odre: { nome: 'Odre de costas', tipo: 'mochila', slot: 'mochila', w: 2, h: 3, kg: 1.5, val: 130, gw: 3, gh: 2, carga: 22, agua: 12, desc: 'Couro inteiro, costurado e breado. Doze goles, no lugar da mochila. Enche onde o cantil enche.' },
  luneta: { nome: 'Luneta', tipo: 'ferramenta', w: 1, h: 2, kg: 0.7, val: 180, desc: 'Três canos de latão e uma lente riscada. Pare, olhe longe, e o mapa aprende o que você viu.' },
  gazuas: { nome: 'Gazuas', tipo: 'ferramenta', ilegal: true, w: 1, h: 1, kg: 0.1, val: 30, max: 5, desc: 'Ganchinhos de aço num pano enrolado. Abrem cadeado, algema e caixote sem acordar ninguém. Quebram.' },
  cordaGancho: { nome: 'Corda com gancho', tipo: 'ferramenta', w: 2, h: 2, kg: 1.8, val: 75, desc: 'Trinta braças e um gancho de âncora. Só pega onde o muro deixa. Com muito peso nas costas, nem tente.' },
  algemas: { nome: 'Algemas', tipo: 'ferramenta', w: 2, h: 1, kg: 0.6, val: 35, max: 1, desc: 'Ferro das Correntes, com um elo comprido. Fecha em quem está no chão, e a pessoa vem atrás de você. Não afrouxa, e volta para a sua mão.' },
  amarras: { nome: 'Amarras', tipo: 'ferramenta', w: 1, h: 1, kg: 0.3, val: 7, max: 5, desc: 'Corda boa e um nó de carroceiro. Prende as mãos de quem está no chão. Segura o dia; depois cede.' },
  agulhaLinha: { nome: 'Agulha e linha', tipo: 'ferramenta', w: 1, h: 1, kg: 0.1, val: 28, max: 3, desc: 'Fecha o corte que não fecha sozinho. Dói mais que o corte. A marca fica.' },
  chaAcordar: { nome: 'Chá de acordar', tipo: 'ferramenta', w: 1, h: 1, kg: 0.2, val: 12, max: 4, desc: 'Folha torrada, amarga. O sono vai embora por umas horas. Depois volta, e traz mais.' },
  muda: { nome: 'Muda de árvore', tipo: 'material', w: 1, h: 2, kg: 1.5, val: 30, desc: 'Três folhas e um torrão. Bebe um gole seu por dia. Onde não tem árvore, vale o que você pedir.' },
  tintaAzul: { nome: 'Tinta azul', tipo: 'material', w: 1, h: 1, kg: 0.3, val: 45, max: 3, desc: 'Vidro pequeno, azul de doer. A Dona Íris sabe o que fazer com isso. Não caia em cima.' },
  // comida, água, cura, luz
  cantil: { nome: 'Cantil', tipo: 'agua', w: 1, h: 2, kg: 0.6, val: 8, desc: 'Leva quatro goles. Enche no poço e na torneira da cisterna.' },
  pao: { nome: 'Pão', tipo: 'comida', w: 1, h: 1, kg: 0.3, val: 2, max: 5, fome: 0.38, desc: 'Pão duro de farinha de cacto. Mata bem a fome.' },
  carne: { nome: 'Carne seca', tipo: 'comida', w: 1, h: 1, kg: 0.3, val: 3, max: 5, fome: 0.55, sede: 0.08, desc: 'Salgada. Mata muita fome, mas dá um pouco de sede.' },
  carneCrua: { nome: 'Carne crua de calango', tipo: 'comida', cru: true, w: 1, h: 1, kg: 0.25, val: 1, max: 6, fome: 0.12, sede: 0.05, desc: 'Mole e cheirando a areia. Crua, pode virar a barriga. Assada, é outra coisa.' },
  carneBicho: { nome: 'Carne crua', tipo: 'comida', cru: true, w: 1, h: 1, kg: 0.5, val: 2, max: 6, fome: 0.15, sede: 0.05, desc: 'Carne de bicho grande, ainda quente. Crua, pode virar a barriga. Na brasa, vira janta de verdade.' },
  carneBichoAssada: { nome: 'Carne assada', tipo: 'comida', w: 1, h: 1, kg: 0.4, val: 6, max: 6, fome: 0.6, desc: 'Assada na brasa até a gordura estalar. Mata a fome por muito tempo.' },
  couro: { nome: 'Couro de hiena', tipo: 'material', w: 2, h: 2, kg: 1.2, val: 7, max: 4, desc: 'Pelo pintado e duro. A Dona Íris e o Ferreiro Bento compram para fazer roupa e bainha.' },
  placaCouraca: { nome: 'Placa de Couraça', tipo: 'material', w: 2, h: 2, kg: 4.0, val: 45, desc: 'Um pedaço da carapaça da Couraça, com o espinho ainda preso. Vale uma fortuna para quem sabe trabalhar.' },
  carneAssada: { nome: 'Calango assado', tipo: 'comida', w: 1, h: 1, kg: 0.2, val: 4, max: 6, fome: 0.42, desc: 'Assado na brasa, com sal. Mata bem a fome.' },
  tamaras: { nome: 'Tâmaras', tipo: 'comida', w: 1, h: 1, kg: 0.2, val: 1, max: 8, fome: 0.2, sede: -0.08, desc: 'Doces e molhadas.' },
  mapaRabisco: { nome: 'Mapa rabiscado', tipo: 'mapa', w: 2, h: 2, kg: 0.1, val: 30, desc: 'Um pedaço de lona com um lugar marcado a carvão. Leia para ver no seu mapa um lugar distante que você ainda não achou.' },
  mapaGarimpo: { nome: 'Mapa de garimpeiro', tipo: 'mapa', w: 2, h: 2, kg: 0.1, val: 45, desc: 'Cruzes de tinta onde a pedra dá ferro, cobre e sal. Leia para marcar no seu mapa veios distantes que você ainda não viu.' },
  tala: { nome: 'Tala', tipo: 'tala', w: 1, h: 2, kg: 0.4, val: 8, max: 3, desc: 'Duas ripas e um pano. Segura a perna ou o braço machucado: sara bem mais rápido.' },
  trapos: { nome: 'Trapos', tipo: 'cura', w: 1, h: 1, kg: 0.1, val: 2, max: 6, desc: 'Para enfaixar um corte e parar o sangue.' },
  lampiao: { nome: 'Lampião de mão', tipo: 'luz', w: 1, h: 2, kg: 0.8, val: 14, desc: 'Ilumina em volta à noite. Mas quem está no escuro te vê de longe.' },
  // comida do bar A Última Gota
  vinhoArca: { nome: 'Vinho da Arca', tipo: 'comida', w: 1, h: 2, kg: 0.9, val: 38, max: 2, fome: 0.05, sede: -0.45, desc: 'Uva de estufa. Doce, escuro, com o selo da âncora na rolha.' },
  cerveja: { nome: 'Cerveja de cacto', tipo: 'comida', w: 1, h: 1, kg: 0.5, val: 3, max: 4, fome: 0.05, sede: -0.4, desc: 'Amarga e morna. Mata a sede e solta a língua.' },
  moringa: { nome: 'Moringa de água fresca', tipo: 'comida', w: 1, h: 2, kg: 0.9, val: 2, max: 2, fome: 0, sede: -0.7, desc: 'Barro molhado por fora, água fria por dentro.' },
  sopa: { nome: 'Sopa de feijão-do-sal', tipo: 'comida', w: 1, h: 1, kg: 0.5, val: 5, max: 3, fome: 0.65, sede: -0.1, desc: 'Grossa e quente, numa cuia de cabaça. Sustenta o dia inteiro.' },
  espeto: { nome: 'Espetinho de calango', tipo: 'comida', w: 1, h: 2, kg: 0.2, val: 4, max: 5, fome: 0.35, desc: 'Três pedaços na brasa, com sal grosso.' },
  boloTamara: { nome: 'Bolo de tâmara', tipo: 'comida', w: 1, h: 1, kg: 0.2, val: 3, max: 5, fome: 0.3, desc: 'Doce, pesado e um pouco seco. A Tonha jura que é receita da avó.' },
  // v62: o que o Verde dá
  peixe: { nome: 'Peixe', tipo: 'comida', cru: true, w: 2, h: 1, kg: 0.7, val: 5, max: 4, fome: 0.15, sede: -0.05, desc: 'Gordo, frio e ainda zangado. No deserto, metade das pessoas nunca viu um.' },
  peixeAssado: { nome: 'Peixe assado', tipo: 'comida', w: 2, h: 1, kg: 0.5, val: 11, max: 4, fome: 0.55, sede: -0.1, desc: 'A pele estala e a carne solta do osso. Quem nunca comeu faz silêncio.' },
  seivaF: { nome: 'Cabaça de seiva', tipo: 'remedio', forte: true, w: 1, h: 1, kg: 0.3, val: 42, max: 2, desc: 'Grossa, da cor do mel, tampada com cera. Fecha o corte e baixa a febre. Gruda no dente.' },
  mantoF: { nome: 'Manto de folhas', tipo: 'roupa', slot: 'tronco', forma: 'tunica', w: 2, h: 3, kg: 0.9, val: 130, frio: 0.25, def: 0.05, cor: '#5c7e42', sol: 0.35, desc: 'Folha costurada em folha, com nervura de cipó. No meio do mato, some quem veste.' },
  // construção: o começo de montar o próprio canto
  ossoLongo: { nome: 'Osso comprido', tipo: 'material', w: 1, h: 4, kg: 1.6, val: 3, max: 1, desc: 'De bicho grande, seco de sol, da altura de um ombro. Aguenta o peso de uma pessoa.' },
  lenha: { nome: 'Lenha', tipo: 'material', w: 1, h: 2, kg: 0.8, val: 1, max: 8, desc: 'Galho seco e tábua velha. Três montam uma fogueira. Na base, entra na estaca, na tenda, na cerca e em quase tudo.' },
  pederneira: { nome: 'Pederneira', tipo: 'ferramenta', w: 1, h: 1, kg: 0.2, val: 8, desc: 'Pedra e aço para tirar faísca. Com ela e lenha, dá para acender fogueira em qualquer lugar.' },
  // minério: pesa, empilha, e só vale alguma coisa para quem sabe trabalhar o ferro
  ferro: { nome: 'Minério de ferro', tipo: 'minerio', w: 1, h: 1, kg: 2.5, val: 5, max: 8, desc: 'Pedra pesada e cor de ferrugem. O Mestre Ruço usa para refinar armas. Na base, faz a bancada e a gaiola.' },
  cobre: { nome: 'Minério de cobre', tipo: 'minerio', w: 1, h: 1, kg: 2.0, val: 13, max: 8, desc: 'Pedra verde com pontos alaranjados. Raro. Faz uma arma boa virar rara.' },
  // v56: as riquezas das terras novas. Valem mais longe de onde saem.
  salRosa: { nome: 'Sal rosa', tipo: 'minerio', w: 1, h: 1, kg: 1.4, val: 16, max: 6, desc: 'Sal do fundo da planície, cor de rosa. Mesa de rico não aceita outro.' },
  enxofre: { nome: 'Enxofre', tipo: 'minerio', w: 1, h: 1, kg: 1.2, val: 22, max: 6, ilegal: true, desc: 'Pedra amarela que fede a ovo. Vira pólvora, e por isso só a Ferrugem pode ter.' },
  passe: { nome: 'Passe da Arca', tipo: 'missao', w: 1, h: 1, kg: 0.05, val: 0, desc: 'Papel grosso, selo dourado em relevo. O nome está escrito errado, mas é o seu.' },
  passeF: { nome: 'Passe com selo do Zinco', tipo: 'missao', w: 1, h: 1, kg: 0.05, val: 0, desc: 'Quase perfeito. O nome é de alguém que nunca nasceu. A tinta ainda cheira.' },
  perfume: { nome: 'Vidro de perfume', tipo: 'material', w: 1, h: 1, kg: 0.2, val: 64, max: 3, desc: 'Cheira a flor que não existe mais. É mercadoria: no Ponto Final pagam mais.' },
  aco: { nome: 'Barra de aço', tipo: 'minerio', w: 1, h: 2, kg: 3.2, val: 22, max: 4, desc: 'Ferro que apanhou na hora certa. Leve à Forja dos Trilhos: com aço e cunhas, a sua arma melhora.' },
  bronze: { nome: 'Bronze de navio', tipo: 'minerio', w: 1, h: 1, kg: 2.4, val: 20, max: 6, desc: 'Lasca de hélice, verde do mar que não existe mais. Numa ponta há marca de serra. É mercadoria: o Forte paga mais.' },
  vidroRaio: { nome: 'Vidro de raio', tipo: 'minerio', w: 1, h: 2, kg: 0.8, val: 42, max: 3, desc: 'Onde o raio cai na areia, a areia vira isto. Os Filhos do Sal dizem que guarda a sede. É mercadoria: a Arca paga mais.' },
  // ---------- 29/12/2026: a carreira solo ----------
  denteGrande: { nome: 'Dente de bicho grande', tipo: 'material', w: 1, h: 1, kg: 0.6, val: 90, max: 3, desc: 'Do tamanho de uma mão. O Bento sabe prender um destes numa arma.' },
  crinaAvo: { nome: 'Crina da Avó', tipo: 'material', w: 2, h: 2, kg: 1.6, val: 260, unico: true, desc: 'Branca, e mais áspera que corda. As outras hienas não chegam perto do cheiro.' },
  peleNevoa: { nome: 'Pele da Olho-de-Névoa', tipo: 'material', w: 2, h: 2, kg: 2.2, val: 300, unico: true, desc: 'Preta, com as manchas ainda mais pretas. Só dá para vê-las com a luz de lado.' },
  presaCinzento: { nome: 'Presa do Cinzento', tipo: 'material', w: 1, h: 3, kg: 2.8, val: 280, unico: true, desc: 'Rachada de calor. Dias depois, ainda está morna.' },
  aventalForja: { nome: 'Avental do Bigorna', tipo: 'roupa', slot: 'tronco', w: 2, h: 3, kg: 5.5, val: 420, lendaR: true, forma: 'aventalForja', def: 0.3, frio: 0.12, sol: 0.2, cor: '#7a4a2c', desc: 'Couro grosso, com trinta anos de fagulha. Quem veste não sai do lugar com pancada.' },
  mantoLuas: { nome: 'Manto da Ilda', tipo: 'roupa', slot: 'tronco', w: 2, h: 3, kg: 1.6, val: 420, lendaR: true, forma: 'mantoLuas', def: 0.08, frio: 0.4, sol: 0.3, cor: '#2f4272', desc: 'Azul da hora em que não se vê mais o azul. De noite, só quem está muito perto repara em você.' },
  couroVelho: { nome: 'Couro da Avó', tipo: 'roupa', slot: 'tronco', w: 2, h: 3, kg: 4, val: 420, lendaR: true, forma: 'couroVelho', def: 0.2, frio: 0.42, sol: 0.25, cor: '#7d6a52', desc: 'Pelo branco nos ombros. Os outros bichos sentem de quem era, e não começam a briga.' },
  perneira: { nome: 'Perneiras do Caçador', tipo: 'roupa', slot: 'pernas', w: 2, h: 2, kg: 1.4, val: 380, lendaR: true, forma: 'perneira', def: 0.16, frio: 0.15, sol: 0.2, cor: '#86503a', desc: 'Casco em gomos, com ganchos de osso. Eram de um dos que foram atrás da onça. A perna machucada quase não atrasa o passo.' },
  botasVento: { nome: 'Botas do Mensageiro', tipo: 'roupa', slot: 'pes', w: 2, h: 2, kg: 0.5, val: 380, lendaR: true, def: 0.04, frio: 0.08, cor: '#4a6a8a', desc: 'Mais leves que o pé. Correr na estrada, longe de briga, quase não cansa.' },
  chapeuSal: { nome: 'Chapéu do Andarilho', tipo: 'roupa', slot: 'cabeca', w: 2, h: 2, kg: 0.4, val: 380, lendaR: true, def: 0.03, sol: 0.75, desc: 'Palha trançada com sal. A cabeça fica fresca, e de dia a boca demora muito mais para secar.' },
  ferroCeu: { nome: 'Ferro do céu', tipo: 'minerio', w: 1, h: 1, kg: 4, val: 85, max: 3, desc: 'Preto, pesado e frio até ao meio-dia. Caiu de cima. Um bom ferreiro sonha com isto.' },
  pluma: { nome: 'Pluma', tipo: 'material', w: 1, h: 1, kg: 0.05, val: 12, max: 12, desc: 'Comprida e inteira. Na cidade, põem no chapéu; no deserto, serve para calar a flecha.' },
  madreperola: { nome: 'Madrepérola', tipo: 'material', w: 1, h: 1, kg: 0.2, val: 15, max: 6, desc: 'O avesso da concha, com todas as cores do dia dentro. Veio de um mar que ninguém viu. É mercadoria: a Arca paga mais.' },
  madeira: { nome: 'Madeira do Verde', tipo: 'material', w: 1, h: 3, kg: 4, val: 20, max: 2, desc: 'Tábua verde, pesada de água. Na base, faz baú, bancada, portão e casa. Longe do Verde, vende bem.' },
  remedio: { nome: 'Casca-amarga', tipo: 'remedio', w: 1, h: 1, kg: 0.1, val: 19, max: 4, desc: 'Casca de uma moita do Verde. Mastigada e posta no machucado, fecha o corte e faz o osso doer menos.' },
  ovoMae: { nome: 'Ovo da Mãe-dos-Cânions', tipo: 'material', w: 2, h: 2, kg: 5, val: 140, desc: 'Do tamanho de uma cabeça, morno, com casca de couro. Tem quem pague uma fortuna. Tem quem venha buscar.' },
  sal: { nome: 'Bloco de sal', tipo: 'minerio', w: 1, h: 1, kg: 1.5, val: 4, max: 10, desc: 'Sal da salina, cortado em bloco. A Zuleica e a Dona Celeste compram. Na base, faz a salga e o curtume.' },
  cunha: { nome: 'Cunhas', tipo: 'dinheiro', w: 1, h: 1, kg: 0.002, val: 1, max: 500, desc: 'Cobre batido, com um furo no meio. Pesam quase nada e guardam-se até no baú. Nas mais velhas, alguém raspou o rosto do rei com um prego.' },
  // v63: a base (base.js)
  legume: { nome: 'Legumes da horta', tipo: 'comida', w: 1, h: 1, kg: 0.3, val: 3, max: 6, fome: 0.35, sede: -0.06, desc: 'Pimentão miúdo, doce e cheio de água. Nasceu onde não nascia nada.' },
  couroBom: { nome: 'Couro curtido', tipo: 'material', w: 2, h: 1, kg: 1, val: 24, max: 4, desc: 'Macio, enrolado, cheirando a sal e casca. Quem faz roupa paga bem.' },
  martelo: { nome: 'Martelo', tipo: 'ferramenta', w: 1, h: 2, kg: 1.6, val: 24, desc: 'Cabo gasto por outra mão. Com duas lenhas e um trapo vira uma estaca fincada na areia, e o chão em volta passa a ser de alguém.' },
  lona: { nome: 'Lona', tipo: 'material', w: 2, h: 2, kg: 1.5, val: 14, max: 2, desc: 'Pano grosso encerado. Material de base: duas fazem uma tenda, uma cobre a banca ou a torre de vigia. Precisa de martelo e estaca.' },
  pedra: { nome: 'Pedra', tipo: 'material', w: 1, h: 1, kg: 1.8, val: 2, max: 6, desc: 'O deserto dá de graça; quem cobra são as costas. Na base, faz a fogueira de pedra, o muro, o forno, o poço e a casa.' },
  barro: { nome: 'Barro', tipo: 'material', w: 1, h: 1, kg: 1.5, val: 2, max: 6, desc: 'Barro de liga boa. Só tem onde a água passa por baixo. Na base, faz parede, muro, forno, horta e talha.' },
  chapa: { nome: 'Chapa de navio', tipo: 'material', w: 2, h: 2, kg: 3, val: 18, max: 2, desc: 'Um pedaço de casco com os rebites no lugar. Na base, reforça o portão, a bancada e a gaiola.' },
  sucata: { nome: 'Sucata', tipo: 'material', w: 1, h: 1, kg: 0.4, val: 2, max: 20, desc: 'Ferro velho, lata e parafuso. Vale pouco, mas toda loja compra. Serve para o Mestre Ruço refinar arma e, na base, para o baú e a bancada.' },
  ferramentas: { nome: 'Caixa de ferramentas', tipo: 'missao', w: 2, h: 2, kg: 3, val: 0, desc: 'A caixa vermelha da Zuleica. Pesa.' },
  engrenagem: { nome: 'Engrenagem boa', tipo: 'missao', w: 1, h: 1, kg: 0.5, val: 0, desc: 'Inteira, sem dente quebrado. A Dona Celeste precisa de uma.' },
  arame: { nome: 'Pedaço de arame', tipo: 'material', w: 1, h: 1, kg: 0.05, val: 0, desc: 'Torto e enferrujado. Já abriu alguma coisa um dia.' },
  chaveEstacao: { nome: 'Chave da estação', tipo: 'missao', w: 1, h: 1, kg: 0.2, val: 0, desc: 'Chave de latão com a âncora do Reino gravada. Estava no bolso de um chefe de estação, morto no oásis.' },
  meiaAncora: { nome: 'Meia âncora de bronze', tipo: 'missao', w: 1, h: 2, kg: 1.2, val: 0, desc: 'Metade do selo real de Sefar. Pesa mais do que parece. No verso, letras cortadas ao meio pelo próprio bronze: "...AS DEZ". O Senhor da Ferrugem tem a outra metade, e daria muito por esta.' },
  prova: { nome: 'Prova de procurado', tipo: 'missao', w: 1, h: 1, kg: 0.1, val: 0, max: 4, desc: 'O lenço de um procurado do Quadro do Ponto Final. O guarda do portal paga por ela.' },
};
// ---------- raridade e efeitos (como no Ilhéu) ----------
// rar: 0 comum, 1 incomum (+10% de dano), 2 rara (+20% e um efeito), 3 lendária (+35%, efeito e nome próprio)
export const RARIDADE = [
  { nome: 'Comum', cor: '#a09a8c', mul: 1, val: 1 },
  { nome: 'Incomum', cor: '#78b45e', mul: 1.1, val: 1.6 },
  { nome: 'Rara', cor: '#5a96d6', mul: 1.2, val: 2.6 },
  { nome: 'Lendária', cor: '#e8a83a', mul: 1.35, val: 5 },
];
// efeitos: o que o golpe faz além do dano (chefes recebem metade e não congelam)
export const EFEITOS = {
  sangue: { nome: 'Sangria', de: 'sangrento', cor: '#c8382c', desc: 'Abre cortes fundos: o alvo sangra muito mais.' },
  veneno: { nome: 'Veneno', de: 'envenenado', cor: '#86c23c', desc: 'O alvo perde vida aos poucos por um tempo.' },
  fogo: { nome: 'Fogo', de: 'em brasa', cor: '#f08a2a', desc: 'Queima: tira vida enquanto o fogo dura.' },
  gelo: { nome: 'Gelo', de: 'gelado', cor: '#9ad6f2', desc: 'Deixa o alvo lento por um tempo.' },
  raio: { nome: 'Raio', de: 'de raio', cor: '#f4e45a', desc: 'Às vezes trava o alvo por um instante e tira o equilíbrio.' },
  // 02/01/2027: só pelos banhos de forja (tempera.js), nunca no sorteio
  furia: { nome: 'Fúria da Mãe', de: 'da Mãe', cor: '#e0603c', banho: true, desc: 'Quanto mais ferido você está, mais forte ela bate.' },
  mare: { nome: 'Maré', de: 'da maré', cor: '#9ae0d0', banho: true, desc: 'Acertar devolve um pouco do fôlego.' },
  canto: { nome: 'Canto', de: 'que canta', cor: '#f0c468', banho: true, desc: 'O golpe forte que acerta deixa tonto quem está em volta.' },
  voo: { nome: 'Silêncio do voo', de: 'calada', cor: '#e8dcec', banho: true, desc: 'Quem leva sem ter te visto não sabe de onde veio, e demora a chamar os outros.' },
};
export const EFS_SORTE = Object.keys(EFEITOS).filter(k => !EFEITOS[k].banho);
export const LENDARIAS = {
  brasaViva: { base: 'maca', nome: 'Brasa Viva', ef: 'fogo', desc: 'A maça do Brasa, com carvão aceso preso nos cravos. Ainda está quente.' },
  elo: { base: 'porrete', nome: 'Elo Partido', ef: 'raio', desc: 'O porrete do Capataz, enrolado na corrente que ele usava nos presos. Cada pancada dá um tranco que trava o corpo.' },
  // as três do ferro do céu, que só o Bento sabe bater
  meiaNoite: { base: 'sabre', nome: 'Meia-Noite', ef: 'gelo', forja: 3, cunhas: 240, desc: 'Sabre de ferro do céu. O Bento jura que ele nunca esquentou, nem dentro da forja.' },
  queda: { base: 'espada', nome: 'Queda', ef: 'raio', forja: 3, cunhas: 240, desc: 'Espada de ferro do céu, preta de ponta a ponta. Quando acerta, estala como o dia em que caiu.' },
  cisco: { base: 'faca', nome: 'Cisco', ef: 'sangue', forja: 2, cunhas: 160, desc: 'Faca feita do resto do ferro do céu. Tão fina que o corte só dói depois.' },
  bico: { base: 'picareta', nome: 'Bico', ajuste: { dano: 0.17, fura: 0.12, vel: 1.0, eq: 0.16, fol: 0.12 }, desc: 'Picareta curta, de um ferro que ninguém da vila reconhece. Fura chapa como quem fura queijo, e ainda cava.' },
  seteCortes: { base: 'sabre', nome: 'Sete Cortes', ef: 'sangue', ajuste: { vel: 1.28, fol: 0.1, dano: 0.15 }, desc: 'Um risco no punho para cada um que caiu. São sete, e sobra espaço.' },
  silencio: { base: 'lanca', nome: 'Silêncio', ajuste: { alc: 172, eq: 0.3, vel: 0.95 }, desc: 'A lança do irmão que não fala. A ponta chega antes do som.' },
  presa: { base: 'lanca', nome: 'Presa da Ossada', ef: 'veneno', desc: 'Um dente da ossada amarrado numa haste. O veneno do bicho de antes nunca secou.' },
};
export const novaLendaria = k => novoItem(LENDARIAS[k].base, 1, { rar: 3, ef: LENDARIAS[k].ef, lend: k });
// sorteio de raridade: sorte 0 (comum), 1 (bandido), 2 (chefe ou baú escondido)
export function sorteia(id, sorte = 1) {
  const d = ITENS[id];
  if (d.tipo !== 'arma' || d.classe === 'arco' && sorte < 2) return novoItem(id);
  const r = Math.random(), rar = r < [0, 0.04, 0.14][sorte] ? 2 : r < [0, 0.22, 0.6][sorte] ? 1 : 0;
  const efs = EFS_SORTE;
  return novoItem(id, 1, rar >= 2 ? { rar, ef: efs[Math.random() * efs.length | 0] } : rar ? { rar } : {});
}
export function nomeIt(it) {
  if (!it) return '';
  if (it.lend) return LENDARIAS[it.lend].nome;
  const n = ITENS[it.id].nome + (ehSeca(it) ? ' seca' : it.cor ? ' (azul)' : '');
  return it.ef ? n + ' ' + EFEITOS[it.ef].de : n;
}
export const corIt = it => RARIDADE[(it && (it.rar || ITENS[it.id].lendaR && 3)) || 0].cor;
export const descIt = it => (it.lend ? LENDARIAS[it.lend].desc : ITENS[it.id].desc) + (ehSeca(it) ? ' Secou. Não vale mais nada.' : it.sede ? ' As folhas murcharam: ela precisa de água hoje.' : '') + (it.ef ? ' ' + EFEITOS[it.ef].desc : '');
export const ehSeca = it => (it.sede || 0) >= 2;   // a muda de árvore que ficou dois dias sem água
export const precoIt = it => (ehSeca(it) ? 0 : Math.ceil(ITENS[it.id].val * RARIDADE[it.rar || 0].val));
// v57: a loja paga a metade pelo que se cata e cava, e um terço pelo resto. O que já foi usado (arma, roupa, mochila) vale menos ainda: ela tem de lavar, afiar e achar comprador.
const USADO = new Set(['arma', 'roupa', 'mochila']);
export const parteDaLoja = id => ITENS[id].revenda || (USADO.has(ITENS[id].tipo) ? 0.2 : ['material', 'minerio', 'contrabando'].includes(ITENS[id].tipo) ? 0.5 : 0.34);
export const precoVendaIt = it => ehSeca(it) ? 0 : Math.max(ITENS[it.id].val > 0 ? 1 : 0, Math.floor(precoIt(it) * parteDaLoja(it.id) * (1 - 0.5 * (it.gasto || 0))));
// v44: o fio da arma em palavras (gasto vai de 0, nova, a 1, cega)
export const fioDe = it => { const g = it.gasto || 0; return g < 0.15 ? 'afiada' : g < 0.4 ? 'com fio bom' : g < 0.75 ? 'com o fio gasto' : 'cega'; };
// para o save: item comum vira só o nome; com raridade, vira um objeto
export const serIt = it => (it.rar || it.ef || it.lend || it.gasto || it.cor || it.sede || it.agua || it.de || it.enc ? { id: it.id, rar: it.rar || 0, ef: it.ef || null, lend: it.lend || null, ...(it.gasto ? { g: Math.round(it.gasto * 1000) / 1000 } : {}), ...(it.cor ? { c: it.cor } : {}), ...(it.sede ? { s: it.sede } : {}), ...(it.agua ? { a: it.agua } : {}), ...(it.de ? { m: it.de } : {}), ...(it.enc ? { e: it.enc.slice() } : {}) } : it.id);
const existe = x => { const id = typeof x === 'string' ? x : x && x.id; return ITENS[id] ? x : 'sucata'; };   // coisa que o jogo não conhece vira sucata, em vez de quebrar tudo
export const desIt = y => desIt1(existe(y));
const desIt1 = x => (typeof x === 'string' ? novoItem(x) : novoItem(x.id, 1, { rar: x.rar || 0, ...(x.ef && EFEITOS[x.ef] ? { ef: x.ef } : {}), ...(x.lend && LENDARIAS[x.lend] ? { lend: x.lend } : {}), ...(x.g ? { gasto: x.g } : {}), ...(x.c ? { cor: x.c } : {}), ...(x.s ? { sede: x.s } : {}), ...(x.a ? { agua: x.a } : {}), ...(x.m ? { de: x.m } : {}), ...(x.e ? { enc: x.e.slice() } : {}) }));

export const SLOTS = ['arma1', 'arma2', 'cabeca', 'tronco', 'pernas', 'pes', 'mochila'];
export const SLOT_NOME = { arma1: 'Mão', arma2: 'Segunda arma', cabeca: 'Cabeça', tronco: 'Tronco', pernas: 'Pernas', pes: 'Pés', mochila: 'Mochila' };

// lojas: o que cada um vende (o preço é o val do item; vender rende um terço, ou um quinto se é coisa usada)
export const LOJAS = {
  zuleica: { nome: 'Ônibus do Posto 7', vende: ['pao', 'trapos', 'cantil', 'lampiao', 'flecha', 'lenco', 'jaqueta', 'mochLona', 'faca', 'mapaRabisco'] },
  celeste: { nome: 'Barraca da Cisterna', vende: ['tamaras', 'pao', 'carne', 'trapos', 'tala', 'chapeu', 'chaAcordar'] },
  tonha: { nome: 'Bar A Última Gota', vende: ['cerveja', 'moringa', 'sopa', 'espeto', 'boloTamara', 'pao', 'carne', 'tamaras'] },
  bento: { nome: 'Forja do Bento', vende: ['faca', 'espada', 'sabre', 'lanca', 'porrete', 'maca', 'arco', 'flecha', 'flechaFerro', 'capacete', 'funda'], especial: true },
  lauro: { nome: 'Utilidades do Seu Lauro', vende: ['lenha', 'pederneira', 'picareta', 'cantil', 'trapos', 'tala', 'lampiao', 'flecha', 'mochLona', 'mochCouro', 'mapaGarimpo', 'mapaRabisco', 'martelo', 'lona', 'pedra', 'barro', 'pa', 'amarras', 'barril', 'tendaLevar'] },
  iris: { nome: 'Panos da Dona Íris', vende: ['tunica', 'bata', 'manto', 'sobretudo', 'brigantina', 'jaqueta', 'colete', 'calca', 'bombacha', 'calcaAzul', 'grevas', 'sandalias', 'botas', 'botasCano', 'lenco', 'chapeu', 'turbante', 'capuz', 'oculos', 'agulhaLinha'] },
  lua: { nome: 'Mesa da Lua', vende: ['faca', 'sabre', 'flecha', 'trapos', 'tala', 'lenco', 'jaqueta', 'pederneira', 'erva', 'polvora', 'gazuas', 'facasGemeas', 'algemas', 'amarras', 'cintoFacas', 'facaArr', 'flechaFogo'], ilegal: true },
  joana: { nome: 'Despensa da Velha Joana', vende: ['tamaras', 'pao', 'moringa', 'sopa', 'trapos', 'tala', 'lenha', 'flecha', 'lenco'] },
  guilda: { nome: 'Armazém da Guilda', vende: ['forragem', 'oleo', 'kitReparo', 'cantil', 'trapos', 'tala', 'pao', 'carne', 'lampiao', 'mochLona', 'mochCouro', 'mapaRabisco', 'martelo', 'lona', 'madeira', 'pedra', 'barro', 'armacao', 'amarras', 'barril', 'tendaLevar'] },
  fendas: { nome: 'Sal do Tesh', vende: ['sal', 'oculos', 'turbante', 'lenco', 'tunica', 'moringa', 'tamaras', 'erva', 'picareta', 'lampiao', 'tala', 'casacoMuda', 'arcoEspinha', 'flecha', 'carneSol', 'barroBranco', 'martelo', 'barril', 'forragem', 'tendaLevar'] },
  jandira: { nome: 'Trocas da Jandira', vende: ['tunica', 'manto', 'chapeu', 'sandalias', 'moringa', 'carne', 'erva', 'tala', 'lenha', 'lampiao', 'picareta', 'cobre', 'poncho', 'cordaGancho', 'cintoFacas', 'facaArr', 'arcoChifre', 'flecha', 'queijo', 'breu', 'martelo', 'barril', 'forragem', 'tendaLevar'] },
  firma: { nome: 'O balcão da Nhá Firma', vende: ['cerveja', 'sopa', 'espeto', 'pao', 'queijo', 'carne', 'moringa', 'tamaras', 'trapos'] },
  zinco: { nome: 'O que caiu do muro', vende: ['pao', 'boloTamara', 'cantil', 'sobretudo', 'botasCano', 'oculos', 'faca', 'sabre', 'erva', 'polvora', 'ferroArca', 'soqueira', 'roupaCriado', 'gazuas', 'besta', 'flecha', 'facaArr'], ilegal: true },
  perolino: { nome: 'Galeria do Perolino', vende: ['trajeSeda', 'veuB', 'perfume', 'vinhoArca', 'bata', 'sobretudo', 'botasCano', 'oculos', 'boloTamara', 'botasFeltro'] },
  alva: { nome: 'Armário da Doutora Alva', vende: ['remedio', 'tala', 'trapos', 'erva', 'agulhaLinha'] },
  marola: { nome: 'Desmanche da Marola', vende: ['bronze', 'sucata', 'madeira', 'chapa', 'ferroArca', 'picareta', 'lampiao', 'lenha', 'oleo', 'cantil', 'lanca', 'escudo', 'arpao', 'arcoMastro', 'flecha', 'luneta', 'conserva', 'graxa', 'martelo', 'barril', 'forragem', 'tendaLevar'] },
  quartel: { nome: 'Intendência do Forte', vende: ['pao', 'carne', 'trapos', 'tala', 'cantil', 'lampiao', 'flecha', 'flechaFerro', 'flechaFogo', 'picareta', 'botas', 'grevas', 'placas', 'mochCouro', 'algemas', 'amarras', 'forragem', 'tendaLevar', 'barril', 'martelo'] },
  tenaz: { nome: 'Forja dos Trilhos', vende: ['espada', 'sabre', 'lanca', 'maca', 'faca', 'picareta', 'flecha', 'flechaFerro', 'besta', 'arcoMola', 'grevas', 'placas', 'capacete', 'furador'], especial: true },
  nilza: { nome: 'O que a cinza dá', vende: ['pao', 'sopa', 'moringa', 'remedio', 'trapos', 'lenco', 'capuz', 'mascara', 'paoBrasa', 'pastilha'] },
  parafuso: { nome: 'Peças do Parafuso', vende: ['oleo', 'kitReparo', 'bracoCasco', 'pernaCasco', 'chapaCasco', 'sucata', 'lampiao', 'pederneira', 'oculos', 'martelo', 'barril'], ilegal: true },
  seiva: { nome: 'O que a Folha reparte', vende: ['remedio', 'seivaF', 'erva', 'tamaras', 'peixeAssado', 'flecha', 'arco', 'arcoLongo', 'arcoCipo', 'tala', 'mantoF', 'zarabatana', 'dardo', 'pastaFolha', 'frutaLume'] },
  remanso: { nome: 'Peixe do Seu Remanso', vende: ['peixe', 'peixeAssado', 'moringa', 'lanca', 'lenha', 'cantil', 'frutaLume', 'pastaFolha', 'tendaLevar', 'barril'] },
  zaira: { nome: 'O pano da Velha Zaíra', vende: ['moringa', 'cantil', 'tamaras', 'turbante', 'tunica', 'manto', 'lenco', 'oculos', 'erva', 'lona', 'boleadeira', 'arcoOsso', 'flecha', 'flechaFogo', 'panoAzul', 'sandaliaDuna', 'tintaAzul', 'tendaLevar', 'doceSal', 'kohl', 'martelo', 'barril', 'forragem'] },
  serra: { nome: 'Serraria da Dona Serra', vende: ['madeira', 'lenha', 'tala', 'picareta', 'pao', 'carne', 'oleo', 'martelo', 'forragem', 'barril'] },
  mosteiro: { nome: 'A caixa das esmolas', vende: ['caldoVigilia', 'velaVigilia', 'arcoRaio', 'flecha', 'chaAcordar', 'manto', 'capuz', 'trapos', 'tala', 'lampiao', 'moringa', 'martelo', 'barril', 'forragem', 'tendaLevar'] },
  ferrugem: { nome: 'Armaria da Ferrugem', vende: ['picareta', 'espada', 'sabre', 'lanca', 'maca', 'arco', 'besta', 'flecha', 'flechaFerro', 'colete', 'placas', 'calca', 'grevas', 'botas', 'capacete', 'mochCouro', 'polvora', 'ferroArca', 'mapaGarimpo', 'algemas', 'amarras'], especial: true, ilegal: true },
};
// v53: cada lugar dá valor a uma coisa. 1 é o preço de sempre; menos de 1, aqui sobra; mais de 1, aqui falta.
// Vale para comprar e para vender. As quatro lojas do Ponto Final dividem o mesmo mercado.
export const LUGAR_DA_LOJA = { bento: 'pontofinal', lauro: 'pontofinal', iris: 'pontofinal', tonha: 'pontofinal', zuleica: 'posto', celeste: 'cisterna', joana: 'vila', guilda: 'guilda', ferrugem: 'ferrugem', fendas: 'fendas', jandira: 'vilapedra', firma: 'vilapedra', mosteiro: 'mosteiro', zinco: 'debaixo', quartel: 'forte', tenaz: 'forja', nilza: 'queimada', parafuso: 'ferrovelho', perolino: 'arca', alva: 'arca', marola: 'porto', seiva: 'trepadeira', remanso: 'lago', serra: 'serraria', zaira: 'povo' };
export const PRECO_LUGAR = {
  mosteiro: { madeira: 1.8, lenha: 1.8, sal: 1.5, carne: 1.6, pao: 1.6, remedio: 1.5, erva: 1.3, moringa: 0.8 },
  trepadeira: { sal: 2.6, salRosa: 1.8, faca: 1.5, trapos: 1.5, oleo: 0.6, madeira: 0.2, remedio: 0.6, erva: 0.6, seivaF: 0.8, tamaras: 1.3, cobre: 1.4, moringa: 0.5 },
  povo: { moringa: 6, cantil: 2.2, ferroCeu: 1.7, tamaras: 1.8, lona: 1.4, madeira: 2, lenha: 2, bronze: 1.3, sal: 1.5, sucata: 0.3, carne: 1.5, pao: 1.6, turbante: 0.8, tunica: 0.9, oculos: 0.8 },   // v64: água custa o que pesa nas costas
  lago: { sal: 2.2, peixe: 0.8, peixeAssado: 0.8, moringa: 0.4, cantil: 1.2, pao: 1.8, carne: 1.4, trapos: 1.3, remedio: 0.9, madeira: 0.7 },
  serraria: { madeira: 1.1, lenha: 0.6, oleo: 1.5, picareta: 1.3, pao: 1.6, carne: 1.6, cerveja: 2, remedio: 1.1, sal: 1.8, couro: 1.2 },
  arca: { salRosa: 2.1, pluma: 2.1, madreperola: 1.9, vidroRaio: 1.9, ovoMae: 1.7, ferroCeu: 1.6, couro: 1.4, remedio: 0.8, sucata: 0.4, trapos: 0.5, carne: 0.8, moringa: 0.6, muda: 8, tintaAzul: 2.2 },
  porto: { bronze: 1.6, sucata: 1.5, ferro: 1.3, cobre: 1.4, madreperola: 0.8, oleo: 1.2, carne: 1.4, pao: 1.4, moringa: 1.6, perfume: 0.6 },
  forte: { algemas: 0.9, ferro: 1.8, aco: 1.7, bronze: 1.9, enxofre: 1.9, cobre: 1.3, madeira: 1.6, remedio: 1.7, carne: 1.3, pao: 1.3, couro: 1.5, chapaCasco: 1.5 },
  forja: { ferro: 1.3, aco: 0.8, bronze: 1.4, sucata: 1.5, madeira: 1.7, espada: 0.85, lanca: 0.85, maca: 0.85, couro: 1.3 },
  queimada: { sal: 1.6, madeira: 1.5, moringa: 0.8, remedio: 0.9, tamaras: 1.7, carne: 1.4, trapos: 1.3 },
  ferrovelho: { sucata: 0.8, chapaCasco: 1.3, bracoCasco: 0.85, pernaCasco: 0.85, oleo: 0.8, cobre: 1.4, vidroRaio: 1.5, ferro: 1.2 },
  pontofinal: { perfume: 1.4, vinhoArca: 1.5, salRosa: 1.8, pluma: 1.7, ovoMae: 1.2, ferroCeu: 1.5, vidroRaio: 1.3, madeira: 1.7, remedio: 1.6, madreperola: 1.4, sal: 2, cobre: 1.4, couro: 1.4, moringa: 1.3, tintaAzul: 2.2 },
  posto: { madeira: 1.6, remedio: 1.6, sal: 1.4, sucata: 1.4, lenha: 1.4 },
  cisterna: { madeira: 1.6, remedio: 1.8, moringa: 0.5, sal: 1.5, lenha: 1.5 },
  vila: { madeira: 1.5, remedio: 1.8, sal: 1.6, pao: 1.4, carne: 1.4, lenha: 0.8 },
  guilda: { madeira: 1.8, remedio: 1.4, madreperola: 1.2, ovoMae: 1.6, bronze: 1.3, vidroRaio: 1.2, oleo: 0.7, cobre: 1.4, chapaCasco: 1.4 },
  vilapedra: { madeira: 1.7, remedio: 1.7, cobre: 0.6, moringa: 1.6, sal: 1.7, pao: 1.6, oleo: 1.3, couro: 0.7, tamaras: 1.4 },
  debaixo: { madreperola: 0.7, remedio: 1.7, madeira: 1.4, salRosa: 1.6, pluma: 1.5, ovoMae: 1.4, enxofre: 1.5, moringa: 1.8, carne: 1.7, sucata: 1.3, cobre: 1.3, vidroRaio: 1.2 },
  ferrugem: { madreperola: 1.5, madeira: 1.5, remedio: 1.6, enxofre: 1.8, bronze: 1.7, ferro: 0.6, cobre: 0.7, pao: 1.5, carne: 1.5, oleo: 1.4, sucata: 0.8 },
  fendas: { madreperola: 1.8, madeira: 1.9, remedio: 1.7, salRosa: 0.6, bronze: 1.4, sal: 0.5, erva: 0.7, lenha: 3, pao: 1.8, carne: 1.8, carneBichoAssada: 1.5, carneAssada: 1.5, moringa: 1.8, cantil: 1.8, ferro: 1.8, couro: 1.6, trapos: 1.5, muda: 8 },
};
// o que só um bioma faz vale mais fora dele (quem vende é só a loja de lá); o básico de viagem custa mais longe do começo
export const BIOMA_DE = { vilapedra: 'canions', trepadeira: 'verde', lago: 'verde', serraria: 'verde', arca: 'baia', porto: 'baia', debaixo: 'baia', forte: 'cinzas', forja: 'cinzas', queimada: 'cinzas', ferrovelho: 'cinzas', povo: 'dunas', fendas: 'sal', mosteiro: 'tempestade' };
const BASICO = ['martelo', 'barril', 'forragem', 'tendaLevar'];
// nunca falta por sorteio: o que é do bioma, e o básico nas lojas longe do começo
export const sempreTem = (loja, id) => { const b = BIOMA_DE[LUGAR_DA_LOJA[loja]]; return !!b && (ITENS[id].bioma === b || BASICO.includes(id)); };
export const fatorDe = (loja, id) => {
  const lug = LUGAR_DA_LOJA[loja], b = BIOMA_DE[lug], f = (PRECO_LUGAR[lug] || {})[id];
  return f || (ITENS[id].bioma ? (ITENS[id].bioma === b ? 1 : 3.6) : b && BASICO.includes(id) ? 1.5 : 1);
};
export const preco = id => Math.ceil(ITENS[id].val * (ITENS[id].max ? 1 : 1));
export const precoVenda = id => Math.max(ITENS[id].val > 0 ? 1 : 0, Math.floor(ITENS[id].val * parteDaLoja(id)));

// ---------- grade ----------
let proxId = 1;
export const novoItem = (id, q = 1, extra = {}) => ({ uid: proxId++, id, q, gira: false, ...extra });
export const tam = it => { const d = ITENS[it.id]; return it.gira ? [d.h, d.w] : [d.w, d.h]; };
export const novaGrade = (gw, gh) => ({ gw, gh, l: [] });   // l: [{it, x, y}]
export function noLugar(gr, x, y) { return gr.l.find(e => { const [w, h] = tam(e.it); return x >= e.x && x < e.x + w && y >= e.y && y < e.y + h; }); }
export function cabe(gr, it, x, y, ignora) {
  const [w, h] = tam(it);
  if (x < 0 || y < 0 || x + w > gr.gw || y + h > gr.gh) return false;
  return gr.l.every(e => { if (e === ignora || e.it === ignora) return true; const [ew, eh] = tam(e.it); return x >= e.x + ew || x + w <= e.x || y >= e.y + eh || y + h <= e.y; });
}
export function lugarLivre(gr, it) {
  for (const gira of [it.gira, !it.gira]) {
    it.gira = gira;
    for (let y = 0; y < gr.gh; y++) for (let x = 0; x < gr.gw; x++) if (cabe(gr, it, x, y)) return [x, y];
  }
  it.gira = false;
  return null;
}
// guarda: primeiro empilha no que já tem, depois procura lugar. Devolve quanto NÃO coube.
// quando o item não acha lugar, tenta arrumar a grade: se arrumada ele cabe, fica arrumada; se não, volta tudo como estava
function abreLugar(gr, it) {
  const giros = gr.l.map(e => e.it.gira), g2 = { ...gr, l: [{ it }, ...gr.l] };
  if (rearruma(g2).length) { gr.l.forEach((e, i) => { e.it.gira = giros[i]; }); return false; }
  for (const e of gr.l) { const n = g2.l.find(o => o.it === e.it); e.x = n.x; e.y = n.y; }
  const n = g2.l.find(o => o.it === it); gr.l.push({ it, x: n.x, y: n.y }); return true;
}
export function guarda(gr, id, q = 1) {
  const max = ITENS[id].max || 1;
  for (const e of gr.l) if (e.it.id === id && e.it.q < max && q > 0) { const n = Math.min(q, max - e.it.q); e.it.q += n; q -= n; }
  while (q > 0) {
    const it = novoItem(id, Math.min(q, max)), p = lugarLivre(gr, it);
    if (!p) { if (!abreLugar(gr, it)) return q; q -= it.q; continue; }
    gr.l.push({ it, x: p[0], y: p[1] }); q -= it.q;
  }
  return 0;
}
// guarda um item que já existe (mantém raridade e efeito); devolve quanto não coube
export function guardaIt(gr, it) {
  if (ITENS[it.id].max && !it.rar) return guarda(gr, it.id, it.q);
  const p = lugarLivre(gr, it);
  if (!p) return abreLugar(gr, it) ? 0 : it.q;
  gr.l.push({ it, x: p[0], y: p[1] });
  return 0;
}
export const conta = (gr, id) => gr.l.reduce((s, e) => s + (e.it.id === id ? e.it.q : 0), 0);
export function tira(gr, id, q = 1) {
  for (const e of [...gr.l]) {
    if (e.it.id !== id || q <= 0) continue;
    const n = Math.min(q, e.it.q); e.it.q -= n; q -= n;
    if (e.it.q <= 0) gr.l.splice(gr.l.indexOf(e), 1);
  }
  return q === 0;
}
export const pesoGrade = gr => gr.l.reduce((s, e) => s + ITENS[e.it.id].kg * e.it.q + (e.it.agua || 0), 0);   // o odre cheio pesa a água que leva
// arruma tudo de novo numa grade (do maior para o menor); devolve os que não couberam
export function rearruma(gr) {
  const itens = gr.l.map(e => e.it).sort((a, b) => ITENS[b.id].w * ITENS[b.id].h - ITENS[a.id].w * ITENS[a.id].h);
  gr.l = []; const sobra = [];
  for (const it of itens) { const p = lugarLivre(gr, it); if (p) gr.l.push({ it, x: p[0], y: p[1] }); else sobra.push(it); }
  return sobra;
}

// ---------- quem carrega: mochila + equipamento ----------
export function novoCorpo() {
  const c = { grade: novaGrade(6, 4), eq: { arma1: novoItem('faca'), arma2: null, cabeca: null, tronco: null, pernas: null, pes: null, mochila: novoItem('bolsos') }, cunhas: 0, agua: 0, lampiaoAceso: false };
  guarda(c.grade, 'trapos', 1); guarda(c.grade, 'pao', 1);
  return c;
}
// o começo: saiu da prisão com um trapo nas pernas, descalço, sem camisa e sem mochila (só os bolsos do trapo)
export function novoPreso() {
  const c = novoCorpo(); c.eq.mochila = null; c.eq.pernas = novoItem('tanga'); c.grade = novaGrade(4, 2);
  guarda(c.grade, 'trapos', 1); guarda(c.grade, 'pao', 1);
  return c;
}
export const tem = (c, id) => conta(c.grade, id) > 0 || Object.values(c.eq).some(it => it && it.id === id);
export const pesoTotal = c => pesoGrade(c.grade) + Object.values(c.eq).reduce((s, it) => s + (it ? ITENS[it.id].kg : 0), 0) + (c.eq.mochila && c.eq.mochila.id === 'odre' ? Math.max(0, (c.agua || 0) - 4) : 0);
export const cargaMax = c => 10 + (c.eq.mochila ? ITENS[c.eq.mochila.id].carga : 6) + (c.ajuda || 0) + (c.bonusKg || 0);   // bonusKg: a Força treinada   // ajuda: um companheiro que carrega parte
export const arma = c => (c.eq.arma1 ? armaDe(c.eq.arma1) : { nome: 'Mãos', classe: 'lamina', dano: 0.06, vel: 1.25, alc: 62, arco: 0.4, fol: 0.07, eq: 0.06 });
// a arma com a raridade: mais dano e o efeito
export function armaDe(it) {
  if (ITENS[it.id].tipo !== 'arma') return { ...ITENS[it.id], nome: nomeIt(it), rar: it.rar || 0 };
  const d = it.lend && LENDARIAS[it.lend].ajuste ? { ...ITENS[it.id], ...LENDARIAS[it.lend].ajuste } : ITENS[it.id], r = RARIDADE[it.rar || 0];
  const enc = it.enc || [];   // 29/12/2026: os encaixes (solo.js): dente morde mais, casco tira o equilíbrio
  return { ...d, id: it.id, nome: nomeIt(it), enc, eq: (d.eq || 0) * (enc.includes('casco') ? 1.2 : 1), dano: d.dano * r.mul * (enc.includes('dente') ? 1.08 : 1) * (1 - 0.35 * (it.gasto || 0)), ef: it.ef || null, rar: it.rar || 0 };
}
export const armaId = c => (c.eq.arma1 ? c.eq.arma1.id : null);
// contra: a classe do golpe. O casaco de muda segura fio e ponta, mas não segura pancada
export const defDe = (it, contra) => (contra === 'clava' && ITENS[it.id].defClava !== undefined ? ITENS[it.id].defClava : ITENS[it.id].def || 0);
export const defesa = (c, parte, contra) => { const it = c.eq[parte]; return it ? defDe(it, contra) * (1 - 0.45 * (it.gasto || 0)) : 0; };
// quanta água dá para levar: o cantil leva quatro goles, o odre nas costas mais doze
export const aguaMax = c => (tem(c, 'cantil') ? 4 : 0) + (c.eq.mochila && c.eq.mochila.id === 'odre' ? 12 : 0);
export const veste = (c, s) => (c.eq[s] ? c.eq[s].id : null);
export const semRosto = c => veste(c, 'cabeca') === 'mascara';   // de máscara a fama não conta, para o bem nem para o mal
export const escudoNoBraco = c => veste(c, 'arma2') === 'escudo' && !(c.eq.arma1 && (ITENS[c.eq.arma1.id].maos === 2 || c.eq.arma1.id === 'arco'));
// v85: as três flechas servem em qualquer arco e na besta. fura: quanto da armadura ainda segura; mul: o corte
export const FLECHAS = { flecha: { mul: 1 }, flechaFerro: { mul: 1, fura: 0.4 }, flechaFogo: { mul: 0.75, ef: 'fogo', queima: true } };
export const flechasNa = gr => Object.keys(FLECHAS).reduce((s, id) => s + conta(gr, id), 0);
// arma que se vê: a soqueira some dentro da mão
export const armasAVista = c => ['arma1', 'arma2'].filter(k => c.eq[k] && !ITENS[c.eq[k].id].discreta).length;
export const costuraDe = it => { const g = it.gasto || 0; return g < 0.1 ? 'inteira' : g < 0.4 ? 'com uns rasgos' : g < 0.7 ? 'gasta' : 'em farrapos'; };
export const solDe = c => ['cabeca', 'tronco'].reduce((s, k) => s + (c.eq[k] ? ITENS[c.eq[k].id].sol || 0 : 0), 0);
// o quanto a roupa esquenta à noite (somando as quatro partes)
export const frioDe = c => ['cabeca', 'tronco', 'pernas', 'pes'].reduce((s, k) => s + (c.eq[k] ? ITENS[c.eq[k].id].frio || 0 : 0), 0);
export const lentidao = c => ['tronco', 'pernas'].reduce((s, k) => s + (c.eq[k] ? ITENS[c.eq[k].id].lento || 0 : 0), 0);
// troca a mochila: a grade muda de tamanho e tudo é rearrumado (o que não couber volta)
export function trocaMochila(c, nova) {
  const d = ITENS[nova.id], velha = novaGrade(c.grade.gw, c.grade.gh); velha.l = c.grade.l;
  const g = novaGrade(d.gw, d.gh); g.l = velha.l.slice();
  const sobra = rearruma(g);
  if (sobra.length) return false;
  const v = c.eq.mochila;   // a água do odre vai e volta com ele
  if (v && v.id === 'odre') { v.agua = Math.max(0, (c.agua || 0) - (tem(c, 'cantil') ? 4 : 0)); c.agua = (c.agua || 0) - v.agua; }
  if (nova.id === 'odre') { c.agua = (c.agua || 0) + (nova.agua || 0); nova.agua = 0; }
  c.grade = g; return true;
}

// ---------- ícones em pixel art (cada letra é uma cor), desenhados por código ----------
const PAL = {
  k: '#1c130b', w: '#f4ead2', g: '#5e6a52', G: '#7a8a6a', t: '#2a2a28', b: '#c8964e', B: '#e6bc76', d: '#8a5e2e', D: '#5e3e1e',
  r: '#7a2e22', R: '#a8462e', p: '#c4b48c', P: '#e0d4b0', m: '#8e8e88', M: '#d8d8d0', y: '#ffd860', o: '#8e4c2a', O: '#b0703c',
  v: '#6e3a5a', V: '#9a5a7e', e: '#4a3424', a: '#3c8cb0', A: '#bfe6f0', c: '#6a4428', C: '#9a6a40', s: '#5c6a58', S: '#7e8c78',
  f: '#3a2618', F: '#5a3e2a', z: '#4e5636', Z: '#68704a',
};
const DESENHOS = {
  peixe: ['................', '................', '.....kkkkk......', '...kkaAAAakk..k.', '..kaAAAAAAAakkak', '.kakAAsAsAAAaAak', '.kaAAAAsAsAAaaak', '..kaMMMMMMMakkak', '...kkaMMMakk..k.', '.....kkkkk......'],
  peixeAssado: ['................', '................', '.....kkkkk......', '...kkdBBBdkk..k.', '..kdBDBBDBBdkkdk', '.kdkBDBBDBBBdBdk', '.kdBBBDBBDBBdddk', '..kdBBDBBDBdkkdk', '...kkdBBBdkk..k.', '.....kkkkk......'],
  cerveja: ['................', '.....kkkkk......', '....kPPPPPk.....', '....kbBBBbk.....', '....kbBBBbkkk...', '....kbBBBbk.k...', '....kbBBBbk.k...', '....kbBBBbkkk...', '....kbBBBbk.....', '....kkkkkkk.....'],
  moringa: ['......kk........', '.....kOOk.......', '......Ok........', '....kOOOOk......', '...kOOoOOOk.....', '..kOOOOOOOOk....', '..kOoOOOOoOk....', '..kOOOOOOOOk....', '...kOOOOOOk.....', '....kkkkkk......'],
  sopa: ['................', '.....w...w......', '......w.w.......', '................', '..kkkkkkkkkkk...', '..kBbdbBdbBbk...', '...kddddddddk...', '...kDDDDDDDk....', '....kDDDDDk.....', '.....kkkkk......'],
  espeto: ['.............M..', '............M...', '..........oO....', '.........oOOo...', '........oOo.....', '.......oOOo.....', '......oOOo......', '.....oOo........', '....d...........', '...d............', '..d.............', '.d..............'],
  boloTamara: ['................', '.....v.v.v......', '...dbbbbbbbd....', '..dBBBBBBBBBd...', '..dbvbbvbbvbd...', '..dBBBBBBBBBd...', '..dbbbbbbbbbd...', '...ddddddddd....'],
  ossoLongo: ['...kkk.kkk......', '..kwwPkwwPk.....', '..kwPPPwPPk.....', '...kPwwPPk......', '....kwPPk.......', '....kwPpk.......', '....kwPpk.......', '....kwPpk.......', '....kwPpk.......', '....kwPPk.......', '...kwPPPpk......', '..kwPPpPPpk.....', '..kPPpkPPpk.....', '...kkk.kkk......'],
  lenha: ['................', '..dddd..........', '.dDDDDdddd......', '.dDdDDDDDDd.....', '..dddDDDDDd.....', '....dddddd......', '..dddddd........', '.dDDDDDDddd.....', '.dDDdDDDDDDd....', '..ddddddddd.....'],
  pederneira: ['................', '................', '.....mmm........', '....mtttm.......', '...mttMtttm.....', '...mtttttmm.....', '....mmmmm.......', '..........mm....', '.........mMMm...', '..........mm....'],
  cantil: ['......tt........', '.....tttt.......', '......gg........', '....gGGGGg......', '...gGGGGGGg.....', '...gGGGGGGg.....', '...eeeeeeee.....', '...gGGGGGGg.....', '...gGGGGGGg.....', '...gGGGGGGg.....', '...eeeeeeee.....', '...gGGGGGGg.....', '....gggggg......'],
  pao: ['................', '................', '....bbbbbb......', '..bBBBBBBBBb....', '.bBBdBBBdBBBb...', '.bBBBBdBBBBBb...', 'bBdBBBBBBdBBBb..', 'bBBBBBBBBBBBBb..', '.bbbbbbbbbbbb...', '..dddddddddd....'],
  carne: ['................', '...rr...........', '..rRRrr.........', '..rRRRRrr.......', '...rRwRRRrr.....', '....rRRwRRRr....', '.....rrRRRRRr...', '.......rrRRRr...', '.........rrr....'],
  carneCrua: ['................', '................', '....rrrr........', '...rRRRRrr......', '..rRwRRRRRr.....', '..rRRRwRRRRr....', '...rrRRRRRrr....', '.....rrrrr......'],
  carneAssada: ['................', '.......d........', '....dddDdd......', '...dDDoDDDdd....', '..dDoDDDDoDDd...', '..dDDDDoDDDDd...', '...ddDDDDDdd....', '.....ddddd......'],
  tamaras: ['................', '.......e........', '......e.e.......', '.....vv.vv......', '....vVvvVvv.....', '....vvvvvvv.....', '...vVv.vVvv.....', '...vvv.vvvv.....', '....vv..vv......', '..dddddddddd....', '..dpppppppppd...', '...dddddddd.....'],
  tala: ['................', '...dd.....dd....', '...dD.....dD....', '...dDppppPdD....', '...dDpPPpPdD....', '...dD.....dD....', '...dDppppPdD....', '...dDpPPpPdD....', '...dD.....dD....', '...dd.....dd....'],
  erva: ['................', '.......Z........', '......ZzZ.......', '..Z..ZzZzZ..Z...', '..ZZ.ZzzzZ.ZZ...', '...ZZzZzZzZZ....', '....ZzzzzzZ.....', '.....ZzZzZ......', '......dzd.......', '.......d........'],
  fardo: ['................', '..kkkkkkkkkk....', '.kaaabaabaaak...', '.kaaabaabaaak...', '.kbbbbbbbbbbk...', '.kaaabmmbaaak...', '.kaaabmmbaaak...', '.kbbbbbbbbbbk...', '.kaaabaabaaak...', '..kkkkkkkkkk....'],
  polvora: ['................', '......kk........', '.....kpPk.......', '......kk........', '....kpPPpk......', '...kpPPPPPk.....', '...kpPtPtPk.....', '...kpPPtPPk.....', '...kppPPppk.....', '....kkkkkk......'],
  ferroArca: ['................', '...kkkkkkkk.....', '..kMMMMMMMMk....', '..kmMMyyMMmk....', '..kmMyMMyMmk....', '..kmMMyyMMmk....', '..kmmmmmmmmk....', '...kkkkkkkk.....'],
  forragem: ['................', '.....Z.Z.Z......', '....ZbZbZbZ.....', '....bZbZbZb.....', '...kdddddddk....', '...kbBbBbBbk....', '...kdddddddk....', '...kbBbBbBbk....', '...kdddddddk....', '....kkkkkkk.....'],
  oleo: ['................', '.......kk.......', '......kmmk......', '....kkkkkkkk....', '....kttttttk....', '....ktyyyytk....', '....ktykkytk....', '....ktyyyytk....', '....kttttttk....', '....kkkkkkkk....'],
  kitReparo: ['................', '..kkkkkkkkkkk...', '..kRRRRRRRRRk...', '..kkkkkMkkkkk...', '..kmMmMkMmMmk...', '..kMmMmMmMmMk...', '..kmMmMmMmMmk...', '..kkkkkkkkkkk...'],
  bracoCasco: ['................', '.....kkkk.......', '....kmMMmk......', '....kmyMmk......', '.....kmMk.......', '.....kmmk.......', '.....kmMk.......', '....kmMMmk......', '....kMmmMk......', '.....kkkk.......'],
  pernaCasco: ['................', '.....kkkk.......', '....kmMMmk......', '.....kmMk.......', '.....kmmk.......', '.....kmMk.......', '.....kmmk.......', '....kmMMmkk.....', '....kMmmmMMk....', '....kkkkkkkk....'],
  chapaCasco: ['................', '..kkkkkkkkkk....', '..kMmMmmMmOk....', '..kmtmMmmtmk....', '..kMmmOmMmmk....', '..kmmMmmMmOk....', '..kmtmmMmtmk....', '..kkkkkkkkkk....'],
  trapos: ['................', '..pp............', '.pPPpp..........', '.pPPPPpp........', '..pPpPPPpp......', '...ppPPpPPp.....', '.....ppPPPPp....', '.......pPpPPp...', '........ppPPp...', '..........pp....'],
  lampiao: ['......kk........', '.....k..k.......', '.....mmmm.......', '....mMMMMm......', '....mwyywm......', '....mwyywm......', '....mwyywm......', '....mMMMMm......', '.....mmmm.......', '....mmmmmm......'],
  faca: ['...........mm...', '..........mMm...', '.........mMm....', '........mMm.....', '.......mMm......', '......mMm.......', '.....mmm........', '....ee..........', '...ee...........', '..ee............'],
  espada: ['..............mM', '.............mMm', '............mMm.', '...........mMm..', '..........mMm...', '.........mMm....', '........mMm.....', '.......mMm......', '..m...mMm.......', '...m.mMm........', '....mMm.........', '....mmm.........', '...cm..m........', '..cc............', '.mm.............'],
  sabre: ['...............M', '.............MMm', '...........MMm..', '.........MMm....', '........MMm.....', '.......MMm......', '......MMm.......', '.....MMm........', '..m.mMm.........', '...mMm..........', '...mmm..........', '..tm.m..........', '.tt.............', 'tt..............'],
  lanca: ['..............mM', '.............mMm', '............mm..', '...........d....', '..........d.....', '.........d......', '........d.......', '.......d........', '......d.........', '.....d..........', '....d...........', '...d............', '..d.............', '.d..............'],
  porrete: ['..........mdDm..', '.........dDDDd..', '........mDDDDm..', '.......dDDDDd...', '......dDDDd.....', '.....dDDd.......', '....dDd.........', '...dDd..........', '..dd............', '.dd.............'],
  maca: ['.........m.m.m..', '..........ttt...', '.........mtttm..', '..........ttt...', '.........m.d.m..', '..........d.....', '.........d......', '........d.......', '.......d........', '......d.........', '.....d..........', '....d...........'],
  arco: ['...dd...........', '...d.p..........', '..d...p.........', '..d....p........', '.d......p.......', '.d.......p......', '.d.......p......', '.d......p.......', '..d....p........', '..d...p.........', '...d.p..........', '...dd...........'],
  flecha: ['............mm..', '...........mMm..', '..........dm....', '.........d......', '........d.......', '.......d........', '......d.........', '.....d..........', '..wwd...........', '..ww............', '.w..............'],
  lenco: ['................', '..rrrrrrrrrr....', '.rRRRRRRRRRRr...', '.rRRRRRRRRRRr...', '..rRRRRRRRRr....', '...rRRRRRRr.....', '....rRRRRr......', '.....rRRr.......', '......rr........'],
  chapeu: ['................', '.....bbbbbb.....', '....bBBBBBBb....', '....bBBBBBBb....', '....dddddddd....', '.bbbBBBBBBBBbbb.', 'bBBBBBBBBBBBBBBb', '.bbbbbbbbbbbbbb.'],
  picareta: ['................', '..MMm.....mmt...', '...mMMmmmmMt....', '.....mMMMMm.....', '......mddm......', '.......d........', '......d.........', '.....d..........', '....d...........', '...d............', '..d.............', '.d..............'],
  ferro: ['................', '................', '.....kkkkk......', '...kkooOokk.....', '..koOOooktOk....', '..kOoktoOOok....', '..koOOoooOok....', '...kkOOtokk.....', '.....kkkk.......'],
  cobre: ['................', '......G.........', '.....gGg..G.....', '...k.gGg.gGgk...', '..kmmgggmgGgmk..', '..kmmOmmmmmOmk..', '..kmmmmmOmmmmk..', '...kkmmmmmmkk...', '.....kkkkkk.....'],
  salRosa: ['................', '................', '....RRRRRRR.....', '...RwPPPPwPR....', '..RPPPPPPPRr....', '..rRRRRRRRrr....', '..rrrrrrrrrr....', '..rrrrrrrrr.....'],
  enxofre: ['................', '......y.........', '.....yBy..y.....', '...k.yBy.yByk...', '..kBByyyByyBBk..', '..kbyBBBbBByBk..', '..kbbBBBBBBbbk..', '...kkbbbbbbkk...', '.....kkkkkk.....'],
  bronze: ['................', '....kkk.........', '...kbBBk..kk....', '..kbBBGBkkBBk...', '..kbBBBBBBBGk...', '...kbbBGBBBk....', '....kkbbBbk.....', '......kkkk......'],
  vidroRaio: ['.......k........', '......kAk.......', '......kAk..k....', '.....kAAk.kAk...', '.....kaAkkAk....', '....kaAAAAk.....', '....kaaAAk......', '...kaaAAAk......', '...kkkkkkk......'],
  ferroCeu: ['................', '.....kkkkk......', '....ktttMtk.....', '...kttMttttk....', '..ktttttsttk....', '..kttsttttttk...', '...ktttttMtk....', '....kkkkkkk.....'],
  pluma: ['...........kk...', '.........kkwk...', '.......kkwPk....', '......kwPwk.....', '.....kPwPk......', '....kwPwk.......', '....kPPk........', '...kwkk.........', '..kk............'],
  madreperola: ['................', '......kkkk......', '....kkwAPwkk....', '...kwAwPwAPwk...', '..kwPwAwPwAwPk..', '..kAwPwAwPwAwk..', '...kkwAwPwAkk...', '.....kkwPkk.....', '.......kk.......'],
  madeira: ['................', '...kkkkkkkkkk...', '..kddDddDdddDk..', '..kDddDddDdddk..', '..kkkkkkkkkkkk..', '..kddDdddDddDk..', '..kDdddDdddDdk..', '...kkkkkkkkkk...'],
  remedio: ['................', '......kkkk......', '....kkdDdDkk....', '...kdDddDddDk...', '...kDdddDdddk...', '....kkdDdDkk....', '..ZZ..kkkk..ZZ..', '...ZzZ....ZzZ...'],
  ovoMae: ['................', '......kkkk......', '.....kPPPPk.....', '....kPPcPPPk....', '...kPcPPPPcPk...', '...kPPPPcPPPk...', '...kpPPPPPPpk...', '...kppPcPPppk...', '....kppppppk....', '.....kkkkkk.....'],
  sal: ['................', '................', '....PPPPPPP.....', '...PwwwwwwwP....', '..PwwwwwwwPp....', '..pPPPPPPPpp....', '..pppppppppp....', '..ppppppppp.....', '................'],
  capacete: ['................', '.......mm.......', '.....oOOOOo.....', '....oOOOOOOo....', '...oOOOmOOOOo...', '...oOOOOOOOOo...', '...oOOOOOmOOo...', '..mmmmmmmmmmmm..', '..mMMMMMMMMMMm..', '...k........k...'],
  colete: ['...cc....cc.....', '..cCCc..cCCc....', '.cCCCCccCCCCc...', '.cCCCCCCCCCCc...', '.cCCCmCCmCCCc...', '.cCCCCCCCCCCc...', '.cCCCmCCmCCCc...', '.cCCCCCCCCCCc...', '.cccccccccccc...'],
  jaqueta: ['..ss......ss....', '.sSSs....sSSs...', 'sSSSSssssSSSSs..', 'sSSSSSSSSSSSSs..', 'sSs.sSSSSs.sSs..', 'sSs.sSSSSs.sSs..', 'sSs.sSSSSs.sSs..', 'sss.sSSSSs.sss..', '....ssssss......'],
  placas: ['...mm....mm.....', '..mMMm..mMMm....', '.mMMMMmmMMMMm...', '.mMMMtMMtMMMm...', '.mmmmmmmmmmmm...', '.mMMMtMMtMMMm...', '.mMMMMMMMMMMm...', '.mmmmmmmmmmmm...', '..mMMMMMMMMm....'],
  calca: ['..cccccccc......', '..cCCCCCCc......', '..cCCCCCCc......', '..cCCccCCc......', '..cCc..cCc......', '..cCc..cCc......', '..cCc..cCc......', '..cCc..cCc......', '..ccc..ccc......'],
  grevas: ['..mmm..mmm......', '..mMm..mMm......', '..mMm..mMm......', '..mtm..mtm......', '..mMm..mMm......', '..mMm..mMm......', '..mmm..mmm......'],
  botas: ['................', '..fff....fff....', '..fFf....fFf....', '..fFf....fFf....', '..fFf....fFf....', '..fFfff..fFfff..', '..fFFFf..fFFFf..', '..kkkkk..kkkkk..'],
  bolsos: ['................', '....eeeeee......', '...ePPPPPPe.....', '..eppppppppe....', '..epppbbpppe....', '..epppppppppe...', '..eppppppppe....', '...eeeeeeee.....'],
  mochLona: ['................', '.....eeee.......', '....e....e......', '..zzzzzzzzzz....', '..zZZZZZZZZz....', '..zZZZccZZZz....', '..zZZZZZZZZz....', '..zZZZZZZZZz....', '..zzzzzzzzzz....'],
  mochCouro: ['................', '.....ffff.......', '....f....f......', '..cccccccccc....', '..cCCCCCCCCc....', '..cCCCmmCCCc....', '..cCCCCCCCCc....', '..cCCCCCCCCc....', '..cccccccccc....'],
  ferramentas: ['................', '.....mmmmm......', '.....m...m......', '..rrrrrrrrrrr...', '..rRRRRRRRRRr...', '..rRRRRmRRRRr...', '..rrrrrmrrrrr...', '..rRRRRRRRRRr...', '..rrrrrrrrrrr...'],
  engrenagem: ['......mm........', '...m.mMMm.m.....', '...mmMMMMmm.....', '..mMMMmmMMMm....', 'mmMMm....mMMmm..', '.mMMm....mMMm...', 'mmMMm....mMMmm..', '..mMMMmmMMMm....', '...mmMMMMmm.....', '...m.mMMm.m.....', '......mm........'],
  cunha: ['................', '....k...........', '...kOk..kkk.....', '..kOyOk.kOOk....', '..kOkOk.kOyOk...', '..kOyOk.kOkOk...', '...kOk..kOyOk...', '....k....kOk....', '..........k.....'],
  arame: ['................', '................', '...kk...........', '..kmmk..........', '..kmkmk.........', '...kkmmkk.......', '.....kkmmkkkk...', '.......kkmmmmk..', '.........kkkkmk.', '.............kk.'],
  chaveEstacao: ['................', '..kkk...........', '.kBBBk..........', 'kBk.kBk.........', 'kBk.kBkkkkkkkk..', 'kBk.kBBBBBBBBBk.', '.kBBBkkkkkkkBkBk', '..kkk.......kk.k'],
  meiaAncora: ['.......kk.......', '......kOOk......', '......kOOk......', '.....kkOOk......', '....kOOOOOk.....', '.....kkOOk......', '.......kOk......', '.......kOk......', '.......kOk......', '..k....kOk......', '.kOk...kOk......', '.kOOk..kOk......', '..kOOkkOOk......', '...kOOOOyk......', '....kkkkk.......'],
  prova: ['................', '.....kkkk.......', '....kRRRRk......', '...kRRrRRRk.....', '...kRrRRrRk.....', '....kRRRRk......', '.....kRRk.......', '....kRkkRk......', '...kRk..kRk.....', '...kk....kk.....'],
  mapaRabisco: ['................', '..kkkkkkkkkkkk..', '.kPPPpPPPPpPPk..', '.kPpPPPPpPPPPk..', '.kPPPPrPPPPpPk..', '.kPpPPPRrPPPPk..', '.kPPPrPPPPpPPk..', '.kPPPPPPpPPPPk..', '.kPpPPPPPPPpPk..', '..kkkkkkkkkkkk..'],
  mapaGarimpo: ['................', '..kkkkkkkkkkkk..', '.kPPPpPPPPpPPk..', '.kPoPoPPmPmPPk..', '.kPPoPPPPmPPPk..', '.kPoPoPPmPmPPk..', '.kPPPPPPPPPpPk..', '.kPpPPMPMPPPPk..', '.kPPPPPMPPPpPk..', '..kkkkkkkkkkkk..'],
  sucata: ['................', '..........mM....', '...oo....mMm....', '..oOOo..mMm.....', '.oOOOOooMm......', '.oOOOOOOOoo.....', 'ooOOmMMOOOOo....', 'oOOOmMMOOOOOo...', '.ooooooooooo....'],
};
// roupas novas: o mesmo desenho de uma peça parecida, com as cores do pano
const PARECE = { tanga: 'calca', camisaCarga: 'jaqueta', calcaCarga: 'calca', tunica: 'jaqueta', bata: 'jaqueta', manto: 'jaqueta', sobretudo: 'jaqueta', brigantina: 'colete', bombacha: 'calca', calcaAzul: 'calca', sandalias: 'botas', botasCano: 'botas' };
const LETRAS = { jaqueta: ['s', 'S'], colete: ['c', 'C'], calca: ['c', 'C'], botas: ['f', 'F'] };
export const ICONE = {};
for (const [id, linhas] of Object.entries(DESENHOS)) {
  const c = document.createElement('canvas'); c.width = 16; c.height = 16;
  const g = c.getContext('2d');
  const top = Math.floor((16 - linhas.length) / 2);
  linhas.forEach((l, y) => [...l].forEach((ch, x) => { if (PAL[ch]) { g.fillStyle = PAL[ch]; g.fillRect(x, y + top, 1, 1); } }));
  ICONE[id] = c;
  ICONE[id].url = c.toDataURL();
}
const escurece = (hex, k) => '#' + [1, 3, 5].map(i => Math.round(parseInt(hex.slice(i, i + 2), 16) * k).toString(16).padStart(2, '0')).join('');
for (const [id, base] of Object.entries(PARECE)) {
  const c = document.createElement('canvas'); c.width = 16; c.height = 16;
  const g = c.getContext('2d'), linhas = DESENHOS[base], top = Math.floor((16 - linhas.length) / 2), [esc, cla] = LETRAS[base], cor = ITENS[id].cor;
  linhas.forEach((l, y) => [...l].forEach((ch, x) => { const f = ch === esc ? escurece(cor, 0.7) : ch === cla ? cor : PAL[ch]; if (f) { g.fillStyle = f; g.fillRect(x, y + top, 1, 1); } }));
  ICONE[id] = c; c.url = c.toDataURL();
}
// os ícones feitos no Blender (fazer_icones.py): substituem os desenhos pequenos onde existirem.
// Os pequenos continuam em ICONE_P (o contador de cunhas na tela usa).
export const ICONE_P = { ...ICONE };
try {
  const info = await fetch('arte/icones.json?v=94').then(r => r.json());
  await Promise.all(Object.keys(info).map(id => new Promise(ok => {
    const i = new Image();
    i.onload = () => { i.url = i.src; i.novo = true; ICONE[id] = i; ok(); };
    i.onerror = ok; i.src = 'arte/icones/' + id + '.png?v=94';
  })));
} catch (e) { /* sem os ícones novos, ficam os desenhos */ }
// v59: peças da Ferrugem, o mesmo ícone com a cor trocada
for (const [id, de, f] of [['capaceteF', 'capacete', 'brightness(.62) sepia(.35) saturate(1.3)'], ['fardaF', 'placas', 'sepia(.9) hue-rotate(-22deg) saturate(2.1) brightness(.72)'], ['aco', 'ferroArca', 'saturate(.35) brightness(1.12)'],
  ['veuB', 'capuz', 'saturate(.08) brightness(2.8)'], ['elmoD', 'capacete', 'sepia(1) saturate(3.2) brightness(1.15)'], ['mantoB', 'manto', 'saturate(.1) brightness(2.9)'], ['trajeSeda', 'sobretudo', 'hue-rotate(75deg) saturate(1.5) brightness(1.1)'], ['couracaD', 'placas', 'sepia(1) saturate(3.4) brightness(1.1)'],
  ['mantoF', 'manto', 'hue-rotate(160deg) saturate(1.5) brightness(1.15)'], ['seivaF', 'moringa', 'hue-rotate(20deg) saturate(1.6) brightness(1.15)'],
  ['perfume', 'remedio', 'hue-rotate(200deg) saturate(1.4)'], ['vinhoArca', 'moringa', 'hue-rotate(-40deg) saturate(1.5) brightness(.6)']])
  for (const T of [ICONE, ICONE_P]) { const o = T[de] || ICONE[de], c = document.createElement('canvas'); c.width = o.width; c.height = o.height; const g = c.getContext('2d'); g.filter = f; g.drawImage(o, 0, 0); c.url = c.toDataURL(); if (o.novo) c.novo = true; T[id] = c; }
// v60: o passe da Arca (papel grosso, três linhas e o selo dourado) e o do Zinco, que é quase igual
for (const [id, papel, selo] of [['passe', '#f0e8d4', '#d2a240'], ['passeF', '#e6d8b4', '#b98a3a']]) {
  const c = document.createElement('canvas'); c.width = c.height = 48; const g = c.getContext('2d'), q = (cor, ...r) => { g.fillStyle = cor; g.fillRect(...r); };
  q('#2a1c16', 8, 5, 32, 38); q(papel, 10, 7, 28, 34); q('rgba(255,255,255,.6)', 10, 7, 28, 2); q('#38648c', 13, 11, 22, 3); for (const [y, w] of [[18, 20], [22, 17], [26, 12]]) q('#7a6a5c', 13, y, w, 2);
  g.fillStyle = '#5a3a1c'; g.beginPath(); g.arc(29, 33, 7, 0, 7); g.fill(); g.fillStyle = selo; g.beginPath(); g.arc(29, 33, 5.5, 0, 7); g.fill(); q('#f6dc92', 26, 29, 3, 2); q('#5a3a1c', 28, 31, 2, 5); q('#5a3a1c', 26, 34, 6, 1);
  c.url = c.toDataURL(); c.novo = true; ICONE[id] = ICONE_P[id] = c;
}
