// Rahal, mini jogo: rivais com nome. Um bandido ou soldado qualquer que te derruba pode virar alguém: ganha apelido pelo
// jeito que venceu, fica com o que tomou de você e volta outro dia. No máximo três vivos. Ele cresce por ter vencido, nunca
// pelo seu nível, e tem teto (menos vida e menos manha do que qualquer chefe). Quem fugiu de você com um risco no rosto
// ("Riscado", que era do donos.js) entra aqui também. Só um aparece por vez, usando os três corpos do fim da lista de
// donos.js (papel 'marcado' e 'comparsa'). Estado: G.riv = { l: fichas, visita, prox, nasceu, novas }.
const NOMES = ['Genésio', 'Leôncio', 'Bastião', 'Crispim', 'Damião', 'Eliseu', 'Faustino', 'Galdino', 'Jacinto', 'Laerte', 'Honorato', 'Zeferino', 'Ovídio'];
const APELIDO = {   // pelo jeito que venceu
  flecha: ['Olho-Longo', 'Assobio'], costas: ['Meia-Sombra', 'Passo-Mole'], aberto: ['Quebra-Guarda', 'Sem-Aviso'], muitos: ['Três-Mãos', 'Junta-Gente'], noite: ['Meia-Noite', 'Coruja'],
  lamina: ['Navalha', 'Meia-Lua'], clava: ['Racha-Pedra', 'Bigorna'], lanca: ['Espeto', 'Ferrão'], arco: ['Olho-Longo', 'Assobio'], fuga: ['Meia-Orelha', 'Cara-Rachada', 'Três-Dedos'],
};
const COMO = { flecha: 'com uma flecha', costas: 'pelas costas', aberto: 'num golpe só, com a sua guarda aberta', muitos: 'com ajuda, mas essa parte ele pula', noite: 'no escuro', lamina: 'cara a cara, na lâmina', clava: 'numa pancada', lanca: 'na ponta da lança', arco: 'de longe' };
const SOLDADO = new Set(['quartel', 'patrulha']), BANDO = new Set([null, 'estrada', 'pedagio', 'covil', 'raspagem']);
const COMUNS = new Set(['bandido', 'vigia', 'Correntes', 'Raspador', 'Soldado do Forte', 'Patrulha do Forte', 'Caçador das Correntes', 'Patrulha das Correntes']);   // quem já tem nome não precisa de outro
const MAXIMO = 3;

export function criaRivais(C) {
  const { G, eu, R, dist, entre, balao, abreFala, escolhas, aviso, naTela, marcado, comparsas, poupado, bandidos } = C;
  const V = () => G.riv, trio = [marcado, ...comparsas], ficha = () => V() && V().visita ? V().l.find(r => r.id === V().visita.id) || null : null;
  const um = l => l[R() * l.length | 0], cap = s => s[0].toUpperCase() + s.slice(1);
  let T = 0;

  function comeca(d) {
    G.riv = { l: [], visita: null, prox: 0, nasceu: -9, n: 0, novas: [], ...(d ? JSON.parse(JSON.stringify(d)) : {}) }; T = 0;
    // o save de antes guardava em donos quem tinha fugido
    const D = G.donos, velhos = [...(D.volta && !D.volta.deu ? [{ ...D.volta, volta: G.dia + 1 }] : []), ...(D.fugidos || [])]; delete D.volta; delete D.fugidos;
    for (const f of velhos) if (V().l.length < MAXIMO) fugido(f.arma, f.jeito, f.volta, f.vezes);
    poupado.oculto = true;
    const v = V().visita, r = ficha();
    largaTudo();
    if (v && r && v.preso) { veste(r); C.ergue(marcado, eu.x + 50, eu.y + 20); for (const b of comparsas) C.sai(b); marcado.sub = !!eu.sub; C.prende(marcado, v.preso === 1, true); return; }   // ia amarrado na sua frente: continua indo
    for (const b of trio) { if (b.algemado) b.algemado = false; b.rendido = false; C.sai(b); }
    if (v) { if (r && !v.deu) r.volta = G.dia + 1; V().visita = null; }   // no meio de um encontro: ele recomeça outra hora
  }
  // o que era seu nunca se perde: se ninguém revistou, fica na areia
  function largaTudo() {
    if (marcado.caido && !marcado.oculto && !marcado.revistado) { for (const [i, it] of (marcado.leva || []).entries()) C.largaChao(it.id, it.q || 1, it, marcado.x - 24 + i * 22, marcado.y + 14); if (marcado.bolso) C.largaChao('cunha', marcado.bolso, null, marcado.x + 30, marcado.y + 10); }
    marcado.leva = []; marcado.bolso = 0;
  }

  // ---------- nascer ----------
  const novoNome = () => { const usados = new Set(V().l.map(r => r.nome.split(' ')[0])); const l = NOMES.filter(n => !usados.has(n)); return l[(V().n * 5 + (R() * 3 | 0)) % l.length]; };
  function comoVenceu(por) {
    const u = eu.ultimo && G.t - eu.ultimo.t < 30 ? eu.ultimo : null, quantos = bandidos.filter(b => !b.caido && !b.oculto && b.ia === 'luta' && dist(b, eu) < 600).length;
    return u && u.arma === 'flecha' ? 'flecha' : u && u.costas ? 'costas' : quantos >= 3 ? 'muitos' : u && u.aberto ? 'aberto' : C.noite() ? 'noite' : C.classe(por);
  }
  function base(r) { V().n++; V().l.push({ id: V().n, venceu: 0, perdeu: 0, poupado: 0, falhas: 0, cunhas: 0, leva: [], arma: null, minha: false, feriu: null, ditas: [], jeito: 'raiva', origem: 'bandido', ...r }); return V().l[V().l.length - 1]; }
  function fugido(arma, jeito, volta, vezes = 0) {
    const primeiro = !V().risc && jeito !== 'grato'; if (primeiro) V().risc = 1;
    return base({ nome: primeiro ? 'Riscado' : novoNome() + ' ' + um(APELIDO.fuga), arte: primeiro ? 'riscado' : um(['bandido1', 'bandido2', 'bandido3']), armaId: arma || 'sabre', roupa: { tronco: 'jaqueta', pernas: 'calca' }, jeito, volta, falhas: vezes, fugiu: true, dia: G.dia });
  }
  // alguém correu de você, sangrando, e você deixou (chamado pelo donos.js)
  function escapou(b) {
    if (V().l.length >= MAXIMO || V().l.filter(r => r.fugiu).length >= 2) return;
    fugido(C.armaDe0(b), R() < 0.35 + Math.max(0, G.rep.bandidos) * 0.4 ? 'grato' : 'raiva', G.dia + 2 + (R() * 3 | 0));
  }
  const serve = b => b && b.inimigo && !b.fera && !b.chefe && !b.boss && !b.cacado && !b.procurado && (!b.papel || SOLDADO.has(b.grupo)) && COMUNS.has(b.nome) && !b.cobra && !b.maquina && !b.duna && !b.folha0 && (BANDO.has(b.grupo) || SOLDADO.has(b.grupo));
  // caiu na mão de alguém: b é quem deu o último golpe. Devolve a frase a mais da mensagem da queda, ou ''
  function derrubou(b, levou = 0) {
    if (!V() || !b) return '';
    if (trio.includes(b)) return denovo(levou);
    if (!serve(b) || b.caido || V().l.length >= MAXIMO || G.dia - V().nasceu < 2 && !V().ja) return '';
    const farda = SOLDADO.has(b.grupo);
    if (!V().ja && R() > (farda ? 0.35 : V().l.length ? 0.5 : 0.8)) return '';
    const como = comoVenceu(b), leva = farda ? [] : (b.leva || []).splice(0), arma = leva.find(it => C.serveArma(it.id));
    const r = base({ nome: novoNome() + ' ' + um(APELIDO[como] || APELIDO.lamina), arte: b.arte || b.arte0, armaId: C.armaDe0(b), roupa: Object.fromEntries(['tronco', 'cabeca', 'pernas'].filter(k => b.corpo.eq[k]).map(k => [k, b.corpo.eq[k].id])),
      origem: b.grupo === 'quartel' ? 'soldado' : farda ? 'correntes' : 'bandido', venceu: 1, como, mascara: C.mascara(), feriu: b.feriuPor || null, cunhas: Math.round(levou / 2), dia: G.dia, volta: G.dia + 3 + (R() * 3 | 0) });
    if (arma) { r.arma = C.serIt(arma); r.minha = true; leva.splice(leva.indexOf(arma), 1); }
    r.leva = leva.map(C.serIt); V().nasceu = G.dia; V().ja = 0;
    if (!farda) C.sai(b);   // o lugar dele no bando fica para outro: ele agora anda por conta própria
    noticia('virou', r); C.lembra(r.nome + ' me derrubou ' + COMO[como].replace(/, mas essa.*/, ' de outros') + '.' + (arma ? ' Ficou com a minha ' + C.nomeIt(arma).toLowerCase() + '.' : ''));
    const tem = [...(arma ? [arma] : []), ...leva].map(it => C.nomeIt(it).toLowerCase());
    return (tem.length ? ' Um deles ficou com: ' + tem.join(' e ') + '.' : '') + ' Antes de ir embora, ele disse o próprio nome bem alto, para os outros ouvirem: ' + r.nome + '.';
  }
  // o rival venceu outra vez: cresce, até o teto
  function denovo(levou) {
    const r = ficha(); if (!r) return '';
    const v = V().visita; r.venceu++; r.como = marcado.caido ? 'muitos' : comoVenceu(marcado); r.mascara = C.mascara(); r.feriu = v.feriu || r.feriu; r.cunhas += Math.round(levou / 2); r.poupado = 0; r.jeito = 'raiva';
    const novas = [...(marcado.leva || []).slice(r.leva.length), ...comparsas.flatMap(b => b.leva || [])];
    for (const it of novas) { if (C.serveArma(it.id) && !r.minha) { r.arma = C.serIt(it); r.minha = true; } else r.leva.push(C.serIt(it)); }
    r.volta = G.dia + 5 + (R() * 4 | 0); marcado.leva = []; marcado.bolso = 0; fecha(); noticia('cresceu', r);
    C.lembra(r.nome + ' me derrubou de novo.');
    return ' ' + r.nome + (novas.length ? ' levou também: ' + novas.map(it => C.nomeIt(it).toLowerCase()).join(' e ') + '.' : ' foi embora rindo.');
  }

  // ---------- a visita ----------
  function veste(r) {
    const eq = marcado.corpo.eq; for (const k of ['tronco', 'cabeca', 'pernas', 'pes']) eq[k] = r.roupa && r.roupa[k] ? C.novoItem(r.roupa[k]) : null;
    eq.arma1 = r.arma ? C.desIt(r.arma) : C.sorteia(r.armaId || 'espada', r.venceu >= 2 ? 2 : 1);
    Object.assign(marcado, { nome: r.nome, arte0: r.arte, arte: r.arte, cicatriz: !!r.fugiu, vidaMax: Math.min(2, (r.fugiu ? 1.6 : 1.35) + 0.2 * Math.max(0, r.venceu - 1)), manha: r.fugiu || r.venceu >= 2 ? 2 : 1, rendido: false, leva: r.leva.map(C.desIt), bolso: r.cunhas });
    marcado.equilMax = Math.min(1.6, 1.15 + 0.15 * r.venceu);
  }
  const fora = p => ({ x: p.x + (p.x - eu.x) / (dist(p, eu) || 1) * 2600, y: p.y + (p.y - eu.y) / (dist(p, eu) || 1) * 1800 });
  function vaiEmbora(b) { if (b.caido || b.oculto) return; Object.assign(b, { ia: 'foge', casa: fora(b), rendido: false, agachado: false, alvoLuta: null, irritado: false, cansou: G.t + 60, raiva: 0 }); if (eu.trava === b) eu.trava = null; }
  function fecha(espera = 3 + (R() * 3 | 0)) { largaTudo(); for (const b of trio) { b.rendido = false; b.agachado = false; b.ajuda = false; if (b !== marcado) b.leva = []; C.sai(b); } V().visita = null; V().prox = G.dia + espera; }
  const tirou = r => { const i = V().l.indexOf(r); if (i >= 0) V().l.splice(i, 1); };
  function visita(ja = false) {
    if (V().visita) return;
    const l = V().l.filter(r => G.dia >= r.volta && (r.jeito !== 'ajuda' || G.dia >= r.volta + 7)); if (!l.length || !ja && (G.dia < V().prox || R() > 0.02) || !C.podeVir()) return;
    const r = l.sort((a, b) => a.volta - b.volta)[0], paz = r.jeito === 'grato' || r.jeito === 'ajuda', p = C.lugarAberto(eu, paz ? 900 : 1000, paz ? 1100 : 1250); if (!p || naTela(p)) return;
    V().visita = { id: r.id, tipo: paz ? 'grato' : r.jeito, dia: G.dia };
    if (paz) return void Object.assign(poupado, { nome: r.poupado ? r.nome : 'Um rosto conhecido', arte: r.arte, oculto: false, sub: false, x: p.x, y: p.y, vx: 0, vy: 0 });
    veste(r); const n = r.jeito === 'trai' ? 2 : Math.min(2, Math.max(1, r.venceu));
    [marcado, ...comparsas.slice(0, n)].forEach((b, k) => { C.ergue(b, p.x + k * 70, p.y + k * 34); b.irritado = true; if (k) b.corpo.eq.arma1 = C.sorteia(C.armaDe0(b), 1); });
  }

  // o que ele diz ao te ver: o que ele lembra vem primeiro, e cada lembrança só serve uma vez
  function saudacao(r) {
    const m = C.mascara(), perto = k => C.companheiros().some(j => (j.nosso || (j.fera && 'cao')) === k && dist(j, eu) < 500), op = [
      r.jeito === 'trai' && ['trai', 'Você teve pena de mim. Eu nunca pedi.'], r.poupado && ['pena', 'Você me deixou de pé. Foi gentil. E foi um erro.'],
      r.minha && ['arma', 'Reconhece? Na minha mão ela pesa menos.'], r.venceu && r.mascara && !m && ['cara', 'Então é essa a cara que estava atrás do pano.'], !r.mascara && m && ['pano', 'Pode esconder a cara. Eu conheço o seu jeito de andar.'],
      r.feriu === 'joca' && perto('joca') && ['joca', 'E trouxe o chifrudo. Ele me deve um dente.'], r.feriu === 'joca2' && perto('joca2') && ['joca2', 'O carregador veio junto. Foi ele que me abriu a testa.'], r.feriu === 'cao' && perto('cao') && ['cao', 'Segura esse cachorro. Eu ainda manco por causa dele.'],
      r.origem === 'soldado' && ['farda', 'O Forte me deu uma fita pelo seu tombo. Quero a segunda.'], r.origem === 'correntes' && ['farda', 'A Arca pagou pelo seu tombo. Pelo segundo, paga dobrado.'],
      r.venceu > 1 && ['conta' + r.venceu, 'De novo na minha frente. Eu contei: com hoje, são ' + ['', '', 'três', 'quatro', 'cinco'][Math.min(4, r.venceu)] + '.'], r.como === 'costas' && ['costas', 'Da outra vez foi pelas costas. Hoje eu quero que você veja.'], r.como === 'flecha' && ['flecha', 'Fiquei com pena de gastar outra flecha. Vim de perto.'],
      r.perdeu && ['perdeu', 'Eu fugi uma vez. Todo mundo sabe. Hoje conserto isso.'], r.fugiu && ['cara2', 'Olha o que você fez na minha cara.'],
    ].filter(o => o && !r.ditas.includes(o[0]));
    if (op.length) { r.ditas.push(op[0][0]); return op[0][1]; }
    return um(r.fugiu ? ['Lembra de mim? Eu lembro.', 'Eu corri. Hoje não corro.', 'De novo você. De novo eu.'] : [r.nome.split(' ')[0] + '. Você devia ter guardado o nome.', 'De novo você. De novo eu.', 'Eu disse que voltava.']);
  }
  const some = r => { tirou(r); noticia('sumiu', r); };
  // o que ele faz depois de você deixar ir
  function destino(r, ajuda, trai) {
    const s = R(); r.poupado++; r.leva = []; r.cunhas = 0; r.perdeu++;
    if (s < ajuda) Object.assign(r, { jeito: 'ajuda', volta: G.dia + 1 }); else if (s < ajuda + trai) Object.assign(r, { jeito: 'trai', volta: G.dia + 4 + (R() * 4 | 0) }); else some(r);
  }

  // perto de cair: corre, se entrega ou oferece um trato (uma vez por encontro). true = parou de lutar
  function perdendo(b) {
    const v = V().visita, r = ficha(); if (b !== marcado || !v || !r || v.pediu || eu.caido || G.evento) return false;
    if (b.estado !== 'livre' && b.estado !== 'dano') return false;
    v.pediu = 1; PROsabe(); const s = v.forca || (R() < (r.perdeu ? 0.2 : 0.38) ? 'foge' : R() < 0.55 ? 'rende' : 'trato');
    for (const c of comparsas) vaiEmbora(c);
    if (s === 'foge') { v.fugiu = 1; vaiEmbora(b); balao(b, um(['Hoje não. Hoje não!', 'Isso não acabou!']), 2.4, 0); return true; }
    Object.assign(b, { rendido: true, ia: 'rende', estado: 'livre', acao: null, bloqueando: false, agachado: s === 'rende', ifr: 1.2, sangra: 0, vx: 0, vy: 0, alvoLuta: null, vida: Math.max(b.vida, 0.12) }); v.pede = s; v.t = 0; if (eu.trava === b) eu.trava = null;
    C.som.nao(); balao(b, s === 'rende' ? 'Chega! Chega. Você venceu.' : 'Espera! Tenho uma coisa que vale mais que a minha cabeça!', 3.2, 0); return true;
  }
  const PROsabe = () => C.fato('rival');
  // parado, de mãos vazias, esperando você decidir
  function rendido(b, dt) {
    const v = V().visita; if (!v) { b.rendido = false; return; }
    b.ia = 'rende'; b.bloqueando = false; C.anda(b, 0, 0, dt); b.ang = C.angDe(eu.x - b.x, eu.y - b.y); b.dir = C.dirDe(b.ang); C.move(b, dt);
    if (!G.fala && !G.menu) v.t += dt;
    if (v.t > 45 || dist(b, eu) > 800 || eu.caido) { v.fugiu = 1; vaiEmbora(b); if (naTela(b)) balao(b, 'Então tá.', 1.8, 0); }
  }
  // bateram nele: rendido, volta a brigar e não pede de novo; de todo jeito, ele guarda quem foi
  function bateu(b, por) {
    if (b !== marcado) { if (por && por !== eu) b.feriuPor = por.nosso || (por.fera ? 'cao' : null) || b.feriuPor; return; }
    const v = V().visita; if (!v) return; if (por && por !== eu) v.feriu = por.nosso || (por.fera ? 'cao' : null) || v.feriu;
    if (v.tipo === 'socorro') { v.tipo = 'raiva'; v.pediu = 1; b.ajuda = false; const r = ficha(); if (r) r.jeito = 'raiva'; balao(b, 'Eu vim ajudar, seu...!', 2.4, 0); }
    if (b.rendido) { Object.assign(b, { rendido: false, agachado: false, ia: 'luta', viu: 1.2, irritado: true }); balao(b, 'De mãos vazias? É assim, então?', 2.4, 0); }
  }

  // ---------- a conversa com quem perdeu ----------
  function devolve(r) {
    const l = [...marcado.leva, ...(r.minha && marcado.corpo.eq.arma1 ? [marcado.corpo.eq.arma1] : [])]; for (const it of l) if (C.guardaIt(eu.corpo.grade, it) !== 0) C.largaChao(it.id, it.q || 1, it);
    if (marcado.bolso) eu.corpo.cunhas += marcado.bolso;
    if (r.minha) { marcado.corpo.eq.arma1 = null; r.minha = false; r.arma = null; }
    const nomes = l.map(it => C.nomeIt(it).toLowerCase()); if (marcado.bolso) nomes.push('umas cunhas'); marcado.leva = []; marcado.bolso = 0; r.leva = []; r.cunhas = 0; if (l.length) C.som.achou(); return nomes;
  }
  function larga(b) { b.rendido = false; b.revistado = true; V().visita.fugiu = 2; vaiEmbora(b); }   // 2: a ficha já está resolvida
  function fala() {
    const v = V().visita, r = ficha(), b = marcado; if (!v || !r) return;
    if (v.tipo === 'socorro') return falaSocorro(r);
    const seu = marcado.leva.length || r.minha || marcado.bolso, trapos = C.conta('algemas') ? 0 : 2;
    const deixa = (pouca) => { const n = devolve(r); larga(b); destino(r, pouca ? 0.15 : 0.45, pouca ? 0.35 : 0.2); C.fato('poupou'); C.lembra('Deixei ' + r.nome + ' ir embora.'); aviso((n.length ? 'De volta com você: ' + n.join(', ') + '. ' : '') + 'Ele vai sem olhar para trás.', 3.6); };
    const toma = () => { const n = devolve(r), a = b.corpo.eq.arma1; if (a) { if (C.guardaIt(eu.corpo.grade, a) !== 0) C.largaChao(a.id, 1, a); n.push(C.nomeIt(a).toLowerCase()); b.corpo.eq.arma1 = null; } const q = 5 + (R() * 5 | 0); eu.corpo.cunhas += q; C.som.moeda(); larga(b); destino(r, 0, 0.55); r.arma = null; aviso('Você fica com tudo: ' + [...n, 'as cunhas dele'].join(', ') + '. Ele vai embora de mãos vazias.', 4); };
    const acaba = () => { devolve(r); b.rendido = false; b.revistado = false; C.fato('executou'); C.derruba(b, eu); };
    const amarra = () => { const n = devolve(r); if (trapos) C.tira('trapos', 2); b.rendido = false; v.preso = trapos ? 2 : 1; C.prende(b, !trapos); aviso((n.length ? 'De volta com você: ' + n.join(', ') + '. ' : '') + 'Ele anda na sua frente, de mãos atadas. A Ferrugem e o portal do Ponto Final recebem gente assim.', 4.6); };
    const nunca = { txt: 'Ainda não sei', f: () => {} };
    const op = [{ txt: 'Deixar ir', f: () => deixa(false) }, { txt: 'Tomar tudo e deixar ir', f: toma },
      { txt: 'Atar as mãos e levar para a Ferrugem', off: !!trapos && C.conta('trapos') < 2, porque: 'Precisa de algemas ou de dois trapos.', f: amarra }, { txt: 'Acabar com ele', f: acaba }];
    if (v.pede === 'trato') return abreFala(r.nome, [seu ? 'Eu devolvo o que é seu. Tudo.' : 'Você me deixa ir, e eu te conto uma coisa.', C.temCofre() ? 'E digo onde um homem enterrou um cofre e morreu antes de voltar. Só eu sei.' : 'E dou o que eu tenho no bolso. Dezoito cunhas. Contei hoje cedo.'], () => escolhas(r.nome, [
      { txt: 'Aceitar o trato', f: () => { if (!C.mostraCofre()) { eu.corpo.cunhas += 18; C.som.moeda(); } deixa(true); } }, ...op.slice(1), nunca]));
    abreFala(r.nome, [um(['Larguei. Olha, larguei.', 'Tá bom. Tá bom! Você bate melhor do que contam.']), seu ? 'O que é seu está aqui. Só não me deixa para os urubus.' : 'Não me deixa para os urubus.'], () => escolhas(r.nome, [...op, nunca]));
  }
  function entrega(b, gd) {   // chegou no guarda, com ele andando na frente
    const r = ficha(), paga = 18 + 8 * Math.min(3, r ? r.venceu : 1), nome = b.nome; if (r) { tirou(r); noticia('preso', r); }
    fecha(); eu.corpo.cunhas += paga; C.mudaFama('ferrugem', 0.1); C.som.moeda(); C.lembra('Entreguei ' + nome + ' aos guardas.');
    abreFala(gd ? gd.nome : 'Guarda da Ferrugem', [nome + ', é? Esse aí contava no fogo que tinha derrubado você.', 'Agora conta para a parede. Toma, pelo trabalho.']);
  }

  // ---------- a ajuda: uma vez, quando você está perdendo ----------
  function socorro() {
    if (V().visita || eu.sub || eu.caido || G.evento || eu.vida > 0.4 || eu.vida <= 0) return;
    const r = V().l.find(r => r.jeito === 'ajuda' && G.dia >= r.volta); if (!r) return;
    const l = bandidos.filter(b => !b.caido && !b.oculto && b.ia === 'luta' && !b.sub && dist(b, eu) < 700); if (!l.length || l.some(b => b.chefe || !BANDO.has(b.grupo))) return;
    const [w] = C.vista(), lado = l[0].x > eu.x ? -1 : 1, x = eu.x + lado * (w / 2 + 230), y = eu.y + entre(-60, 60); if (naTela({ x, y }) || C.barra(x, y)) return;
    veste(r); C.ergue(marcado, x, y); Object.assign(marcado, { ajuda: true, irritado: false }); V().visita = { id: r.id, tipo: 'socorro', dia: G.dia, t: 0 };
  }
  function ajudando(b, dt) {   // vem correndo, grita, e os outros largam a briga
    const v = V().visita; if (!v || v.tipo !== 'socorro') { b.ajuda = false; return; }
    const dx = eu.x - b.x, dy = eu.y - b.y, d = Math.hypot(dx, dy); b.ia = 'ajuda'; b.bloqueando = false;
    if (d > (v.gritou ? 120 : 330)) C.anda(b, dx / d * (v.gritou ? 90 : 215), dy / d * (v.gritou ? 70 : 168), dt); else { C.anda(b, 0, 0, dt); b.ang = C.angDe(dx, dy); b.dir = C.dirDe(b.ang); }
    C.move(b, dt);
    if (!v.gritou && d < 430) {
      v.gritou = 1; v.t = 0; balao(b, 'LARGA! Esse aí é meu!', 2.8, 0); C.som.alerta();
      const l = bandidos.filter(o => o !== b && !o.caido && !o.oculto && !o.chefe && o.ia === 'luta' && BANDO.has(o.grupo) && dist(o, eu) < 1000);
      l.forEach((o, i) => { Object.assign(o, { ia: 'foge', bloqueando: false, alvoLuta: null, raiva: 0, irritado: false, cansou: G.t + 40 }); if (o.grupo || o.papel) o.casa = fora(o); if (!i) balao(o, 'É o ' + b.nome.split(' ')[0] + '. Deixa, deixa.', 2.6, 1.1); });
    }
    if (v.gritou && !G.fala && !G.menu) v.t += dt; if (v.gritou && (v.t > 40 || dist(b, eu) > 900)) { b.ajuda = false; v.fugiu = 2; const r = ficha(); if (r) tirou(r); vaiEmbora(b); }
  }
  function falaSocorro(r) {
    const it = um([['trapos', 3], ['tala', 1], ['carneAssada', 2]]); abreFala(r.nome, ['Não se acostuma.', 'Você me deixou de pé uma vez. Agora ninguém deve nada a ninguém.', 'Toma. Amarra isso antes que os urubus vejam.'], () => {
      C.guarda(it[0], it[1]); C.som.achou(); tirou(r); noticia('ajudou', r); C.lembra(r.nome + ' apareceu quando eu estava caindo. Estamos quites.'); marcado.ajuda = false; V().visita.fugiu = 2; vaiEmbora(marcado); });
  }
  // veio só agradecer, com as mãos à vista
  function falaPoupado() {
    const v = V().visita || {}, r = ficha(); if (v.deu || !r) return abreFala(poupado.nome, ['Era só isso. Vai pela sombra.']);
    abreFala(poupado.nome, ['Abaixa a mão. Eu não vim brigar.', r.poupado ? 'Outro dia você podia ter acabado comigo, e não acabou. Fiquei pensando nisso a noite inteira.' : 'Outro dia eu corri de você, sangrando, e você não veio atrás. Fiquei pensando nisso a noite inteira.', 'Larguei o bando. Toma. Não é muito.'], () => {
      v.deu = 1; tirou(r); const it = um([['carneAssada', 2], ['tala', 1], ['trapos', 3]]); C.guarda(it[0], it[1]); eu.corpo.cunhas += 6; C.som.achou(); abreFala(poupado.nome, C.boatoDonos() || ['E não anda de noite perto do acampamento. De madrugada, sim: aí todo mundo dorme.']);
    });
  }

  // ---------- a cada passo ----------
  function caiu(o) {
    if (o !== marcado) return; const v = V().visita, r = ficha(); if (!v || !r) return;
    if (r.minha && o.corpo.eq.arma1) { (o.leva = o.leva || []).push(o.corpo.eq.arma1); o.corpo.eq.arma1 = null; }
    v.caiu = 1; tirou(r); noticia('caiu', r); PROsabe(); C.lembra(r.nome + ' não volta mais.'); o.rendido = o.ajuda = o.agachado = false; G.lento = Math.max(G.lento || 0, 0.6); for (const c of comparsas) vaiEmbora(c);
  }
  function passo(dt) {
    if (!V() || !G.donos) return;
    T -= dt; if (T > 0) return; T = 0.5; const v = V().visita;
    if (!v) { socorro(); visita(); return; }
    const b = marcado, r = ficha(), d = dist(b, eu), vivos = trio.filter(c => !c.caido && !c.oculto);
    if (v.tipo === 'grato') { if (!naTela(poupado) && (v.deu || dist(poupado, eu) > 2600 || G.dia > v.dia)) { poupado.oculto = true; if (r && !v.deu) r.volta = G.dia + 2; V().visita = null; V().prox = G.dia + 2; } return; }
    if (v.preso) { if (!b.algemado) { if (r) { r.jeito = 'raiva'; r.perdeu++; r.volta = G.dia + 4; } fecha(); } return; }   // sumiu com as mãos atadas e tudo
    if (v.caiu) { if (!naTela(b) && (d > 900 || G.dia > v.dia || b.oculto) && !vivos.some(naTela)) fecha(); return; }
    if (v.fugiu) { if (!vivos.some(naTela)) { if (r && v.fugiu === 1) { r.perdeu++; r.volta = G.dia + 4 + (R() * 4 | 0); r.leva = b.leva.map(C.serIt); r.cunhas = b.bolso; b.leva = []; b.bolso = 0; noticia('correu', r); } fecha(); } return; }
    if (b.rendido || v.tipo === 'socorro') return;
    if (!v.falou && d < 640 && naTela(b) && !b.caido) { v.falou = 1; balao(b, saudacao(r), 3.8, 0); }
    if (d < 520 && b.ia !== 'luta' && !eu.sub && !eu.caido && !G.evento) {
      for (const c of vivos) Object.assign(c, { ia: 'luta', viu: 1.4, irritado: true, raiva: G.t + 30 });
    } else if (b.ia !== 'luta') vivos.forEach((c, i) => { c.alvo = { x: eu.x + (i - 1) * 60, y: eu.y + 30 }; c.espera = 9; c.casa = { x: c.x, y: c.y }; });
    if (!naTela(b) && (d > 3200 || eu.caido || G.dia > v.dia)) { if (++r.falhas >= 4) { r.leva.length || r.minha ? r.volta = G.dia + 6 : tirou(r); } else r.volta = G.dia + 4 + (R() * 4 | 0); b.leva = []; b.bolso = 0; fecha(); }   // te perdeu: guarda a raiva para outro dia
  }
  function pula() { if (V() && V().visita && !marcado.caido && marcado.ia === 'luta') marcado.ia = 'ronda'; }

  // ---------- o que se fala ----------
  function noticia(tipo, r) { V().novas = [{ d: G.dia, tipo, nome: r.nome, como: r.como, n: r.venceu, origem: r.origem }, ...V().novas.filter(n => n.nome !== r.nome)].slice(0, 4); }
  function boato() {
    const l = V().novas.filter(n => G.dia - n.d < 10); if (!l.length) return null; const n = um(l), N = n.nome;
    return { virou: ['Tem um tal de ' + N + (n.origem === 'soldado' ? ', do Forte,' : '') + ' contando que derrubou você ' + (COMO[n.como] || 'sozinho') + '.', 'Cada noite que ele conta, você fica maior e ele também.'],
      cresceu: ['O ' + N + ' paga a rodada agora. ' + (n.n > 2 ? 'Diz que você já virou costume.' : 'Diz que com você já são duas.'), 'Tem gente andando atrás dele. Gente que não andava com ninguém.'],
      correu: ['Viram o ' + N + ' correndo, sem chapéu e sem história.', 'Ele disse que tropeçou. Ninguém perguntou em quem.'], caiu: ['O ' + N + ' não apareceu para contar a história dele ontem. Nem antes de ontem.', 'O fogo ficou mais quieto.'],
      sumiu: ['O ' + N + ' vendeu a arma e foi para o norte. Disse que ia plantar.', 'Plantar o quê, ninguém sabe.'], preso: ['O ' + N + ' está atrás de grade. Conta a mesma história, só que para a parede.'], ajudou: ['Dizem que o ' + N + ' brigou do seu lado. Depois do que ele falava de você!', 'Vai entender esse povo.'] }[n.tipo] || null;
  }
  const interativos = () => { const v = V() && V().visita, b = marcado; return !v || b.oculto || b.caido || eu.sub || !(b.rendido || b.ajuda && v.gritou) ? [] : [{ x: b.x, y: b.y, usa: 'rival', alcance: 135, ref: b }]; };
  const rotulo = c => (c.usa === 'rival' ? 'Falar com o ' + c.ref.nome : null);
  function usa(c) { if (c.usa !== 'rival') return false; fala(); return true; }
  return { comeca, passo, pula, visita, derrubou, escapou, perdendo, rendido, ajudando, bateu, caiu, entrega, socorro, falaPoupado, fala, boato, interativos, rotulo, usa, ficha, fugido, saudacao, marcado, comparsas, poupado, trio };
}
