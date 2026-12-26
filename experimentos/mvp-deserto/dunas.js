// Rahal, mini MVP: v64, o Mar de Dunas. Vazio de propósito: aqui o chão é que muda.
// O vento cobre e descobre coisas, o mapa de papel não guarda a areia, há um povo que não para e, embaixo, alguma coisa que
// sente quem corre. Nada disto é tarefa: sem aviso, sem lista, sem trancar nada. O que é o bicho, de quem é o osso e por que
// a Guilda nega a rota ficam sem resposta de propósito.
import { LUGARES_NOVOS as N, PARADAS_POVO, LAJES, naLaje, ESTACAS } from './terras.js?v=83';
import { naRegiao, REG } from './regioes.js?v=83';

const AREIA = REG.dunas.t.map(c => (Array.isArray(c) ? `rgb(${c.join(',')})` : c)), PO = REG.dunas.t.map(c => (Array.isArray(c) ? c : [222, 170, 102]));
export const PROSA_DUNAS = {
  zaira: [
    ['Parar é o que a areia quer. A gente não dá esse gosto a ela.'],
    ['O posto velho? A gente deixa óleo no lampião. Quem achou a porta merece a luz.'],
    ['Minha avó nasceu andando. Minha mãe também. Eu nasci sentada, e a família comenta até hoje.'],
    ['As estacas azuis não são nossas. O pano é bom. A ideia é que era ruim.'],
  ],
  sadi: [
    ['A duna de ontem está lá. Ou é outra, com a mesma cara. Elas são educadas, mas não se apresentam.'],
    ['Perdeu o rumo? O vento vem do oeste. Sente em qual orelha ele fala.'],
    ['Pedra lisa no meio da areia: suba. Descanse. Depois me diga se ouviu.'],
  ],
  mirra: [
    ['A água eu carrego. O preço é o peso.'],
    ['De onde vem? De longe, nas costas da Dondoca. Pergunte a ela.'],
    ['Tem um poço no posto velho. Seco. Mas nunca jogue pedra nele. Não por superstição. Por educação.'],
  ],
  uba: [
    ['Esta é a Dondoca, aquela é a Preguiça. A Preguiça é a rápida.'],
    ['Bicho de carga pisa largo e devagar. Aprendi a andar olhando para elas.'],
    ['De noite elas param todas de mastigar ao mesmo tempo. Aí a gente também para de falar.'],
  ],
  tome: [
    ['Eu ia só até o outro lado. Faz onze anos. Ainda vou.'],
    ['Eu corria muito, antes. Agora eu chego do mesmo jeito, e chego inteiro.'],
    ['O Osso? É de um rei. Os outros dizem que é de um peixe. Eu digo: por que não um rei peixe?'],
  ],
  nur: [
    ['Eu sei brincar de estátua. Eu sempre ganho. É que os outros crescem.'],
    ['Se você bater o pé três vezes, ele responde. Minha mãe disse para não bater a quarta.'],
    ['O Osso é de quando ele era pequeno.'],
  ],
};
const DIARIO = [
  ['"Dia 2. A Guilda diz que esta rota não existe. Deve ser por isso que paga o dobro. Fincamos a primeira estaca ao meio-dia."'],
  ['"Dia 5. Pano azul, porque azul não tem na areia. Ideia da Lucinda. Funcionou até o vento descobrir."'],
  ['"Dia 7. Contei as carroças de manhã: onze. De noite: onze. No meio do caminho, doze. Ninguém quis contar de novo."'],
  ['"Dia 9. A Lucinda diz que falta um dia. Dia 10. A Lucinda diz que falta um dia. Dia 11. Ninguém perguntou."'],
  ['"Dia 12. O Bartô correu atrás do chapéu. Uma duna correu atrás do Bartô. Achamos o chapéu."'],
  ['"Dia 13. Regra nova: ninguém corre. Regra dois: ninguém pergunta por quê."'],
  ['"Dia 15. Um posto, de porta e tudo. Dormimos onze lá dentro. De manhã a porta abria para o outro lado."'],
];
const MESTRA = ['A letra é outra, firme. No alto: "da mestra Lucinda, para quem o vento escolher".', '"Mandei os outros atrás do povo dos panos. Com eles se chega em algum lugar, mesmo que não seja o seu."', '"Eu fico para arrancar as estacas. Já foram quatro. Se esta rota existir, vão mandar gente. E ele está só acordando."'];
const OSSO = [
  ['Um arco de osso mais alto que uma casa. A ponta entra na areia, e não parece que acaba ali.'],
  ['Alguém riscou, bem fundo: "aqui descansa o último rei". Embaixo, outra mão: "é um peixe, seu burro".'],
  ['Por dentro o osso é oco e o vento canta nele, baixinho. São duas notas. A segunda vem de outro lado.'],
  ['Você encosta a mão. No sol do meio-dia, está frio.'],
];
const LATAS = 7, hash = (a, b) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };

export function criaDunas(C) {
  const { G, eu, gente, cidadaos, dist, R, entre, som, balao, abreFala, escolhas, aviso, conta, tira, guarda } = C;
  const Z = () => G.dunas, bolsa = () => eu.corpo.grade;
  const poe = (id, n = 1) => { const s = guarda(bolsa(), id, n); if (s) C.largaChao(id, s); };
  const naAreia = (o = eu, k = 0.97) => !o.sub && naRegiao('dunas', o.x, o.y, k);
  const perto = (l, d, o = eu) => Math.hypot(l.x - o.x, l.y - o.y) < d;
  const COISAS = C.pecas.filter(c => c.duna), BARRACAS = C.pecas.filter(c => c.parada !== undefined), FOGOS = BARRACAS.filter(c => c.nome === 'fogueira');
  const sala = C.CASAS.find(c => c.id === 'postoD').sala, noPosto = () => eu.sub && (C.casaEm(eu.x, eu.y) || {}).id === 'postoD';
  C.fogos.push(...FOGOS);

  // ---------- o povo que não para ----------
  const pano = (camisa, manto) => ({ camisa: [camisa, 1], cabelo: ['#1e1612', 1], camo1: [manto, 1], camo2: [manto, 1.15], camo3: [manto, 0.7], camo4: [manto, 0.85], mochila: ['#2e4a6e', 1] });
  const ONDE = { zaira: [-60, 90], sadi: [150, 130], mirra: [300, 120], uba: [-420, 170], tome: [-190, 150], nur: [70, 190] };
  const cid = (id, nome, folha, cab, roupa, ex = {}) => C.cid(id, nome, folha, 0, 0, { dunas: true, oculto: true, roupa, corpo: C.chapeu(cab), ...ex });
  const zaira = cid('zaira', 'Velha Zaíra', 'zuleica', 'turbante', pano('#38648c', '#2e4a6e'), { ela: true, loja: 'zaira', alcance: 125 }), sadi = cid('sadi', 'Sadi', 'escamado', 'turbante', pano('#d8ccb0', '#38648c'));
  const mirra = cid('mirra', 'Mirra', 'zuleica', 'lenco', pano('#8a6a46', '#3a5a82'), { ela: true }), uba = cid('uba', 'Ubá', 'andarilho', 'chapeu', pano('#5a6a4a', '#2e4a6e')), tome = cid('tome', 'Tomé', 'andarilho', 'lenco', pano('#6a4a5a', '#20344e')), nur = cid('nur', 'Nur', 'andarilho', null, pano('#3a5a82', '#d8ccb0'));
  const povo = [zaira, sadi, mirra, uba, tome, nur]; cidadaos.push(...povo); gente.push(...povo);
  const bichos = [['corcunda', -560, 90, 'Preguiça'], ['garapa', -600, 230, 'Dondoca']].map(([t, dx, dy, nome]) => Object.assign(C.fera(t, 0, 0, { inimigo: false, oculto: true, raioP: t === 'corcunda' ? 44 : 30, doPovo: true }), { off: [dx, dy], nome }));

  // ---------- estado (vai no save) ----------
  // vento: quantas vezes a areia mexeu; on: o que está à vista (um 0 ou 1 por lugar, na ordem de terras.js); tirou: os já revirados;
  // pag: folhas do diário lidas; parada: onde o povo está; roubou: dia; foram: já se foram de vez; engoliu: o que o bicho levou
  const nova = () => ({ vento: 0, ult: 1, on: [], tirou: [], pag: 0, pagV: -1, mestra: 0, parada: 0, roubou: 0, foram: 0, areia: 1, latas: 0, fardo: 0, engoliu: [], pego: 0, perguntou: 0 });
  const CHANCE = { estaca: 0.62, carroca: 0.4, bau: 0.36, ossada: 0.42, ferro: 0.34 };
  const deve = (c, i, v) => hash(i * 7.13 + 3, v * 3.37 + 1) < (c.fixa ? 0.6 : CHANCE[c.duna]);
  function comeca(d) {
    const n = nova(); G.dunas = d ? { ...n, ...JSON.parse(JSON.stringify(d)) } : n; const z = Z();
    for (const [k, v] of Object.entries(n)) if (typeof z[k] !== typeof v || Array.isArray(v) !== Array.isArray(z[k])) z[k] = v;
    if (z.on.length !== COISAS.length) z.on = COISAS.map((c, i) => (deve(c, i, z.vento) ? 1 : 0));
    if (!PARADAS_POVO[z.parada]) z.parada = 0;
    B.fase = 'longe'; B.at = 0; B.calma = 0; B.rastro.length = 0; if (!d) { z.parada = 0; } z.engoliu = z.engoliu.filter(Array.isArray); mostra(); poePovo();
  }
  function mostra() {
    const z = Z(); COISAS.forEach((c, i) => { c.oculto = !z.on[i]; });
    if (!COISAS.some((c, i) => c.fixa && z.on[i])) { const i = COISAS.findIndex(c => c.fixa); if (i >= 0) { z.on[i] = 1; COISAS[i].oculto = false; } }   // da caravana, sempre sobra alguma coisa à vista
  }
  function poePovo() {
    const z = Z(), [x, y] = PARADAS_POVO[z.parada], some = !!z.foram;
    for (const c of BARRACAS) { c.oculto = some || c.parada !== z.parada; if (c.nome === 'fogueira') c.fogo = !c.oculto; }
    for (const p of povo) { const [dx, dy] = ONDE[p.id]; Object.assign(p, { x: x + dx, y: y + dy, oculto: some, caido: false, alvo: null, espera: 1 }); if (p.casa) p.casa = { x: p.x, y: p.y }; }
    for (const f of bichos) Object.assign(f, { x: x + f.off[0], y: y + f.off[1], casa: { x: x + f.off[0], y: y + f.off[1] }, oculto: some, caido: false, morto: false, vida: 1, ia: 'anda' });
  }
  function dia() {   // mesmo sem tempestade, em quatro ou cinco dias a areia anda
    if (G.dia - Z().ult > 4) vento(true);
  }
  // depois do vento, outro lugar. Nada muda no que está perto de você
  function vento(quieto = false) {
    const z = Z(); z.vento++; z.ult = G.dia; if (!noPosto()) z.areia = 1;
    COISAS.forEach((c, i) => {
      if (!eu.sub && dist(c, eu) < 1700) return;   // mais longe que o canto da tela no zoom mais longe
      const antes = z.on[i], agora = deve(c, i, z.vento) ? 1 : 0; z.on[i] = agora;
      if (agora && !antes && z.tirou.includes(i) && hash(i, z.vento * 1.9) < 0.6) z.tirou.splice(z.tirou.indexOf(i), 1);   // o que volta à luz já pode ser outra coisa
    });
    mostra();
    if (!quieto && naAreia()) C.sinal('dunaVento', 'O vento para de uma vez. As dunas não estão onde estavam.');
  }

  // ---------- revirar o que apareceu ----------
  const NOME = { carroca: 'a carroça enterrada', bau: 'o baú', ossada: 'a ossada', ferro: 'o ferro do céu' };
  const cheio = c => !Z().tirou.includes(COISAS.indexOf(c));
  function devolve() {   // o que o bicho engoliu, o vento devolve em outro lugar
    const z = Z(); if (!z.engoliu.length || z.vento <= z.pego) return false;
    for (const [q, s] of z.engoliu) { const it = C.desIt(s); if (!it || !C.ITENS[it.id]) continue; it.q = q; if (C.guardaIt(bolsa(), it) > 0) C.largaChao(it.id, it.q || 1, it); }
    z.engoliu = []; return true;
  }
  function revira(c) {
    const z = Z(), i = COISAS.indexOf(c);
    if (!cheio(c)) { som.nao(); return aviso(['Só areia. Ela já voltou para dentro.', 'Você já esteve aqui. Ou num lugar com a mesma cara.', 'Nada. O vento é que decide quando tem mais.'][i % 3], 2.5); }
    C.quebra(c, { carroca: 2.4, bau: 1.8, ossada: 1.8, ferro: 3.4 }[c.duna], () => {
      z.tirou.push(i); som.achou();
      if (c.duna !== 'ferro' && devolve()) { C.lembra('Achei as minhas coisas na areia, longe de onde perdi.'); return aviso('Isto é seu. Mastigado, lambuzado de areia, mas seu.', 4); }
      if (c.duna === 'carroca' && folha()) return;
      if (c.duna === 'ferro') { const n = R() < 0.4 ? 2 : 1; poe('ferroCeu', n); return aviso(n > 1 ? 'Dois pedaços, frios no meio do sol.' : 'Um pedaço de ferro do céu, frio no meio do sol.', 3); }
      const l = c.duna === 'ossada' ? [['cunha', entre(3, 14) | 0], ['trapos', 1], ['turbante', 1], ['faca', 1]] : c.duna === 'bau' ? [['cunha', entre(18, 46) | 0], ['tamaras', 2], ['oculos', 1], ['bronze', 1], ['madreperola', 1], ['erva', 1]] : [['madeira', 2], ['lona', 1], ['cunha', entre(6, 20) | 0], ['moringa', 1]];
      const [a, an] = l[0], [b, bn] = l[1 + (R() * (l.length - 1) | 0)]; poe(a, an); poe(b, bn);
      const nomes = [[a, an], [b, bn]].map(([q, n]) => (q === 'cunha' ? 'umas cunhas' : C.ITENS[q].nome.toLowerCase())); aviso('Debaixo da areia: ' + nomes.join(' e ') + '.', 3);
    }); if (c.duna !== 'ferro') eu.acao.gesto = 'terra';
  }
  function folha() {   // o diário da caravana sai em pedaços; o da mestra, só para quem voltou depois de um vento
    const z = Z();
    if (z.pag < DIARIO.length) { const i = z.pag++; if (z.pagV < 0) z.pagV = z.vento; C.lembra(i ? 'Mais uma folha do diário da caravana perdida.' : 'Achei uma folha de diário numa carroça enterrada. A caravana passou por uma rota que a Guilda nega.'); abreFala('Folha solta', [...DIARIO[i], i === 0 ? 'O resto do caderno não está aqui.' : 'A outra metade da folha, o vento levou.']); return true; }
    if (!z.mestra && z.vento > z.pagV) { z.mestra = 1; C.lembra('Achei o que a mestra Lucinda escreveu antes de ficar para trás.'); abreFala('Folha dobrada em quatro', MESTRA); return true; }
    return false;
  }
  function estaca(c) {
    const a = ESTACAS[c.n], b = ESTACAS[c.n + 1]; som.cata();
    if (!b) return abreFala('A estaca', ['A última. O nó do pano não aponta para lugar nenhum.', 'Mas dali já se vê um telhado, se a areia deixar.']);
    abreFala('A estaca', [['Pano azul, desbotado de um lado só. O nó aponta ' + rumo({ x: a[0], y: a[1] }, { x: b[0], y: b[1] }) + '.', 'Talhado na madeira, um selo da Guilda raspado a faca. O nó do pano aponta ' + rumo({ x: a[0], y: a[1] }, { x: b[0], y: b[1] }) + '.'][c.n % 2]]);
  }
  const rumo = (de, p) => { const a = Math.atan2(p.y - de.y, p.x - de.x) * 4 / Math.PI; return ['para leste', 'para sudeste', 'para o sul', 'para sudoeste', 'para oeste', 'para noroeste', 'para o norte', 'para nordeste'][(Math.round(a) + 8) % 8]; };

  // ---------- o posto ----------
  function porta(c) {
    if (!Z().areia) return C.entraCasa('postoD');
    C.quebra(c, 2.2, () => { Z().areia = 0; som.porta(); C.entraCasa('postoD'); }); eu.acao.gesto = 'terra';
  }
  const livro = () => abreFala('O livro do balcão', [['Entradas do posto. A última coluna diz "destino". Todos escreveram a mesma coisa: "de volta".'], ['Uma página inteira com o carimbo da Guilda: "NÃO CONSTA". Embaixo, a lápis: "mas eu estou aqui".'], ['Contas de água. Cada vez menos litros, cada vez mais cunhas. A última linha: "poço pediu para parar".']][G.dia % 3]);
  function latas() {
    if (Z().latas && G.dia - Z().latas < LATAS) { som.nao(); return aviso('Latas vazias, em fila, da maior para a menor. Alguém teve tempo.', 2.5); }
    C.quebra({ x: sala[0] + 90, y: sala[1] + 40 }, 1.6, () => { Z().latas = G.dia; poe('tamaras', 2); poe('oleo'); if (R() < 0.5) poe('moringa'); som.achou(); aviso('Atrás das latas vazias, umas cheias. E um pano azul, dobrado, que não é seu.', 3.5); });
  }
  const poco = () => abreFala('O poço', C.escuro() ? ['Seco. Mas sobe um ar morno lá de dentro. Para. Sobe de novo.', 'No ritmo de quem dorme.'] : [['Seco. Areia no fundo, lisa demais.'], ['Seco. No fundo, a areia fez um redemoinho pequeno e parou quando você olhou.'], ['Seco. Alguém escreveu na borda: "não chame".']][G.dia % 3]);
  let ossoN = 0;
  const osso = () => { som.sussurro(); abreFala('O Osso do Mundo', OSSO[ossoN++ % OSSO.length]); };

  // ---------- falar com eles ----------
  const magoados = () => Z().roubou > 0;
  function fala(c) {
    if (magoados()) return abreFala(c.nome, [c === nur ? 'Minha mãe disse que você não está aqui.' : '...']);
    const volta = () => fala(c), n = G.conversa[c.id] || 0, prosa = { txt: 'Conversar', f: () => C.prosa(c.id, c.nome, volta) }, tchau = { txt: 'Até mais', f: () => {} };
    if (c === zaira) return abreFala(c.nome, n ? [['Chegou andando. Bom.'], ['Sente. A gente ainda fica hoje. Talvez.'], ['De novo você. A areia não te quis?']][G.dia % 3] : ['Você chegou andando. Quem chega correndo não chega.', 'Zaíra. Isto aqui é a minha casa. Depois de amanhã ela é ali.'], () => escolhas(c.nome, [
      { txt: 'Negociar', f: () => C.abreLoja('zaira') }, { txt: 'Por que vocês não param?', f: () => abreFala(c.nome, ['Dois dias no mesmo lugar e a areia aprende o seu peso.', 'Três, e ela conta para ele.'], volta) }, prosa, tchau]));
    if (c === sadi) return abreFala(c.nome, n ? ['O vento conversou de noite. Quer saber?'] : ['Sadi. Eu leio duna. Não é difícil. É só não ter pressa e ter medo.'], () => { G.conversa.sadi = n || 1; escolhas(c.nome, [{ txt: 'O que o vento descobriu?', f: () => descobriu(c) }, prosa, tchau]); });
    if (c === mirra) { const cantil = conta(bolsa(), 'cantil') > 0; return abreFala(c.nome, n ? ['Água?'] : ['Água tem. Barata não tem.'], () => { G.conversa.mirra = n || 1; escolhas(c.nome, [
      { txt: cantil ? 'Beber e encher o cantil (nove cunhas)' : 'Beber (nove cunhas)', off: eu.corpo.cunhas < 9, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= 9; som.moeda(); C.bebe('Fria, com gosto de couro. Vale cada cunha.'); } },
      !magoados() && { txt: 'Comprar um odre de costas (cento e trinta cunhas)', off: eu.corpo.cunhas < 130, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= 130; som.moeda(); if (guarda(bolsa(), 'odre', 1)) C.largaChao('odre'); abreFala(c.nome, ['Doze goles. Vai nas costas, no lugar da mochila.', 'Escolhe o que você quer mais: coisa ou água.']); } }, prosa, tchau].filter(Boolean)); }); }
    C.prosa(c.id, c.nome);
  }
  function descobriu(c) {
    const z = Z(), l = COISAS.map((o, i) => [o, i]).filter(([o, i]) => o.duna !== 'estaca' && !o.fixa && z.on[i] && !z.tirou.includes(i)).sort((a, b) => dist(a[0], c) - dist(b[0], c)).slice(0, 2);
    if (!l.length) return abreFala(c.nome, ['Nada. Ele anda guardando.']);
    const longe = d => d < 2500 ? 'Perto: dá para ir e voltar com um gole' : d < 6000 ? 'Umas boas dunas adiante' : 'Longe. Leve água';
    abreFala(c.nome, l.map(([o]) => `${{ carroca: 'Madeira de carroça', bau: 'Um baú, a tampa de fora', ossada: 'Osso', ferro: 'Coisa que caiu do céu' }[o.duna]}, ${rumo(c, o)}. ${longe(dist(o, c))}.`).concat('Isso até o próximo vento.'));
  }
  function fardo(c) {
    if (Z().fardo === G.dia || magoados()) { som.nao(); return aviso('Vazio.', 1.5); }
    C.quebra(c, 2, () => { const z = Z(); z.fardo = z.roubou = G.dia; poe('moringa', 2); poe('ferroCeu'); poe('cunha', 34); som.moeda();
      C.lembra('Mexi nos fardos do povo das dunas. Ninguém gritou. Todo mundo viu.'); balao(nur, 'Ele pegou.', 2.4, 0.4); for (const p of povo) if (p !== nur) balao(p, '...', 2, 1.2); aviso('Água, um ferro do céu e um saco de cunhas. Ninguém grita. Eles só param de olhar para você.', 4.5); });
  }

  // ---------- o que vive embaixo ----------
  // at: o quanto ele repara (0 a 1). Correr, brigar e fazer barulho enche; andar devagar esvazia; em cima da pedra ele não acha ninguém.
  // longe -> segue (uma duna anda ao seu lado) -> vem (vai para onde ouviu o último passo) -> sobe (a areia ferve) -> passa (o lombo)
  const B = { fase: 'longe', at: 0, x: 0, y: 0, vx: 0, vy: 0, t: 0, alvo: { x: 0, y: 0 }, lado: 1, rastro: [], calma: 0, som: 0, briga: false, brigaT: 0, foi: 0 };
  const LOMBO = C.pecaDe('lombo_duna');
  const naPedra = (o = eu) => o.sub || naLaje(o.x, o.y) || perto(N.abandonado, 560, o) || perto(N.osso, 900, o) || (!Z().foram && perto({ x: PARADAS_POVO[Z().parada][0], y: PARADAS_POVO[Z().parada][1] }, 620, o));
  const areiaSobe = (x, y, n, f = 1, larg = 60) => { for (let i = 0; i < n && G.poeira.length < 420; i++) G.poeira.push({ x: x + entre(-larg, larg), y: y + entre(-larg, larg) * 0.4, vx: entre(-60, 60) * f, vy: entre(-170, -30) * f, t: 0, v: entre(0.4, 1), tam: 2 + (R() * 3 | 0), c: PO[2 + (R() * 3 | 0)] }); };
  function passoBicho(dt) {
    const fundo = naAreia(eu, 0.9), seguro = naPedra(), vel = Math.hypot(eu.vx, eu.vy);
    if ((B.brigaT -= dt) < 0) { B.brigaT = 0.4; B.briga = fundo && C.brigando(); }
    const corre = eu.correndo && vel > 60 && !eu.caido && !C.pisaMacio(), ouve = !seguro && (corre || B.briga);
    if (!fundo && B.fase === 'longe') { B.at = 0; return; }
    B.calma = Math.max(0, B.calma - dt);
    B.at = Math.max(0, Math.min(1, B.at + dt * (!fundo || seguro ? -0.16 : corre ? 0.085 : B.briga ? 0.1 : eu.agachado || vel < 8 ? -0.09 : -0.05) * (B.calma > 0 && ouve ? 0 : 1)));
    if (ouve) Object.assign(B.alvo, { x: eu.x + eu.vx * 0.55, y: eu.y + eu.vy * 0.55 });
    if (B.fase === 'longe') {
      if (B.at < 0.4) return;
      const a = R() * 6.283; Object.assign(B, { fase: 'segue', x: eu.x + Math.cos(a) * 1300, y: eu.y + Math.sin(a) * 900, lado: R() < 0.5 ? -1 : 1, som: 0 });
      som.em(B.x).ronco(); C.sinal('dunaBicho', 'Longe, uma duna anda contra o vento.');
      return;
    }
    B.t += dt; const dx = B.x - eu.x, dy = (B.y - eu.y) * 1.5, d = Math.hypot(dx, dy) || 1;
    const vai = (x, y, v) => { const a = x - B.x, b = y - B.y, q = Math.hypot(a, b) || 1, k = Math.min(1, dt * 2.2); B.vx += (a / q * v - B.vx) * k; B.vy += (b / q * v - B.vy) * k; B.x += B.vx * dt; B.y += B.vy * dt; return q; };
    if (B.fase === 'segue') {   // acompanha de lado, cada vez mais perto
      const raio = 950 - 600 * Math.max(0, (B.at - 0.4) / 0.6), ang = Math.atan2(dy, dx) + B.lado * 0.5; vai(eu.x + Math.cos(ang) * raio, eu.y + Math.sin(ang) * raio / 1.5, 150 + 170 * B.at);
      if ((B.som -= dt) < 0) { B.som = entre(2.6, 4.2) - 1.6 * B.at; som.em(B.x).ronco(); if (B.at > 0.65) { G.tremor = Math.max(G.tremor, 0.12); C.vibra(0.2, 160); C.sinal('dunaPerto', 'O chão treme no compasso do seu pé.'); } }
      if (B.at < 0.12) { B.fase = 'longe'; B.rastro.length = 0; return; }
      if (B.at >= 1) { B.fase = 'vem'; B.t = 0; som.em(B.x).erupcao(); }
    } else if (B.fase === 'vem') {
      const q = vai(B.alvo.x, B.alvo.y, 350); G.tremor = Math.max(G.tremor, 0.1 + 0.12 * Math.max(0, 1 - d / 700));
      if ((B.som -= dt) < 0) { B.som = 0.9; som.em(B.x).ronco(); C.vibra(0.25, 120); }
      if (seguro && !B.briga && B.t > 2.5) { B.fase = 'segue'; B.at = 0.55; C.sinal('dunaPedra', 'Ele dá a volta na pedra. E vai embora.'); }   // em cima da pedra, ele perde você
      else if (q < 60) { B.fase = 'sobe'; B.t = 0; B.vx *= 0.1; B.vy *= 0.1; som.em(B.x).erupcao(); }
      else if (B.t > 14) { B.fase = 'segue'; B.at = 0.5; }
    } else if (B.fase === 'sobe') {   // a areia ferve: dá para sair de cima
      areiaSobe(B.x, B.y, 3, 0.8, 90); G.tremor = Math.max(G.tremor, 0.22);
      if (B.t > 0.85) { B.fase = 'passa'; B.t = 0; B.foi = B.lado; areiaSobe(B.x, B.y, 60, 1.7, 100); som.erupcao(); C.vibra(0.9, 320); G.tremor = 0.45; boca(); }
    } else if (B.fase === 'passa') {
      B.x += B.foi * 190 * dt; if (B.t < 1.7) areiaSobe(B.x + B.foi * 130, B.y, 2, 1, 60);
      if (B.t > 2) Object.assign(B, { fase: 'segue', at: Math.min(B.at, 0.36), calma: 7, vx: B.foi * 200, vy: 0, som: 2 });
    }
    const u = B.rastro[B.rastro.length - 1]; if (!u || Math.hypot(u.x - B.x, u.y - B.y) > 46) B.rastro.push({ x: B.x, y: B.y, t: 0 });
    for (const r of B.rastro) r.t += dt; while (B.rastro.length && (B.rastro[0].t > 5 || B.rastro.length > 26)) B.rastro.shift();
    if (B.fase === 'segue' && R() < dt * 12) areiaSobe(B.x, B.y, 2, 0.5, 70);
  }
  const RAIO = 118, dentro = o => Math.hypot(o.x - B.x, (o.y - B.y) * 1.4) < RAIO;
  function boca() {   // quem está em cima cai para dentro, seja quem for
    for (const o of C.outros()) if (!o.caido && !o.oculto && !o.sub && !o.doPovo && dentro(o)) C.derrubaOutro(o);
    if (!eu.caido && !G.evento && !eu.sub && dentro(eu) && !naPedra()) C.engole();
  }
  // engolido: perde umas coisas (o vento devolve um dia) e acorda cuspido na beira da região, longe
  function noChao() {
    const z = Z(), r = REG.dunas, l = bolsa().l, leva = [];
    const pode = l.filter(e => !['missao'].includes(C.ITENS[e.it.id].tipo) && e.it.id !== 'cunha' && e.it.id !== 'cantil');
    for (let k = 0; k < 3 && pode.length; k++) { const e = pode.splice(R() * pode.length | 0, 1)[0]; l.splice(l.indexOf(e), 1); leva.push(e.it); }
    z.engoliu = [...z.engoliu, ...leva.map(it => [it.q || 1, C.serIt(it)])].slice(-12); z.pego = z.vento;
    const m = Math.floor(eu.corpo.cunhas * 0.25); if (m) eu.corpo.cunhas -= m;
    let x = eu.x, y = eu.y, a = Math.atan2((eu.y - r.y) / r.ry, (eu.x - r.x) / r.rx) + (R() < 0.5 ? -1 : 1) * entre(0.7, 1.3);
    for (let i = 0; i < 24; i++, a += 0.26) { x = r.x + Math.cos(a) * r.rx * 1.02; y = r.y + Math.sin(a) * r.ry * 1.03; if (y < C.MH - 1000 && !C.barra(x, y)) break; }
    Object.assign(eu, { x: Math.round(x), y: Math.round(y) }); Object.assign(B, { fase: 'longe', at: 0 }); B.rastro.length = 0;
    return 'Escuro, areia, um barulho de forno. Depois, sol. Você acorda na beira das dunas, cuspido, ' + (leva.length || m ? 'com menos coisa do que tinha.' : 'inteiro.');
  }

  // ---------- por quadro ----------
  let lento = 0, avisaT = 0;
  function passo(dt) {
    passoBicho(dt);
    if ((lento -= dt) < 0) {
      lento = 1; const z = Z(), aqui = PARADAS_POVO[z.parada], la = Math.floor((G.dia - 1) / 2) % PARADAS_POVO.length, d = ([x, y]) => (eu.sub ? 1e9 : Math.hypot(x - eu.x, y - eu.y));
      if (z.roubou && !z.foram && d(aqui) > 1900) { z.foram = 1; poePovo(); }
      else if (!z.foram && la !== z.parada && d(aqui) > 2600 && d(PARADAS_POVO[la]) > 2600) { z.parada = la; poePovo(); }
      if (naAreia()) for (const l of [N.perdida, N.abandonado, N.osso]) if (perto(l, 760)) C.descobre(l.x, l.y);   // o papel só guarda os lugares
    }
    if (!naAreia()) return;
    for (const p of G.pegadas) p.t += dt * 2.6;   // aqui a pegada dura um terço do tempo
    C.apagaRastros(dt * 0.004);
    if (eu.correndo && !C.pisaMacio() && !Z().foram && !magoados() && (avisaT -= dt) < 0 && dist(zaira, eu) < 620) { avisaT = 9; balao([zaira, uba, tome][R() * 3 | 0], ['Devagar.', 'Anda. Só anda.', 'Pé leve!'][R() * 3 | 0], 2, 0); }
  }
  const semMapa = () => naAreia();
  const sombra = () => (!eu.sub && Math.abs(eu.x - N.osso.x - 200) < 620 && eu.y > N.osso.y - 190 && eu.y < N.osso.y + 210 ? 0.3 : 1);   // debaixo do osso faz sombra

  // ---------- usar ----------
  const ROTULO = { dunaV: c => (c.duna === 'ferro' ? 'Quebrar ' : 'Revirar ') + NOME[c.duna], estacaD: () => 'Olhar a estaca', pocoD: () => 'Olhar dentro do poço', ossoD: () => 'Olhar o osso', fardoD: () => 'Mexer nos fardos deles', livroD: () => 'Ler o livro do balcão', latasD: () => 'Revirar as latas', camaD: () => 'Dormir' };
  const rotulo = c => (c.usa === 'entrar' && c.casa === 'postoD' ? (Z().areia ? 'Cavar a areia da porta' : 'Entrar no posto') : c.usa === 'sair' && c.casa === 'postoD' ? 'Sair para a areia' : ROTULO[c.usa] ? ROTULO[c.usa](c) : null);
  const FAZ = { dunaV: revira, estacaD: estaca, pocoD: poco, ossoD: osso, fardoD: fardo, livroD: livro, latasD: latas, camaD: () => C.dormir(true) };
  function usa(c) { if (c.usa === 'entrar' && c.casa === 'postoD') { porta(c); return true; } const f = FAZ[c.usa]; if (!f) return false; f(c); return true; }
  const boato = () => { const z = Z(), l = [['No Mar de Dunas o mapa não adianta. O papel fica certo e o chão é que está errado.'], ['Tem um povo de pano azul que nunca dorme duas noites no mesmo lugar. Compram ferro do céu. Pagam bem.'], ['Se for às dunas, não corra. Não me pergunte. Só não corra.'], ['A Guilda jura que nunca teve rota pelas dunas. Jura rápido demais.']];
    if (z.pego) l.push(['Apareceu alguém cuspido na beira das dunas, dizem. Cheio de areia até nos bolsos.']); if (z.foram) l.push(['O povo do pano azul não vende mais para ninguém de fora. Alguém mexeu no que não devia.']); return l[R() * l.length | 0]; };

  // ---------- desenho ----------
  // uma duna pequena, coluna por coluna: a crista clara, a barriga da cor da areia e a sombra do outro lado
  function monte(g, x, y, L, H, a = 1, passo = 3) {
    x = Math.round(x); y = Math.round(y); g.globalAlpha = a; const topo = [], sombra = [], n = Math.round(L / passo);
    for (let i = -n; i <= n; i++) { const u = i / n, k = (1 - u * u) ** 1.4 * (0.9 + 0.1 * Math.sin(i * 0.33 + x * 0.004)); topo.push(Math.round(H * k)); sombra.push(Math.round(H * 0.42 * (1 - (u * 0.94 - 0.1) ** 2) ** 2)); }
    for (const [cor, f] of [[AREIA[3], (t, s) => [-t, t + s * 0.5]], [AREIA[5], t => [-t, Math.max(2, t * 0.3)]], [AREIA[1], (t, s) => [-t * 0.3, s * 0.9]]]) { g.fillStyle = cor; for (let i = 0; i < topo.length; i++) { if (topo[i] < 2) continue; const [q, h] = f(topo[i], sombra[i]); g.fillRect(x + (i - n) * passo, y + Math.round(q), passo, Math.max(1, Math.round(h))); } }
    g.globalAlpha = 1;
  }
  function desenhaChao(g) {   // a areia que anda, embaixo de todo mundo
    if (eu.sub || B.fase === 'longe') return;
    for (const r of B.rastro) { const k = 1 - r.t / 5; if (k > 0) monte(g, r.x, r.y, 50 + 34 * k, 6 + 9 * k, 0.4 * k, 6); }
    const k = B.fase === 'sobe' ? 1 + 0.35 * Math.sin(B.t * 40) * B.t : B.fase === 'vem' ? 1 : B.fase === 'passa' ? 0.8 : 0.45 + 0.45 * B.at; monte(g, B.x, B.y, 150 * k, 46 * k);
  }
  // o lombo entra na fila de desenho com as pessoas e as peças; a versão nítida é pedida desde a ronda, para já estar pronta quando ele sair
  const PECA = { tipo: 'peca', nome: 'lombo_duna', get img() { return LOMBO.img; }, get x() { return B.x; }, get y() { return B.y; } }, FILA = { duna: 'lombo', x: 0, y: 0 };
  const solta = () => (eu.sub || B.fase === 'longe' ? null : PECA), lombo = () => (eu.sub || B.fase !== 'passa' || !LOMBO.img ? null : Object.assign(FILA, { x: B.x, y: B.y + 30 }));
  function desenha(g) {   // só o pedaço que sai da areia, com o monte na frente tapando o corte
    const im = LOMBO.img, w = im.width, alto = Math.min(im.height, Math.round(im.height * 0.72 * Math.sin(Math.min(1, B.t / 1.9) * Math.PI))); if (alto < 4) return;
    const N = C.nitida(im), d = N ? N.d : 1; g.drawImage(N ? N.img : im, 0, 0, w * d, alto * d, Math.round(B.x - w / 2), Math.round(B.y + 12) - alto, w, alto);
    monte(g, B.x, B.y + 30, w * 0.56, 46);
  }
  function desenhaCeu(g, ox, oy, VW, VH) {   // de noite a fogueira do povo aparece de longe, como um calor na beira da tela
    if (Z().foram || !naAreia() || !C.escuro()) return;
    const [x, y] = PARADAS_POVO[Z().parada], dx = x - ox - VW / 2, dy = y - oy - VH / 2, d = Math.hypot(dx, dy); if (d > 9000 || Math.abs(dx) < VW / 2 && Math.abs(dy) < VH / 2) return;
    const k = Math.min(VW / 2 / Math.abs(dx || 1), VH / 2 / Math.abs(dy || 1)), px = VW / 2 + dx * k, py = VH / 2 + dy * k, r = 210 * (1.15 - d / 11000), a = 0.34 * (1 - d / 9800) * (0.9 + 0.1 * Math.sin(G.t * 7));
    const gr = g.createRadialGradient(px, py, 0, px, py, r); gr.addColorStop(0, `rgba(255,150,60,${a})`); gr.addColorStop(1, 'rgba(255,120,40,0)'); g.fillStyle = gr; g.fillRect(px - r, py - r, r * 2, r * 2);
  }
  return { comeca, dia, vento, passo, fala, usa, rotulo, boato, noChao, semMapa, sombra, desenha, desenhaChao, desenhaCeu, solta, lombo, mostra, poePovo, naPedra, magoados, B, COISAS, povo, bichos, BARRACAS, zaira, sadi, mirra, uba, tome, nur };
}
