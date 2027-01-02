// Rahal, mini jogo: o que há no corpo de quem caiu. Um toque pega tudo (e o que houver nos corpos bem ao lado, se a briga
// acabou); segurar abre os bolsos ao lado da mochila, para escolher. O que ficar continua com ele, menos o que não pode se
// perder (arma lendária, prova do Quadro, o que era seu): isso fica na areia, do lado do corpo.
// O conteúdo é sorteado uma vez só, na primeira busca, e mora em b.bolsos (uma grade, guardada no save).
import { ITENS, guarda, guardaIt, novaGrade, novoItem, nomeIt } from './itens.js?v=94';

const JUNTO = 260, SEGURA = 0.32;   // até onde vai a mão; quanto tempo é "segurar"

export function criaBolsos(C) {
  const { G, eu, R, entre, som, aviso, bandidos, dist } = C;
  const doDono = new WeakSet();   // as peças que ele tinha tomado de você
  const caiu = b => (b.caido || b.apagado) && !b.oculto && !b.carregado;
  const tem = b => !!(b.bolsos && b.bolsos.l.length);
  const resto = b => caiu(b) && b.revistado && tem(b);
  const unico = it => !!it.lend || doDono.has(it) || ITENS[it.id].tipo === 'missao';

  // ---------- o que ele leva ----------
  function enche(b) {
    const g = novaGrade(8, 6), diz = [];
    b.revistado = true; b.bolsos = g;
    const poe = (id, q = 1) => guarda(g, id, q), poeIt = it => { if (guardaIt(g, it)) C.largaChao(it.id, it.q || 1, it, b.x + 20, b.y + 10); };
    if (b.grupo === 'cascos') {   // Casco selvagem não tem bolso: tem peça
      poe('chapaCasco'); poe('sucata', 2 + (R() * 3 | 0)); if (R() < 0.5) poe('oleo');
      if (R() < 0.12) poe(R() < 0.5 ? 'bracoCasco' : 'pernaCasco');
      b.corpo.eq.arma1 = null; return diz;
    }
    b.roubadoDia = G.dia;
    // primeiro o maior, para caber: a arma e o que era seu
    let arm = b.corpo.eq.arma1; const l = C.lendaria(b);   // o chefe e o procurado têm a deles, uma vez só
    if (l) arm = l; else if (arm) arm.ef = arm.rar >= 2 ? arm.ef : null;   // o fogo da fúria apaga quando ele cai
    if (arm && (b.chefe || arm.rar || R() < 0.6)) { poeIt(arm); b.corpo.eq.arma1 = null; }
    for (const it of b.leva || []) { doDono.add(it); poeIt(it); }
    b.leva = [];
    poe('cunha', (b.boss === 'capataz' ? 16 : b.chefe ? 10 : b.cacado ? 7 : 4) + (R() * 3 | 0) + (b.bolso || 0)); b.bolso = 0;
    if (C.prova(b)) poe('prova');
    if (b.boss === 'capataz' && G.q.capataz < 2) { G.q.capataz = 2; diz.push('a chave das jaulas, presa no cinto'); }
    poe('trapos');
    { const r = R(); if (r < 0.25) poe('erva', 1 + (R() * 2 | 0)); else if (r > 0.85) poe('polvora'); }
    if (C.arqueiro(b)) poe('flecha', 4 + (R() * 5 | 0));
    if (['correntes', 'patrulha', 'raspagem'].includes(b.grupo) && R() < 0.35) poe('algemas');
    if (['correntes', 'raspagem'].includes(b.grupo) && !b.boss && R() < 0.15) poe('corrente');
    return diz;
  }
  const abre = b => (b.revistado && b.bolsos ? [] : enche(b));

  // ---------- pegar tudo ----------
  const RAR = ['', ' (incomum)', ' (rara)', ' (lendária!)'];
  function nome(it, b) {
    const d = ITENS[it.id];
    if (it.id === 'cunha') return 'umas cunhas'; if (it.id === 'prova') return 'a prova para o Quadro: o lenço de ' + b.nome;
    return nomeIt(it).toLowerCase() + (doDono.has(it) ? ', que era seu' : d.ilegal ? ' (contrabando)' : d.tipo === 'arma' ? RAR[it.rar || 0] : '');
  }
  function tiraDe(b) {   // [o que veio, o que ficou no chão, o que continuou com ele]
    const veio = [], chao = [], fica = [], g = b.bolsos;
    for (const e of [...g.l]) {
      const it = e.it, n = nome(it, b), sai = () => g.l.splice(g.l.indexOf(e), 1);
      if (it.id === 'cunha') { sai(); eu.corpo.cunhas += it.q; veio.push(n); continue; }
      const q0 = it.q, sobra = guardaIt(eu.corpo.grade, it);
      if (!sobra || C.armaNoCorpo(it)) { sai(); veio.push(n); if (it.lend) G.flash = 0.35; continue; }
      if (sobra < q0) veio.push(n);
      if (unico(it) || ITENS[it.id].tipo === 'arma' || b.grupo === 'cascos') { sai(); it.q = sobra; C.largaChao(it.id, sobra, ITENS[it.id].max && !it.rar ? null : it, b.x + entre(-24, 24), b.y + 12); chao.push(n); }
      else { it.q = sobra; fica.push(n); }
    }
    if (!g.l.length) b.bolsos = null;
    return [veio, chao, fica];
  }
  const umaVez = l => [...new Set(l)];
  function toca(b) {
    if (!caiu(b)) return;
    const l = [b, ...vizinhos(b)], veio = [], chao = [], fica = [];
    for (const x of l) { veio.push(...abre(x)); if (x.bolsos) { const [a, c, f] = tiraDe(x); veio.push(...a); chao.push(...c); fica.push(...f); } }
    if (l.every(x => x.grupo === 'cascos')) som.achou(); else som.moeda();
    const quais = umaVez(veio), t = [quais.length && (l.length > 1 ? 'Nos bolsos deles: ' : b.grupo === 'cascos' ? 'Você desmonta o Casco: ' : 'Nos bolsos: ') + quais.join(', ') + '.',
      chao.length && 'Não coube, e ficou no chão: ' + umaVez(chao).join(', ') + '.', fica.length && 'Não coube, e ficou com ele: ' + umaVez(fica).join(', ') + '.'].filter(Boolean).join(' ');
    aviso(t || 'Não sobrou nada.', Math.min(6, 2.6 + quais.length * 0.35));
  }
  // os outros caídos ao alcance da mão, quando ninguém mais está brigando
  const briga = () => bandidos.some(o => !o.caido && !o.oculto && o.ia === 'luta' && dist(o, eu) < 900);
  const vizinhos = b => (briga() ? [] : bandidos.filter(o => o !== b && caiu(o) && !o.revistado && !!o.sub === !!b.sub && dist(o, b) < JUNTO));

  // ---------- abrir e escolher ----------
  let aberto = null;
  function mostra(b) {
    if (!caiu(b)) return;
    const diz = abre(b);
    if (!tem(b)) { b.bolsos = null; return aviso('Não sobrou nada.', 2); }
    aberto = b; som.achou();
    C.painel({ nome: b.grupo === 'cascos' ? 'As peças do Casco' : b.nome && b.nome !== 'bandido' && b.nome !== 'vigia' ? 'Nos bolsos: ' + b.nome : 'Nos bolsos dele', grade: b.bolsos, bau: true, corpo: true, aoFechar: () => fecha(b) });
    if (diz.length) aviso('Você acha ' + diz.join(', ') + '.', 3.5);
  }
  function fecha(b) {
    aberto = null; if (!b.bolsos) return;
    for (const e of b.bolsos.l.filter(e => unico(e.it))) { b.bolsos.l.splice(b.bolsos.l.indexOf(e), 1); C.largaChao(e.it.id, e.it.q || 1, e.it, b.x + entre(-24, 24), b.y + 12); }
    if (!b.bolsos.l.length) b.bolsos = null;
  }

  // ---------- um toque ou segurar ----------
  let mao = null;   // { b, t, mouse }
  const aperta = (b, mouse = false) => { mao = { b, t: 0, mouse }; };
  function passo(dt) {
    if (aberto && (!caiu(aberto) || dist(aberto, eu) > 260)) C.fechaPainel();   // ele acordou, ou sumiu, com os bolsos abertos
    if (!mao) return;
    const m = mao; if (!caiu(m.b) || dist(m.b, eu) > 150 || eu.caido || eu.estado !== 'livre' || G.semMao) { mao = null; return; }
    if (C.segura(m.mouse)) { if ((m.t += dt) >= SEGURA) { mao = null; mostra(m.b); } return; }
    mao = null; toca(m.b);
  }
  const dica = b => { const n = vizinhos(b).length; return n ? 'Revistar os ' + (n === 1 ? 'dois' : n === 2 ? 'três' : n === 3 ? 'quatro' : n + 1) + ' corpos' : null; };
  return { toca, mostra, aperta, passo, resto, tem, dica, vizinhos, enche, caiu, get aberto() { return aberto; }, limpa: () => { aberto = mao = null; } };
}
