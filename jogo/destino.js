// Rahal, mini MVP: v61, o que cada queda deixa. Três coisas que andam juntas:
// 1) quem derrubou você decide o que acontece depois (as Correntes prendem; bandido rouba; bicho e calor largam onde caiu);
// 2) a pior ferida fica grave (não sara sozinha tão cedo) e deixa cicatriz no corpo;
// 3) o diário lembra dos dias, em vez de dizer o que fazer.
// Tudo o que precisa ir para o save fica em G.dest e G.lemb.
import { LUGAR, TUNEL } from './mundo.js?v=95';
import { ITENS, novaGrade, guardaIt, trocaMochila, novoItem } from './itens.js?v=95';

const W = LUGAR.raspagem;
const CELA = {
  tuneis: { x: 34420, y: 131010, sub: true, bau: [34190, 130985], fora: { x: TUNEL.boca.x, y: TUNEL.boca.y + 160 }, espera: { x: TUNEL.boca.x + 330, y: TUNEL.boca.y + 330 }, nome: 'nos túneis da Estação Velha' },
  raspagem: { x: W.x + 520, y: W.y - 160, sub: false, bau: [W.x + 700, W.y - 150], fora: { x: W.x - 900, y: W.y + 1300 }, espera: { x: W.x - 700, y: W.y + 1100 }, nome: 'na Raspagem' },
};
const PARTES = ['cabeca', 'tronco', 'braco', 'pernas'], PISO = { cabeca: 0.45, tronco: 0.5, braco: 0.5, pernas: 0.5 };
const NOME_MARCA = { rosto: 'No rosto', tronco: 'No peito', braco: 'No braço', perna_e: 'Na perna esquerda', perna_d: 'Na perna direita' };
const DE_QUEM = { bandido: 'de um bandido', bicho: 'de um bicho', casco: 'de um Casco selvagem', quartel: 'dos soldados do Forte', arca: 'da guarda da Arca', serra: 'dos serradores', correntes: 'das Correntes', corpo: 'de um tombo feio' };

export function criaDestino(C) {
  const { G, M, IMG, eu, dist, entre, som, aviso, balao, abreFala, escolhas, guarda, tem, tira } = C;
  const sorte = { v: null }, R = () => sorte.v ?? C.R();   // v: dado marcado, só para os testes
  const D = () => G.dest, preso = () => G.dest && G.dest.preso;
  const agora = () => G.dia + G.min / 1440;
  // as peças: a jaula vazia do salão, a da Raspagem (que já existia) e o baú dos guardas perto de cada uma
  const jaulas = M.jaulasEu;
  const baus = M.bausEu;

  function comeca(d) {
    G.dest = { preso: null, bau: null, grave: {}, marcas: [], esperam: null, ...(d ? JSON.parse(JSON.stringify(d)) : {}) };
    if (G.dest.bau) G.dest.bau.grade = C.desGrade(d.bau.grade);
    G.dest.junta = {}; for (const k in (d && d.junta) || {}) G.dest.junta[k] = { dia: d.junta[k].dia, grade: C.desGrade(d.junta[k].grade) };
    for (const k in jaulas) jaulas[k].img = preso() && preso().onde !== k || !preso() ? IMG.jaula_aberta : IMG.jaula;
    if (preso()) entra();
  }
  const dados = () => ({ ...G.dest, bau: G.dest.bau && { onde: G.dest.bau.onde, maos: G.dest.bau.maos || null, grade: C.serGrade(G.dest.bau.grade) }, junta: Object.fromEntries(Object.entries(G.dest.junta || {}).map(([k, j]) => [k, { dia: j.dia, grade: C.serGrade(j.grade) }])) });

  // ---------- a ferida grave e a cicatriz ----------
  function marca(por) {
    const f = eu.ferida, pior = PARTES.slice().sort((a, b) => (f[b] || 0) - (f[a] || 0))[0], maq = C.maquina();
    if (f[pior] < 0.55 || D().grave[pior]) return '';
    D().grave[pior] = agora();
    const lugar = pior === 'cabeca' ? 'rosto' : pior === 'tronco' || pior === 'braco' ? pior : f.lado === 'd' ? 'perna_d' : 'perna_e';
    const ja = D().marcas.find(m => m.l === lugar), txt = DE_QUEM[por] || DE_QUEM.corpo;
    if (ja) Object.assign(ja, { dia: G.dia, de: txt }); else D().marcas.push({ l: lugar, dia: G.dia, de: txt });
    lembra((maq ? 'Um amassado que não volta ao lugar: ' : 'Essa vai ficar marcada: ') + NOME_MARCA[lugar].toLowerCase() + ', ' + txt + '.');
    return ' ' + (maq ? { cabeca: 'A chapa da cabeça amassou fundo.', tronco: 'A chapa do peito rachou.', braco: 'O ombro soltou do encaixe.', pernas: 'O joelho saiu do eixo.' } : { cabeca: 'O corte na cabeça é fundo.', tronco: 'Tem costela quebrada aí.', braco: 'O braço está quebrado.', pernas: 'A perna não ficou boa.' })[pior] + (maq ? ' Isso pede kit de reparo.' : ' Isso pede mão de quem sabe.');
  }
  function saraTempo() {
    const g = D().grave;
    for (const k of PARTES) if (g[k]) {
      const dias = (eu.tala && k === (eu.tala === 'braco' ? 'braco' : 'pernas') ? 4 : 8) * (C.sabe('cura', 3) ? 0.5 : 1);
      if (agora() - g[k] >= dias) { delete g[k]; aviso(C.maquina() ? 'A peça assentou sozinha. Torta, mas firme.' : 'Hoje dói menos. O pior fechou sozinho, do jeito dele.', 3.5); }
      else if (!(eu.ferida[k] >= PISO[k])) eu.ferida[k] = PISO[k];
    }
  }
  const cura = k => { if (k) delete D().grave[k]; else D().grave = {}; };   // v66: a agulha fecha uma só
  const camadas = () => D() ? D().marcas.map(m => 'marca_' + m.l) : [];
  const recente = () => !!D() && D().marcas.some(m => G.dia - m.dia < 6);
  const marcas = () => D().marcas.map(m => [NOME_MARCA[m.l], 'coisa ' + m.de + ', no dia ' + m.dia]);

  // ---------- a jaula das Correntes ----------
  const doGrupo = { tuneis: b => b.grupo === 'correntes', raspagem: b => b.grupo === 'raspagem' };
  const guardas = k => C.bandidos.filter(b => doGrupo[k](b) && !b.caido && !b.oculto);
  const aberta = k => ['correntes', 'correntes2'].includes(G.donos.l[k].dono) && guardas(k).length > 0;
  function ondePrende(por) {   // para onde levam (ou null: não têm mais onde prender ninguém)
    if (!por || C.solto() || !['correntes', 'raspagem', 'patrulha'].includes(por.grupo)) return null;
    const l = Object.keys(CELA).filter(aberta), perto = por.grupo === 'raspagem' ? 'raspagem' : por.grupo === 'correntes' ? 'tuneis' : dist(eu, W) < dist(eu, CELA.tuneis.fora) ? 'raspagem' : 'tuneis';
    return l.includes(perto) ? perto : l[0] || null;
  }
  function guardaTudo(onde) {   // armas, mochila e o que tinha dentro vão para o baú; a roupa do corpo fica
    const c = eu.corpo, b = D().bau && D().bau.onde === onde ? D().bau.grade : novaGrade(12, 9), sobra = [];
    if (D().bau && D().bau.onde !== onde) { for (const e of D().bau.grade.l) if (guardaIt(b, e.it) > 0) sobra.push(e.it); }
    const chave = it => it && { id: it.id, rar: it.rar || 0 }, maos = D().bau && D().bau.onde === onde && D().bau.maos && D().bau.maos.some(Boolean) ? D().bau.maos : [chave(c.eq.arma1), chave(c.eq.arma2)];   // qual arma ia em qual mão
    const l = [c.eq.arma1, c.eq.arma2, ...c.grade.l.map(e => e.it), c.eq.mochila].filter(Boolean).sort((a, z) => ITENS[z.id].w * ITENS[z.id].h - ITENS[a.id].w * ITENS[a.id].h);
    c.eq.arma1 = c.eq.arma2 = c.eq.mochila = null; c.grade = novaGrade(4, 2); c.lampiaoAceso = false; if (eu.carrega) C.soltaCarregado();
    for (const it of l) if (guardaIt(b, it) > 0) sobra.push(it);
    for (const it of sobra) if (guardaIt(c.grade, it) > 0) C.largaChao(it.id, it.q, it, CELA[onde].bau[0] + entre(-60, 60), CELA[onde].bau[1] + entre(30, 60));
    D().bau = { onde, grade: b, maos };
  }
  function prende(onde) {   // acorda na jaula
    const J = CELA[onde];
    guardaTudo(onde);
    const l = C.companheiros().filter(a => (a.modo || 'segue') === 'segue'); D().esperam = l.length ? l.map(a => ({ id: a.id0, modo: 'segue' })) : null;
    l.forEach((a, i) => Object.assign(a, { modo: a === C.cao() ? 'fica' : 'espera', sub: false, x: J.espera.x + i * 70, y: J.espera.y + (i % 2) * 40, vx: 0, vy: 0, caido: false, vida: Math.max(a.vida, 0.4), estado: 'livre', acao: null }));
    // quem cai de novo logo depois não cai no mesmo buraco: acorda mais inteiro, a grade já está torta e cansam de você mais cedo
    const n = D().vezes = (agora() - (D().livre ?? -99) < 4 ? D().vezes || 0 : 0) + 1, k = Math.min(n, 3) - 1;
    eu.vida = Math.max(eu.vida, [0.35, 0.55, 0.75][k]);
    if (k) { for (const q of PARTES) eu.ferida[q] = Math.min(eu.ferida[q] || 0, [0, 0.45, 0.3][k]); for (const q of ['fome', 'sede']) eu.need[q] = Math.min(eu.need[q], 0.5); }
    D().preso = { onde, ate: agora() + [3, 1.5, 0.5][k], barra: [0, 0.34, 0.6][k], fingiu: false, palha: -9, socorro: 0 };
    for (const b of C.bandidos) if (!b.caido && doGrupo[onde](b)) { b.ia = 'volta'; b.vida = Math.max(b.vida, 0.8); b.alvoLuta = null; }
    entra(); jaulas[onde].img = IMG.jaula;
    lembra('As Correntes me levaram. Acordei numa jaula ' + J.nome + ', só com a roupa do corpo.');
    if (k) return ['', 'De novo a jaula ' + J.nome + '. A barra ainda está torta da outra vez, e alguém enfaixou você. Suas coisas estão no baú.', 'A mesma jaula, o mesmo guarda. "Outra vez você?" Ele suspira e deixa um balde de água. Suas coisas estão no baú.'][k];
    return 'Ferro frio nas costas. Você acorda numa jaula ' + J.nome + ', sem armas e sem mochila. Suas coisas estão num baú, à vista.';
  }
  function entra() {
    const P = preso(), J = CELA[P.onde];
    Object.assign(eu, { sub: J.sub, x: J.x + 4, y: J.y + 2, vx: 0, vy: 0, ang: 0, dir: 0, agachado: true, caido: false, estado: 'livre', acao: null, alvoMouse: null, quer: null, trava: null, bloqueando: false });
  }
  function sai(txt, furtivo = 8) {   // fora da jaula, mas ainda lá dentro
    const P = preso(), J = CELA[P.onde]; D().preso = null; D().livre = agora(); jaulas[P.onde].img = IMG.jaula_aberta;
    Object.assign(eu, { x: J.x + 4, y: J.y + 56, agachado: true, furtivo, furtivoEm: { x: J.x, y: J.y } });
    if (txt.startsWith('A barra')) C.largaChao('corrente', 1, null, J.x + 34, J.y + 66);   // v66: o elo da porta vem junto com a barra
    lembra('Saí da jaula ' + J.nome + '. ' + txt);
  }
  function joga(txt) {   // três dias depois, cansam de dar água
    const P = preso(), J = CELA[P.onde], cansou = D().vezes >= 3; D().preso = null; D().livre = agora(); jaulas[P.onde].img = IMG.jaula_aberta;
    Object.assign(eu, { sub: false, ...J.fora, agachado: false, furtivo: 30, furtivoEm: { ...J.fora } }); C.camera();
    if (cansou && D().bau) {   // da terceira vez em diante, jogam você fora com mochila e tudo (as cunhas ficam)
      D().bau.grade.l = D().bau.grade.l.filter(e => e.it.id !== 'cunha'); pegaTudo(); lembra('Na terceira vez nem me quiseram mais. Jogaram minha mochila em cima de mim, sem uma cunha dentro.');
      return aviso('"Esse aí só dá prejuízo." Jogam você na areia e a mochila em cima. As cunhas ficaram com eles.', 5);
    }
    lembra('Cansaram de me dar água e me largaram na estrada. Minhas coisas ficaram no baú, ' + J.nome + '.'); aviso(txt, 5);
  }
  const passou = P => agora() >= P.ate && (joga('Cansaram de gastar água com você. Quando a venda sai dos olhos, só tem areia. Suas coisas ficaram no baú deles.'), true);
  const perto = () => guardas(preso().onde).filter(b => !b.dorme).sort((a, b) => dist(a, eu) - dist(b, eu))[0];
  function apanha(txt) { eu.vida = Math.max(0.12, eu.vida - 0.1); C.machuca('tronco', 0.12); som.acerto(0.7, false); G.tremor = 0.2; aviso(txt, 3.5); }
  function forca() {
    aviso('Você apoia os pés e puxa a barra.', 2);
    C.quebra(jaulas[preso().onde], 3.4, () => {
      const P = preso(); if (!P) return;
      P.barra += 0.34 + C.tk('forca') * 0.02; C.treina('forca', 0.4);
      const g = perto();
      if (P.barra >= 1) { som.picareta('ferro'); sai('A barra cedeu no braço.', 5); return aviso('A barra cede com um estalo. Dá para passar, de lado.', 3.5); }
      if (g && R() < (C.escuro() ? 0.15 : 0.45)) { balao(g, 'Quieto aí dentro!', 2.5, 0.1); return apanha('Um cano passa entre as grades e acerta suas costelas.'); }
      aviso(P.barra > 0.65 ? 'A barra dança no buraco. Falta pouco.' : 'A barra entorta um dedo. Não mais que isso, por enquanto.', 3);
    });
  }
  function palha() {
    const P = preso(), h = G.dia * 24 + G.min / 60;
    if (h - P.palha < 3) return aviso('Só palha, piolho e um osso de galinha.', 2.5);
    P.palha = h; som.cata();
    if (tem(eu.corpo, 'arame')) return aviso('Nada além do arame que você já tem.', 2.5);
    guarda(eu.corpo.grade, 'arame', 1); aviso('No fundo da palha, um pedaço de arame. Alguém já esteve aqui antes.', 3.5);
  }
  function arame() {
    C.quieto(3, () => {
      if (!preso()) return;
      C.treina('furtivo', 0.4);
      if (R() < 0.38 + C.tk('furtivo') * 0.02) { tira(eu.corpo.grade, 'arame', 1); som.achou(); sai('Um pedaço de arame e paciência.', 14); return aviso('Um clique. Ninguém ouviu.', 3); }
      if (R() < 0.35) { tira(eu.corpo.grade, 'arame', 1); som.nao(); return aviso('O arame quebra dentro do cadeado.', 2.5); }
      aviso('O cadeado resiste. Você quase sentiu o pino.', 2.5);
    });
  }
  function finge() {
    const P = preso(), g = perto(); P.fingiu = true;
    if (!g) return aviso('Você geme alto. Ninguém vem: estão dormindo.', 2.5);
    abreFala('Guarda das Correntes', ['O que foi agora? ...Ei. Ei! Se morrer aí dentro, quem paga sou eu.', 'A chave gira. Ele se abaixa para olhar.'], () => {
      const J = CELA[P.onde];
      if (R() < 0.6 + C.tk('forca') * 0.02) {
        sai('Fingi que morria e empurrei quem veio ver.', 3);
        Object.assign(g, { x: J.x + 90, y: J.y + 70, casa: g.casa, dorme: false, ia: 'luta', viu: 1.4, equil: 0, aberto: 2.5, vx: 0, vy: 0 });
        if (!eu.corpo.eq.arma1) eu.corpo.eq.arma1 = novoItem('faca');
        eu.agachado = false; som.acerto(0.9, false); G.tremor = 0.3; aviso('Você empurra o guarda contra a grade e arranca a faca do cinto dele.', 3.5);
      } else apanha('Ele já viu esse truque. O cabo do chicote responde por ele.');
    });
  }
  const bolsa = () => D().bau ? D().bau.grade.l.filter(e => e.it.id === 'cunha').reduce((n, e) => n + e.it.q, 0) : 0;
  function paga() {
    const n = bolsa();
    abreFala('Guarda das Correntes', ['Suas cunhas? Já estão no baú. Já são minhas.', n >= 25 ? '...Mas o Capataz conta o baú de manhã. Se eu levar hoje e você sumir hoje, eu digo que foi você.' : 'E contando bem, nem pagam a sopa. Senta.'], () => { if (n >= 25) escolhas('Guarda das Correntes', [
      { txt: 'Fica com tudo. Abre', f: () => { D().bau.grade.l = D().bau.grade.l.filter(e => e.it.id !== 'cunha'); som.moeda(); sai('Custou a bolsa inteira.', 45); aviso('Ele abre, vira de costas e assobia. Você tem o tempo de um assobio.', 3.5); } },
      { txt: 'Deixa para lá', f: () => {} }]); });
  }
  function espera() {
    C.passaHoras(4); const P = preso(); if (!P) return;
    eu.vida = Math.min(1, eu.vida + 0.18); for (const k of PARTES) eu.ferida[k] = Math.max(D().grave[k] ? PISO[k] : 0, (eu.ferida[k] || 0) * 0.8);   // parado, o corpo descansa
    if (passou(P)) return;
    const am = C.companheiros().filter(a => a !== C.cao() && (D().esperam || []).some(e => e.id === a.id0));
    if (am.length && C.escuro() && ++P.socorro && R() < 0.65) {
      const a = am[0], J = CELA[P.onde]; sai(a.nome + ' veio me buscar.', 14);
      Object.assign(a, { sub: J.sub, x: J.x + 80, y: J.y + 60, modo: 'segue', vx: 0, vy: 0 }); solta(a);
      return abreFala(C.nome(a), ['Shhh. Sou eu.', 'Achou mesmo que eu ia dormir com você aqui dentro? Anda. Devagar.']);
    }
    aviso(['As horas passam devagar em ferro.', 'Alguém empurra uma cuia de água entre as grades.', 'Um guarda conta uma piada velha. O outro ri igual.', 'Você cochila sentado. A grade deixa marca na testa.'][Math.floor(G.min / 240) % 4], 3);
  }
  const dorme = () => guardas(preso().onde).every(b => b.dorme);
  function olha() {
    const P = preso(), g = perto();
    escolhas('A jaula', [
      { txt: 'Forçar a barra', f: forca },
      tem(eu.corpo, 'arame') ? { txt: 'Mexer no cadeado com o arame', f: arame } : { txt: 'Procurar na palha', f: palha },
      { txt: 'Fingir que está passando mal', off: P.fingiu || !g, porque: P.fingiu ? 'Eles não caem duas vezes.' : 'Estão todos dormindo.', f: finge },
      { txt: 'Chamar o guarda', off: !g, porque: 'Estão todos dormindo.', f: paga },
      { txt: 'Esperar', f: espera },
      { txt: 'Ficar quieto', f: () => {} },
    ]);
  }
  // o que os guardas juntaram de quem passou: é o que eles vigiam. Enchem de novo em vinte dias, se ainda forem os donos do lugar
  const JUNTA = {
    raspagem: [['cunha', 150], ['espada', 1, 1], ['madreperola', 4], ['algemas', 1], ['oleo', 3], ['sopa', 2], ['trapos', 4]],
    tuneis: [['cunha', 280], ['luneta', 1], ['colete', 1, 1], ['aco', 3], ['algemas', 1], ['tala', 2]],
  };
  function juntaDe(onde) {
    const J = D().junta || (D().junta = {}), dono = G.donos && G.donos.l[onde] && G.donos.l[onde].dono;
    if (!J[onde] || G.dia - J[onde].dia >= 20 && dono === 'correntes') { const g = novaGrade(8, 6); for (const [id, q, rar] of JUNTA[onde]) guardaIt(g, novoItem(id, q, rar ? { rar } : {})); J[onde] = { dia: G.dia, grade: g }; }
    return J[onde].grade;
  }
  function abreBau(c) {
    const j = juntaDe(c.onde), meu = D().bau && D().bau.onde === c.onde && D().bau.grade.l.length;
    if (!meu) return j.l.length ? C.abreBau(j) : aviso('Vazio. Só correntes velhas.', 2);
    escolhas('O baú dos guardas', [{ txt: 'Pegar tudo de volta', f: pegaTudo }, { txt: 'Olhar o que é meu', f: () => C.abreBau(D().bau.grade) }, ...(j.l.length ? [{ txt: 'Olhar o que é deles', f: () => C.abreBau(j) }] : []), { txt: 'Fechar', f: () => {} }]);
  }
  function pegaTudo() {   // veste a mochila, põe as armas na mão e guarda o resto
    const g = D().bau.grade, c = eu.corpo, sai1 = e => g.l.splice(g.l.indexOf(e), 1), area = e => ITENS[e.it.id].gw * ITENS[e.it.id].gh;
    const m = g.l.filter(e => ITENS[e.it.id].tipo === 'mochila').sort((a, b) => area(b) - area(a))[0];
    if (m && !c.eq.mochila && trocaMochila(c, m.it)) { c.eq.mochila = m.it; sai1(m); }
    const maos = D().bau.maos || [];
    ['arma1', 'arma2'].forEach((k, i) => {   // cada arma na mão em que estava; a que você arranjou lá dentro cede o lugar
      const m = maos[i], a = m && g.l.find(e => e.it.id === m.id && (e.it.rar || 0) === m.rar); if (!a) return;
      const tinha = c.eq[k]; c.eq[k] = a.it; sai1(a); if (tinha) { if (!c.eq.arma2 && !maos[1]) c.eq.arma2 = tinha; else if (guardaIt(c.grade, tinha) > 0) C.largaChao(tinha.id, 1, tinha); }
    });
    D().bau.maos = null;
    for (const k of ['arma1', 'arma2']) { const a = !c.eq[k] && !(k === 'arma2' && maos[0] && !maos[1]) && g.l.find(e => ITENS[e.it.id].tipo === 'arma'); if (a) { c.eq[k] = a.it; sai1(a); } }
    for (const e of g.l.slice()) { const n = guardaIt(c.grade, e.it); if (n <= 0) sai1(e); else e.it.q = n; }
    som.cata(); aviso(g.l.length ? 'Quase tudo de volta. O que não coube ficou no baú.' : 'Tudo de volta: cada coisa no seu lugar.', 3);
  }
  function solta(a) {
    if (!D().esperam) return; const e = D().esperam.find(e => e.id === a.id0); if (!e) return;
    a.modo = e.modo; D().esperam = D().esperam.filter(o => o !== e); if (!D().esperam.length) D().esperam = null;
  }

  // ---------- o que o diário lembra ----------
  function lembra(txt, k) {
    if (!G.lemb) G.lemb = [];
    if (k && G.lemb.some(l => l.k === k)) return;
    G.lemb.push({ d: G.dia, t: txt, ...(k ? { k } : {}) }); if (G.lemb.length > 160) G.lemb.splice(0, 1);
  }
  const LUGARES = Object.entries(LUGAR).filter(([k, l]) => l.nome && k !== 'poco');
  function repara() {   // uma vez por segundo: lugar novo, conversa que se resolveu, chefe que caiu
    const p = C.ondeNoMapa(), novo = !G.lemb.some(l => l.k === 'comeco');
    if (novo) lembra(C.maquina() ? 'Religuei perto de um poço, com areia até nas juntas e nenhuma mochila.' : 'Fugi com um trapo nas pernas e os pés no chão. Achei um poço antes que a sede me achasse.', 'comeco');
    for (const [k, l] of LUGARES) if (!!eu.sub === (k === 'tuneis') && Math.hypot((eu.sub ? eu.x : p.x) - l.x, (eu.sub ? eu.y : p.y) - l.y) < 620) lembra('Vi pela primeira vez: ' + l.nome + '.', 'l_' + k);
    for (const r of C.recordacoes()) if (r.feita) lembra(r.txt, 'q_' + r.k);
    if (C.joca().preso === false) lembra('Abri a jaula do Sarko, no acampamento do Brasa. Desde então ele anda comigo, e fala.', 'joca');
    if (C.joca2().preso === false) lembra('Abri a jaula do Covil, lá no sul. O Joca saiu esticando as costas e já perguntou o que tinha para carregar.', 'joca2');
    if (C.cao().dono) lembra('Um cachorro magro resolveu que eu sou dele. Chamo de Biscoito.', 'cao');
  }
  // save de antes da v61: o que já foi feito entra sem dia
  function antigas() { G.lemb = [{ d: 0, t: 'Muita areia passou antes de eu começar a escrever.', k: 'comeco' }]; const d = G.dia; G.dia = 0; for (const r of C.recordacoes()) if (r.feita) lembra(r.txt, 'q_' + r.k); for (const [k, l] of LUGARES) if (k !== 'tuneis' && C.visto(l)) lembra('Conheço o caminho: ' + l.nome + '.', 'l_' + k); if (!C.joca().preso) lembra('Abri a jaula do Sarko. Ele anda comigo.', 'joca'); if (!C.joca2().preso) lembra('Abri a jaula do Joca, no Covil. Ele anda comigo.', 'joca2'); if (C.cao().dono) lembra('O Biscoito resolveu que eu sou dele.', 'cao'); G.dia = d; }
  function html() {
    const ouvi = C.recordacoes().filter(r => !r.feita), dias = new Map();
    for (const l of G.lemb || []) { if (!dias.has(l.d)) dias.set(l.d, []); dias.get(l.d).push(l.t); }
    const l = [...dias].sort((a, b) => b[0] - a[0]);
    return '<div class="diario duas"><section><h5>Os dias</h5>' + l.map(([d, t]) => `<h6>${d ? (d === G.dia ? 'Hoje' : 'Dia ' + d) : 'Antes'}</h6>` + t.map(x => `<p>${x}</p>`).join('')).join('') + '</section><section><h5>O que ouvi por aí</h5>'
      + (ouvi.length ? ouvi.map(r => `<p>${r.txt}</p>`).join('') : '<p class="nada">Nada que valha a tinta.</p>') + '</section></div>';
  }

  let relogio = 0;
  function passo(dt) {
    saraTempo();
    const P = preso();
    if (P) {
      const J = CELA[P.onde]; Object.assign(eu, { x: J.x + 4, y: J.y + 2, vx: 0, vy: 0, agachado: true, alvoMouse: null, caido: false });
      const n = eu.need; n.sono = Math.min(n.sono, 0.9); n.sede = Math.min(n.sede, 0.8); n.fome = Math.min(n.fome, 0.85); eu.furtivo = 2; eu.furtivoEm = { x: eu.x, y: eu.y };
      if (!passou(P) && !guardas(P.onde).length) { sai('Não sobrou ninguém para guardar a chave.', 5); aviso('Ninguém mais guarda esta jaula. O cadeado estava só encostado.', 3.5); }
    } else if (D().esperam) for (const a of C.companheiros()) if (!!a.sub === !!eu.sub && dist(a, eu) < 520) { solta(a); if (a !== C.cao()) balao(a, 'Você saiu! Eu já ia entrar.', 3, 0.4); }
    if ((relogio -= dt) < 0) { relogio = 1; repara(); }
  }
  return { sorte, sai, comeca, dados, marca, cura, camadas, recente, marcas, ondePrende, prende, preso, joga, passo, lembra, antigas, html, olha, abreBau, dorme, jaulas, baus, CELA, pegaTudo, forca, palha, arame, finge, paga, espera, bolsa, guardas, saraTempo,
    interativo: () => ({ usa: 'cela', x: eu.x, y: eu.y, alcance: 200 })};
}
