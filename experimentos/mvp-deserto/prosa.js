// Rahal, mini jogo: gente viva (v68). O Sarko e o Joca conversam na estrada, contam a vida deles na fogueira, lembram do que
// aconteceu e têm opinião sobre o que você faz. Quem não está contente mostra: na fala, no jeito de andar e no menu dele,
// sempre com o motivo. Se nada mudar, avisa em duas conversas, em dias diferentes, e só então vai embora (dá para achar e fazer as
// pazes). Os moradores também conversam na rua, e quem mais fala responde perguntas. Os textos moram em conversas.js.
// Nada disso vira número, barra, tarefa ou aviso: o estado (G.gv) fica escondido.
import { DUPLA, SOZINHO, FATOS, LEMBRA, NOITES, FOGO, FOGO_DUPLA, EMBURRADO, SERIO, FORA, RUA, PERGUNTAS } from './conversas.js?v=91';

const QUEM = ['joca', 'joca2'];
const MAL = -0.2, GRAVE = -0.45;   // daqui para baixo ele fecha a cara; daqui para baixo ele chama para conversar

export function criaProsa(C) {
  const { G, eu, R, dist, nossos, balao, abreFala, escolhas, aviso, naTela } = C;
  const novo = () => ({ op: { joca: 0.1, joca2: 0.1 }, porque: {}, mem: { joca: [], joca2: [] }, rod: {}, noite: { joca: 0, joca2: 0 }, noiteDia: {}, avisos: {}, foi: {}, ficou: {}, promessa: {}, hoje: {}, perg: {}, presos: 0 });
  let fila = [], t = 0, prox = 60, proxRua = 25, proxQueixa = 40, chamando = null, brigouEm = -99, caidoLonge = {}, caidoPerto = {}, sentado = false;
  const V = () => G.gv, um = l => l[R() * l.length | 0];
  const deles = k => nossos.find(j => j.nosso === k);
  const junto = j => !j.preso && !j.foi && !j.caido && !j.oculto && !!j.sub === !!eu.sub && j.modo !== 'espera' && dist(j, eu) < 900;

  // ---------- como está o momento (as condições das conversas) ----------
  function momento() {
    const h = G.min / 60, reg = eu.sub ? null : C.regiao(eu.x, eu.y), visto = C.visto;
    return { G, h, raca: eu.raca, noite: C.noite(), cedo: h >= 5.5 && h < 8, sol: !eu.sub && h > 10.5 && h < 15.5 && !(G.torm > 0.2), vento: G.torm > 0.25 && !eu.sub, chuva: C.chove(), reg, nasTerras: reg,
      branco: C.branco(), fendas: C.fendas(), ferido: eu.vida < 0.55 || Object.values(eu.ferida || {}).some(v => v > 0.45), brigou: G.t - brigouEm < 70 && G.t - brigouEm > 6,
      perto: (l, r) => !eu.sub && dist(C.LUGAR[l], eu) < r, pesado: k => { const j = deles(k); return junto(j) && C.pesado(j); }, comigo: k => junto(deles(k)), solto: k => !deles(k).preso, visto, fama: k => G.fama(k), tem: C.tem, forte: C.forte ? C.forte() : false };
  }
  // pega da lista uma que ainda não saiu e que cabe no momento; quando todas já saíram, a lista roda de novo
  function pega(lista, nome, c) {
    const rod = V().rod[nome] = V().rod[nome] || {}, cabe = lista.filter(o => !o.se || o.se(c)); let l = cabe.filter(o => !rod[o.k]);
    if (!l.length) { for (const o of cabe) delete rod[o.k]; l = cabe; if (!l.length) return null; }
    const doMomento = l.filter(o => o.se), o = um(doMomento.length && R() < 0.75 ? doMomento : l); rod[o.k] = 1; return o;
  }

  // ---------- os balões, um depois do outro ----------
  const dura = txt => Math.min(6, 1.9 + txt.length / 17);
  function fala(l) { let em = G.t + 0.1; fila = l.map(([p, txt, jeito]) => { const o = { p, txt, em, v: dura(txt), jeito }; em += o.v + 0.35; return o; }); }
  function cala() { if (!fila.length) return; fila = []; if (G.baloes) G.baloes = G.baloes.filter(b => !b.vivo); }
  function passaFila() {
    if (!fila.length) return;
    const o = fila[0]; if (G.t < o.em) return; fila.shift();
    if (o.p.oculto || o.p.caido) return cala();
    balao(o.p, o.txt, o.v, 0); if (C.ouve) C.ouve(o.txt); G.baloes[G.baloes.length - 1].vivo = true;
    if (o.jeito && !o.p.anda) { o.p.ang = C.angDe(o.jeito.x - o.p.x, o.jeito.y - o.p.y); o.p.dir = C.dirDe(o.p.ang); }
  }
  const ocupado = () => !!(G.fala || G.menu || G.evento || C.painel() || G.modo !== 'jogo' || eu.caido);
  const calmo = () => !ocupado() && !eu.agachado && !eu.carrega && !C.perigo();

  // ---------- o que eles acham ----------
  const humor = j => {   // 0: bem; 1: fechou a cara; 2: já chamou (ou vai chamar) para conversar; 3: está de saída
    if (!j.nosso || !V() || j.preso) return { n: 0 };
    const k = j.nosso, op = V().op[k], av = (V().avisos[k] || { n: 0 }).n;
    const n = op > MAL ? 0 : av >= 2 ? 3 : op <= GRAVE || av ? 2 : 1, F = n && FATOS[V().porque[k]], f = F && F[k];
    return { n, m: (f && f.m) || 'ele não gosta do que tem visto', p: (f && f.p) || 'Eu não gosto do que tenho visto.' };
  };
  function lembra(k, oque) { const m = V().mem[k]; if (m.some(x => x.k === oque)) return; m.push({ k: oque, d: G.dia }); if (m.length > 12) m.splice(m.findIndex(x => x.dita) >= 0 ? m.findIndex(x => x.dita) : 0, 1); }
  // alguma coisa aconteceu: quem estava junto viu e tem uma opinião. so: só ele; x: o quanto pesou
  function fato(oque, { so, x = 1, longe = false } = {}) {
    const F = FATOS[oque], g = V(); if (!g) return;
    for (const j of nossos) { const k = j.nosso; if (so && so !== k || j.preso || j.foi || !longe && !junto(j)) continue;
      if (LEMBRA[oque]) lembra(k, oque);
      const f = F && F[k]; if (!f || !f.d) continue;
      const chave = k + oque, vezes = (g.hoje[chave] = (g.hoje[chave] || 0) + 1);
      let d = f.d * x * (vezes === 1 ? 1 : f.d > 0 ? 0 : 0.5); if (!d) continue;
      if (d < 0 && g.promessa[k] === oque) d *= 1.5;   // prometeu e fez de novo
      g.op[k] = Math.max(-1, Math.min(1, g.op[k] + d));
      if (d < 0 && f.m) g.porque[k] = oque;
      if (f.b && junto(j) && vezes === 1) { j.calaAte = G.t + 8; balao(j, f.b, 3.6, 0.9 + (k === 'joca2' ? 2.4 : 0)); }
    }
  }
  // quando ele fecha a cara, anda mais atrás, sem conversa (só quando ninguém está brigando)
  const atras = j => [0, 75, 130, 185][humor(j).n];
  const deCostas = j => humor(j).n >= 2;
  // o que aparece no menu dele (só palavras, com o motivo)
  function noMenu(j) {
    const h = humor(j); if (!h.n) return (V().op[j.nosso] > 0.55 ? 'Contente de andar com você. ' : '');
    return `<b class="mal">${['', 'De cara fechada com você', 'Descontente com você', 'Pensando em ir embora'][h.n]}: ${h.m}.</b> `;
  }
  // a primeira frase quando você fala com ele
  const cumprimenta = j => { const h = humor(j); return h.n ? [um(EMBURRADO[j.nosso].curto), h.p] : null; };
  // o que ele diz se você perguntar o que foi (e a chance de se acertar)
  function oQueFoi(j, volta) {
    const k = j.nosso, h = humor(j); if (!h.n) return null;
    return { txt: 'Perguntar o que foi', f: () => abreFala(j.nome, [h.p], () => escolhas(j.nome, [
      { txt: '"Tem razão. Isso acaba aqui."', off: V().promessa[k] === V().porque[k], porque: 'Você já prometeu isso. Agora ele quer ver.', f: () => { promete(k); abreFala(j.nome, SERIO[k].sim); } },
      { txt: '"Eu faço o que precisa ser feito."', f: () => { V().op[k] -= 0.04; abreFala(j.nome, SERIO[k].nao); } },
      { txt: 'Deixar para lá', f: volta || (() => {}) }])) };
  }
  function promete(k) { V().promessa[k] = V().porque[k]; V().op[k] = Math.min(-0.12, V().op[k] + 0.18); }
  // a conversa séria: ele para você. Duas vezes, em dias diferentes; na terceira ele se despede
  function serio(j) {
    const k = j.nosso, S = SERIO[k], h = humor(j), av = V().avisos[k] = V().avisos[k] || { n: 0, d: 0 };
    if (av.n >= 2) return despede(j);
    av.n++; av.d = G.dia; C.lembraDia(av.n === 1 ? `O ${j.nome} me parou no caminho. Não está contente comigo. "${h.p}"` : `O ${j.nome} falou sério pela segunda vez. Acho que não vai haver terceira.`, 'gv' + k + av.n + G.dia);
    abreFala(j.nome, [...(av.n === 1 ? S.abre : []), h.p, ...(av.n === 1 ? S.um : S.dois)], () => escolhas(j.nome, [
      { txt: '"Tem razão. Isso acaba aqui."', f: () => { promete(k); abreFala(j.nome, S.sim); } },
      { txt: '"Eu faço o que precisa ser feito."', f: () => { V().op[k] -= 0.05; abreFala(j.nome, S.nao); } },
      { txt: '(Não dizer nada.)', f: () => {} }]));
  }
  function despede(j) {
    const k = j.nosso, S = SERIO[k];
    abreFala(j.nome, S.vai, () => escolhas(j.nome, [
      { txt: '"Fica. Por favor."', f: () => { if (V().ficou[k]) return abreFala(j.nome, S.naoFica, () => vai(j)); V().ficou[k] = G.dia; V().op[k] = -0.3; V().avisos[k] = { n: 1, d: G.dia }; abreFala(j.nome, S.fica); } },
      { txt: '"Boa sorte."', f: () => vai(j) }]));
  }
  // ele vai: leva o que veste e a arma, e devolve o resto
  function vai(j) {
    const k = j.nosso, n = j.corpo.grade.l.length; for (const e of j.corpo.grade.l.splice(0)) C.devolve(e.it);
    V().foi[k] = G.dia; aplicaFora(j); som('passo');
    aviso(`O ${j.nome} vai embora${n ? '. O que era seu ele deixou com você' : ' sem olhar para trás'}.`, 4.5); C.lembraDia(`O ${j.nome} foi embora. As últimas palavras ainda estão comigo: "${humor(j).p || 'boa estrada'}"`, 'foi' + k + G.dia);
  }
  const som = k => C.som[k] && C.som[k](false, false);
  function aplicaFora(j) { const [x, y] = C.casaDeles[j.nosso]; Object.assign(j, { foi: true, x, y, vx: 0, vy: 0, sub: false, caido: false, oculto: false, vida: 1, sangra: 0, estado: 'livre', acao: null, agachado: false, bloqueando: false, alvoLuta: null, anda: false, modo: 'segue', dir: 0, ang: 0, rastro: null }); C.sara(j); }
  // encontrou o que foi embora
  function falaFora(j) {
    const k = j.nosso, F = FORA[k], g = V(), pronto = () => g.op[k] > MAL;
    abreFala(j.nome, F.oi, () => escolhas(j.nome, [
      { txt: F.pede, f: () => { if (!pronto()) return abreFala(j.nome, [...F.ainda, FATOS[g.porque[k]]?.[k]?.p || 'Eu ainda não consigo.', F.deixa]);
        delete g.foi[k]; g.avisos[k] = { n: 0, d: 0 }; g.op[k] = 0; g.ficou[k] = 0; g.promessa[k] = null; Object.assign(j, { foi: false, modo: 'segue' }); abreFala(j.nome, F.volta); C.lembraDia(`O ${j.nome} voltou a andar comigo.`, 'volta' + k + G.dia); } },
      !pronto() && g.desculpa?.[k] !== G.dia && { txt: F.errei, f: () => { g.desculpa = { ...g.desculpa, [k]: G.dia }; g.op[k] += 0.12; abreFala(j.nome, k === 'joca' ? ['...', 'Isso eu nunca tinha ouvido de ninguém. Deixa eu pensar.'] : ['Você... pediu desculpa?', 'Calma. Eu preciso sentar. Já estou sentado.']); } },
      { txt: 'Até mais', f: () => {} }].filter(Boolean)));
  }

  // ---------- a fogueira ----------
  const ehNoiteDeFogo = () => { const h = G.min / 60; return h >= 19 || h < 5; }, noiteDe = () => (G.min / 60 < 12 ? G.dia - 1 : G.dia);
  const noFogo = f => nossos.filter(j => junto(j) && dist(j, f) < 420);
  const podeSentar = f => ehNoiteDeFogo() && !eu.caido && !C.perigo() && noFogo(f).length > 0;
  function senta(f) {
    const l = noFogo(f); if (!l.length) return; sentado = true; eu.agachado = true; eu.vx = eu.vy = 0;
    eu.ang = C.angDe(f.x - eu.x, f.y - eu.y); eu.dir = C.dirDe(eu.ang);
    for (const j of l) { j.ang = C.angDe(f.x - j.x, f.y - j.y); j.dir = C.dirDe(j.ang); j.agachado = true; }
    escolhas('A fogueira', [...l.map(j => ({ txt: 'Ouvir o ' + j.nome, f: () => conta(j, f) })), l.length > 1 && { txt: 'Deixar os dois conversarem', f: () => { const i = V().rod.fogo2 = ((V().rod.fogo2 ?? -1) + 1) % FOGO_DUPLA.length; levanta(20); fala(FOGO_DUPLA[i].map(([k, x]) => [deles(k), x, deles(k === 'joca' ? 'joca2' : 'joca')])); } },
      { txt: 'Só olhar o fogo', f: () => { levanta(30); aviso('A lenha estala. Por um tempo, ninguém precisa de nada.', 3.5); } }].filter(Boolean), '');
    if (G.menu) G.menu.aoVoltar = () => levanta(0);
  }
  function levanta(min) { sentado = false; eu.agachado = false; if (min) C.passaTempo(min); for (const j of nossos) j.agachado = false; }
  function conta(j, f) {
    const k = j.nosso, g = V(), n = g.noite[k], noite = noiteDe(), fim = () => levanta(35);
    if (humor(j).n) return abreFala(j.nome, [EMBURRADO[k].nao], () => { const o = oQueFoi(j, fim); escolhas(j.nome, [{ ...o, f: () => { levanta(0); o.f(); } }, { txt: 'Deixar o fogo falar', f: fim }]); });
    fatoFogo(j);
    if (n < NOITES[k].length && g.noiteDia[k] !== noite) {   // uma parte da história por noite
      const H = NOITES[k][n]; g.noite[k] = n + 1; g.noiteDia[k] = noite;
      return abreFala(j.nome, H.l, () => escolhas(j.nome, H.r.map(([txt, d, l]) => ({ txt: txt[0] === '(' ? txt : '"' + txt + '"', f: () => { g.op[k] = Math.min(1, g.op[k] + d); abreFala(j.nome, l, fim); } }))));
    }
    const m = recorda(k); if (m) return abreFala(j.nome, m, fim);
    const i = g.rod['fogo' + k] = ((g.rod['fogo' + k] ?? -1) + 1) % FOGO[k].length; abreFala(j.nome, FOGO[k][i], fim);
  }
  function fatoFogo(j) { fato('fogo', { so: j.nosso }); }
  // uma lembrança de outro dia, que ele ainda não contou
  function recorda(k) { const m = V().mem[k].find(x => !x.dita && x.d < G.dia && LEMBRA[x.k]); if (!m) return null; m.dita = G.dia; return LEMBRA[m.k][k]; }

  // ---------- perguntas para quem mais fala ----------
  function perguntas(quem, nome, volta) {
    const L = PERGUNTAS[quem]; if (!L) return null;
    const c = momento(), abertas = L.filter(p => !V().perg[quem + p.k] && (!p.se || p.se(c))).slice(0, 3); if (!abertas.length) return null;
    return () => escolhas(nome, [...abertas.map(p => ({ txt: p.t, f: () => { V().perg[quem + p.k] = 1; abreFala(nome, typeof p.r === 'function' ? p.r(momento()) : p.r, perguntas(quem, nome, volta) || volta); } })), { txt: volta ? 'Falar de outra coisa' : 'Até mais', f: volta || (() => {}) }]);
  }

  // ---------- na rua ----------
  function rua() {
    const mascara = C.mascara(), ok = p => C.daPaz(p) && !p.nosso && !p.guarda && !p.passageiro && !p.menino && !['quartel', 'arca'].includes(p.grupo) && (p.cid || p.passante || p.id) && !['guardaPF', 'cobrador', 'nur', 'tampa'].includes(p.id) && naTela(p) && dist(p, eu) < 620;
    const l = C.gente().filter(ok), pares = [];
    for (let i = 0; i < l.length; i++) for (let k = i + 1; k < l.length; k++) if (!!l[i].sub === !!l[k].sub && dist(l[i], l[k]) < 260) pares.push([l[i], l[k]]);
    if (!pares.length) return false;
    const [a, b] = um(pares), c = momento(), o = pega(RUA.filter(x => (mascara ? !x.voce : !x.mascara)), 'rua', c); if (!o) return false;
    fala(o.f.map((x, i) => (i % 2 ? [b, x, a] : [a, x, b]))); return true;
  }

  // ---------- o passo ----------
  function passo(dt) {
    if (!V()) return;
    if (C.briga()) { brigouEm = G.t; cala(); }
    if (fila.length && (ocupado() || C.perigo())) cala();
    passaFila();
    if (sentado && !G.menu && !G.fala) levanta(0);
    if ((t -= dt) > 0) return; t = 0.5;
    // as regiões vistas juntos, quem caiu e foi deixado (ou esperado), quem está preso e foi deixado para trás
    const reg = eu.sub ? null : C.regiao(eu.x, eu.y); if (reg && !C.perigo()) for (const j of nossos) if (junto(j)) lembra(j.nosso, reg);
    for (const j of nossos) { const k = j.nosso; if (j.preso || j.foi) continue;
      if (j.caido) { const d = dist(j, eu); if (d > 1500 && !caidoLonge[k] && !eu.caido && !G.evento) { caidoLonge[k] = 1; fato('largou', { so: k, longe: true }); } if (d < 320 && !C.perigo()) caidoPerto[k] = 1; }
      else { if (caidoPerto[k] && !caidoLonge[k]) lembra(k, 'esperou'); caidoLonge[k] = caidoPerto[k] = 0; } }
    if (eu.sub && C.presosPerto()) V().presos = G.dia; else if (!eu.sub && V().presos > 0 && G.dia >= V().presos + 2) { if (C.aindaPresos()) fato('presos', { longe: true }); V().presos = -1; }
    if (!calmo()) return;
    // não está contente: chama para conversar, resmunga
    for (const j of nossos) if (junto(j) && dist(j, eu) < 420 && humor(j).n >= 2) { const av = V().avisos[j.nosso] || { n: 0, d: 0 };
      if (G.dia > av.d && (V().op[j.nosso] <= GRAVE || av.n >= 2)) { if (!chamando) { chamando = { j, t: G.t }; cala(); balao(j, SERIO[j.nosso].chama, 3, 0); } else if (chamando.j === j && G.t - chamando.t > 3.4 && eu.estado === 'livre') { chamando = null; return serio(j); } return; } }
    chamando = null;
    if (fila.length || G.balao || (G.baloes || []).some(b => b.t > -1)) { prox = Math.max(prox, 4); proxRua = Math.max(proxRua, 4); }
    prox -= 0.5; proxRua -= 0.5; proxQueixa -= 0.5;
    const l = nossos.filter(j => junto(j) && dist(j, eu) < 480 && naTela(j) && j.estado === 'livre');
    const bravo = l.find(j => humor(j).n); if (bravo && proxQueixa < 0) { proxQueixa = 80 + R() * 60; fala([[bravo, R() < 0.35 ? EMBURRADO[bravo.nosso].longe : um(EMBURRADO[bravo.nosso].resmunga)]]); return; }
    if (proxRua < 0) { proxRua = rua() ? 45 + R() * 50 : 6; if (fila.length) return; }
    if (prox > 0) return;
    const bons = l.filter(j => !humor(j).n); if (!bons.length) { prox = 20; return; }
    prox = 150 + R() * 130; const c = momento();
    for (const j of bons) { const m = R() < 0.4 && recorda(j.nosso); if (m) { fala(m.map(x => [j, x, eu])); return; } }
    if (bons.length > 1 && R() < 0.75) { const o = pega(DUPLA, 'dupla', c); if (o) return fala(o.f.map(([k, x]) => [deles(k), x, deles(k === 'joca' ? 'joca2' : 'joca')])); }
    const j = um(bons), o = pega(SOZINHO[j.nosso], 'so' + j.nosso, c); if (o) fala(o.f.map(x => [j, x, eu]));
  }
  // um dia inteiro passou: fome, peso e dívida pesam; o resto o tempo cura
  function dia() {
    const g = V(); if (!g) return; g.hoje = {};
    for (const j of nossos) { const k = j.nosso; if (j.preso) continue;
      if (!j.foi) { if (Math.max(j.need.sede, j.need.fome) > 0.88) fato('sede', { so: k, longe: true }); if (C.pesado(j) && g['peso' + k]) fato('peso', { so: k, longe: true }); g['peso' + k] = C.pesado(j); if (C.devendo()) fato('divida', { so: k, longe: true }); }
      g.op[k] = g.op[k] < 0.1 ? Math.min(0.1, g.op[k] + (j.foi ? 0.05 : 0.03)) : Math.max(0.1, g.op[k] - 0.005);
      if (!j.foi && g.op[k] > 0 && g.avisos[k]) { delete g.avisos[k]; g.promessa[k] = null; }   // fizeram as pazes
      if (j.foi && k === 'joca' && G.fendas.canta && !g.can) { g.can = 1; g.op[k] += 0.4; } if (j.foi && k === 'joca2' && G.rep.guilda > 0.4 && !C.devendo()) g.op[k] = Math.max(g.op[k], -0.1); }
  }

  const interativos = () => { const l = []; if (ehNoiteDeFogo() && !C.temCru()) for (const f of C.fogos()) if (f.fogo !== false && !!f.sub === !!eu.sub && dist(f, eu) < 160 && podeSentar(f)) l.push({ x: f.x, y: f.y, usa: 'sentaFogo', alcance: 120, ref: f }); return l; };
  const rotulo = c => (c.usa === 'sentaFogo' ? 'Sentar perto do fogo' : null);
  function usa(c) { if (c.usa !== 'sentaFogo') return false; senta(c.ref); return true; }
  function comeca(d) {
    const n = novo(); G.gv = d ? { ...n, ...d, op: { ...n.op, ...d.op }, mem: { ...n.mem, ...d.mem }, noite: { ...n.noite, ...d.noite } } : n;
    fila = []; t = 0; prox = 60; proxRua = 25; proxQueixa = 40; chamando = null; brigouEm = -99; caidoLonge = {}; caidoPerto = {}; sentado = false;
    for (const j of nossos) { j.foi = false; if (!j.preso && G.gv.foi[j.nosso]) aplicaFora(j); }
  }
  // uma troca curta sobre o que vocês acabaram de ver (segredo.js): só com quem está perto e de bem
  function diz(l) { const f = l.filter(([k]) => junto(deles(k)) && dist(deles(k), eu) < 520 && !humor(deles(k)).n); if (!f.length || C.perigo()) return false; fala(f.map(([k, x]) => [deles(k), x, eu])); for (const o of fila) o.em += 0.7; return true; }
  return { diz, comeca, passo, dia, fato, humor, atras, deCostas, noMenu, cumprimenta, oQueFoi, perguntas, falaFora, interativos, rotulo, usa, senta, podeSentar, serio, vai, rua, cala, momento, pega, fila: () => fila, agora: () => { prox = proxRua = proxQueixa = 0; t = 0; }, lembra };
}
