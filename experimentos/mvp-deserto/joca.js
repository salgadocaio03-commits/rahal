// Rahal, mini jogo: o corpo de quem anda com você (o Sarko e o Joca, um de cada vez: `joca` aqui é quem foi passado), com as mesmas regras do seu. Fome, sede e sono no tempo de verdade; come, bebe e se enfaixa
// com o que estiver na mochila dele; veste o que você der (a roupa aparece e protege); as feridas são por parte do corpo.
// Longe de você, ou esperando em algum lugar, ele se vira: as necessidades param antes de apertar.
import { ITENS, conta, tira, tem, pesoTotal, cargaMax, novoItem, novaGrade, guardaIt } from './itens.js?v=92';

export const NEED0 = () => ({ fome: 0.25, sede: 0.2, sono: 0.1 });
// a roupa que ele já usava quando você abriu a jaula
export const ROUPA0 = () => ({ cabeca: null, tronco: novoItem('camisaCarga'), pernas: novoItem('calcaCarga'), pes: novoItem('botas'), mochila: novoItem('mochCouro') });
const COMIDA = ['tamaras', 'pao', 'legume'];   // o que ele prefere gastar primeiro

// o que muda de um para o outro: o corpo (Escamado sente menos sede e mais a noite fria) e o jeito de falar
const JEITO = {
  joca: { escamado: true, sede: 0.7, calor: 1.1, carne: 'Isso é para Casco. O Sarko é de carne e escama.',
    Sede: ['Minha água acabou.', 'Tem um gole aí?', 'Até escama racha de sede.'], Fome: ['Tem alguma coisa de comer?', 'Na fila davam sopa. Era ruim. Eu aceitaria.', 'Aquele calango lá atrás...'],
    Sono: ['Estou dormindo em pé.', 'Uma pedra quente e uma hora. Só isso.'], Frio: ['O frio me deixa lento.', 'Um pano grosso ia bem. Ou fogo.', 'Meu sangue vira barro de noite.'],
    estado: { sede: 'Garganta seca. Aguento.', fome: 'Com fome. Muita.', sono: 'Preciso deitar numa pedra quente.', vida: 'Já estive pior. Era na corrente.', pernas: 'A perna falha. Eu não.', braco: 'O braço não obedece.', tronco: 'Dói quando respiro. Então respiro pouco.', cabeca: 'Você está aí duas vezes. Curioso.' } },
  joca2: { escamado: false, sede: 1, calor: 1.35, carne: 'Isso é para Casco. O Joca é de carne.',
    Sede: ['Minha água acabou.', 'Tem um gole aí?', 'Boca seca feito lixa.'], Fome: ['Tem alguma coisa de comer?', 'Minha barriga tá roncando mais que carroça.', 'Eu comeria a bota.'],
    Sono: ['Tô dormindo em pé.', 'Uaaah... a gente não para?'], Frio: ['Brrr.'],
    estado: { sede: 'Garganta seca, mas tô aqui.', fome: 'Com fome. Muita.', sono: 'Caindo de sono, pra falar a verdade.', vida: 'Tô inteiro. Mais ou menos.', pernas: 'Essa perna tá me matando.', braco: 'O braço não obedece direito.', tronco: 'Só dói quando eu respiro.', cabeca: 'Você tá aí duas vezes, sabia?' } },
};

export function criaJoca(C) {
  const { G, eu, joca, som, aviso, balao, dist, clamp, FER, HAB, R } = C;
  const EU = JEITO[joca.nosso], N0 = joca.nome;
  const c = () => joca.corpo, g = () => c().grade, n = () => joca.need;
  const nv = k => HAB.nivelDele(joca, k) - 1;
  const max = () => ({ cantil: tem(c(), 'cantil') ? 4 : 0, odre: c().eq.mochila && c().eq.mochila.id === 'odre' ? 12 : 0 }), aguaMax = () => max().cantil + max().odre;
  const perto = () => !joca.preso && !!joca.sub === !!eu.sub && dist(joca, eu) < 600;
  const comidas = () => g().l.filter(e => ITENS[e.it.id].tipo === 'comida' && !ITENS[e.it.id].cru).sort((a, b) => (COMIDA.indexOf(b.it.id) - COMIDA.indexOf(a.it.id)) || ITENS[a.it.id].val - ITENS[b.it.id].val);

  // ---------- usar uma coisa da mochila dele (pelo menu, ou sozinho). Devolve o motivo se não der ----------
  function gesto(qual, dur, fim) {
    if (joca.preso || joca.caido || joca.estado !== 'livre' || joca.alvoLuta) return false;
    joca.estado = qual; joca.vx = joca.vy = 0; joca.bloqueando = false; joca.anda = false; joca.acao = { t: 0, dur, fim }; return true;
  }
  const gasta = e => { e.it.q--; if (e.it.q <= 0) { const i = g().l.indexOf(e); if (i >= 0) g().l.splice(i, 1); } };
  const acha = e => (g().l.includes(e) ? e : g().l.find(x => x.it.id === e.it.id));
  function usa(e) {
    const d = ITENS[e.it.id], f = joca.ferida, OCUP = 'Ele está ocupado agora.', faz = (q, t, fim) => (gesto(q, t, () => { const x = acha(e); if (x || e.it.id === 'odre') fim(x); }) ? '' : OCUP);
    if (d.tipo === 'comida') return faz('come', 1.5, x => { n().fome = Math.max(0, n().fome - d.fome); n().sede = clamp(n().sede + (d.sede || 0), 0, 1); gasta(x); });
    if (d.tipo === 'agua' || e.it.id === 'odre') return c().agua > 0 ? faz('bebe', 1.4, () => { if (c().agua > 0) { c().agua--; n().sede = Math.max(0, n().sede - 0.35); } }) : 'A água dele acabou.';
    if (d.tipo === 'cura') return joca.sangra < 0.03 && joca.vida > 0.97 ? 'Nenhum corte para enfaixar.' : faz('enfaixa', 1.6, x => { gasta(x); HAB.treinaDele(joca, 'cura', 0.3); joca.sangra = 0; joca.vida = Math.min(1, joca.vida + 0.1 + nv('cura') * 0.005); FER.alivia(joca, 0.06, FER.pior(joca)); if (C.naTela(joca)) som.enfaixa(); });
    if (d.tipo === 'remedio') { const p = FER.pior(joca); return joca.sangra < 0.03 && joca.vida > 0.97 && f[p] < 0.1 ? 'Nada doendo nele. Melhor guardar.' : faz('enfaixa', 1.2, x => { gasta(x); HAB.treinaDele(joca, 'cura', 0.3); joca.sangra = 0; joca.vida = Math.min(1, joca.vida + (d.forte ? 0.4 : 0.2)); FER.alivia(joca, d.forte ? 0.7 : 0.4, p); som.enfaixa(); }); }
    if (d.tipo === 'tala') return !joca.tala && !(Math.max(f.pernas || 0, f.braco || 0) >= 0.15) ? 'Nada para imobilizar nele.' : joca.tala ? 'Ele já está com tala.' : faz('enfaixa', 1.6, x => { gasta(x); HAB.treinaDele(joca, 'cura', 0.5); FER.tala(joca); som.enfaixa(); });
    if (d.tipo === 'oleo' && G.membro.oleo(joca)) { gasta(e); return ''; }
    if (d.tipo === 'oleo' || d.tipo === 'reparo' || d.tipo === 'pecaCasco') return EU.carne;
    return 'Disso cuida você. Passe para a sua mochila.';
  }

  // ---------- a cada passo ----------
  let pensa = 0, fala = 0;
  function avisa(k, l) { if (G.t < (G.avisou[joca.nosso + k] || 0) || !C.naTela(joca)) return; G.avisou[joca.nosso + k] = G.t + 70; balao(joca, l[R() * l.length | 0], 2.4, 0); }
  function passa(dt) {
    if (joca.preso) return;
    const N = n(), V = G.clima || {}, longe = dist(joca, eu) > 1500 || !!joca.sub !== !!eu.sub && joca.modo !== 'segue', seVira = joca.modo !== 'segue' && longe;
    const sobe = (k, q, teto = seVira ? 0.6 : 1) => { if (N[k] < teto) N[k] = Math.min(teto, N[k] + q); };
    const tr = c().eq.tronco && ITENS[c().eq.tronco.id], ch = c().eq.cabeca && ITENS[c().eq.cabeca.id], sol = clamp(1 - ((tr && tr.sol) || 0) - ((ch && ch.sol) || 0), 0.4, 1.2);
    sobe('fome', dt / (28 * 60) * (1 + 0.3 * (V.frio || 0)));
    sobe('sede', dt / (15 * 60) * EU.sede * (1 - nv('sobrevive') * 0.006) * (C.calor() ? EU.calor * sol : C.noite() ? 0.7 : sol) * C.vazio(joca) * (joca.correndo ? 1.8 : 1));
    if (joca.modo === 'espera' && joca.estado === 'livre' && !joca.alvoLuta) N.sono = Math.max(0, N.sono - dt / (5 * 60)); else sobe('sono', dt / (18 * 60) * 0.85);
    if (joca.caido) return;
    if (N.fome >= 1 && joca.vida > 0.2) joca.vida -= 0.008 * dt;
    else if (joca.vida < 1 && N.fome < 0.7 && N.sede < 0.7 && joca.sangra < 0.03 && !joca.alvoLuta) joca.vida = Math.min(1, joca.vida + 0.006 * dt);
    if (joca.correndo) HAB.treinaDele(joca, 'agil', dt * 0.0015);
    if (longe && joca.anda) HAB.treinaDele(joca, 'sobrevive', dt * 0.0012);
    if (N.sede >= 1) { N.sede = 0.55; return tomba('O ' + N0 + ' cai de sede.'); }
    if (N.sono >= 1) { N.sono = 0.45; return tomba('O ' + N0 + ' dorme em pé e desaba.'); }
    if ((pensa -= dt) > 0) return; pensa = 1.2;
    if (joca.estado !== 'livre' || joca.alvoLuta || C.briga()) return;
    const id = t => g().l.find(e => ITENS[e.it.id].tipo === t);
    if (joca.sangra > 0.12 && id('cura')) return void usa(id('cura'));
    if (Math.max(joca.ferida.pernas || 0, joca.ferida.braco || 0) >= 0.4 && !joca.tala && id('tala')) return void usa(id('tala'));
    if (joca.vaiBeber || C.temFonte(joca)) { if (N.sede > 0.6 && !joca.vaiBeber && c().agua > 0) return void usa({ it: { id: tem(c(), 'cantil') ? 'cantil' : 'odre' }, falso: true }); }   // tem poço à vista: vai até ele com você (FONTES, em jogo.js)
    else if (N.sede > 0.3 || c().agua < aguaMax()) if (!joca.sub && C.aguas().some(a => dist(joca, a) < (a.rx || 0) + 420)) { if (N.sede > 0.3 || c().agua < aguaMax()) gesto('bebe', 1.4, () => { N.sede = 0; c().agua = Math.max(c().agua || 0, aguaMax()); }); return; }
    if (N.sede > 0.6 && c().agua > 0) return void usa({ it: { id: tem(c(), 'cantil') ? 'cantil' : 'odre' } , falso: true });
    if (N.sede > 0.6 && C.barril(joca)) return void gesto('bebe', 1.4, () => { N.sede = Math.max(0, N.sede - 0.7); });   // v74: do barril que vai no bicho de carga
    if (N.fome > 0.62 && comidas().length) return void usa(comidas()[0]);
    if (N.sede > 0.75) avisa('Sede', EU.Sede);
    else if (N.fome > 0.75) avisa('Fome', EU.Fome);
    else if (N.sono > 0.85) avisa('Sono', EU.Sono);
    else if (friagem()) avisa('Frio', EU.Frio);
  }
  function tomba(t) { Object.assign(joca, { caido: true, caidoT: 20, estado: 'livre', acao: null, vx: 0, vy: 0, vida: Math.max(joca.vida, 0.35) }); som.desmaio(); aviso(t + ' Já já ele levanta.', 3); }
  // Escamado: a noite fria pesa no corpo (longe do fogo e sem roupa grossa)
  const friagem = () => EU.escamado && !joca.sub && C.noite() && !C.aoFogo(joca) && ['cabeca', 'tronco', 'pernas'].reduce((s, k) => s + ((c().eq[k] && ITENS[c().eq[k].id].frio) || 0), 0) < 0.45;
  // o passo dele também sente a fome, o sono, o frio e a perna
  const ritmo = () => (friagem() ? 0.93 : 1) * (n().sono > 0.85 ? 0.82 : 1) * (n().sede > 0.85 ? 0.85 : 1) * (1 + nv('agil') * 0.006);
  // o gesto anda (chamado antes do resto quando ele está comendo, bebendo ou se enfaixando)
  function passoGesto(dt) {
    const a = joca.acao; if (!['come', 'bebe', 'enfaixa'].includes(joca.estado) || !a) return false;
    joca.vx = joca.vy = 0; a.t += dt; if (a.t > 0.3 && !a.tocou) { a.tocou = true; if (C.naTela(joca) && joca.estado !== 'enfaixa') som.em(joca.x)[joca.estado](); }
    if (a.t >= a.dur) { joca.estado = 'livre'; joca.acao = null; a.fim(); C.redesenha(); } return true;
  }
  // a noite passou (ou a viagem): o mesmo que acontece com você
  function dormiu(mul, vida) { if (joca.preso) return; const N = n(); N.sono = 0; N.fome = clamp(N.fome + 0.18, 0, 0.92); N.sede = clamp(N.sede + 0.22, 0, 0.92); FER.dorme(joca, mul); joca.sangra *= 0.3; joca.vida = Math.min(1, joca.vida + vida); }

  // quem cuida de você cuida dele também, se ele estiver por perto
  const mal = () => (joca.preso || joca.caido || !perto() ? 0 : FER.soma(joca) + (1 - joca.vida) + (joca.sangra > 0.05 ? 0.2 : 0));   // o estrago dele, para o preço da cura
  function cuida() { if (joca.preso || joca.caido || !perto()) return; FER.zera(joca); joca.sangra = 0; joca.vida = 1; joca.st = {}; }

  // ---------- começar, guardar e ler ----------
  function dinheiro() { delete c().cunhas; Object.defineProperty(c(), 'cunhas', { configurable: true, enumerable: true, get: () => eu.corpo.cunhas, set: v => { eu.corpo.cunhas = v; } }); }   // a bolsa é uma só: a sua
  function comeca() { c().bonusKg = 4; joca.need = NEED0(); joca.sangra = 0; joca.st = {}; FER.zera(joca); joca.escolheu = false; Object.assign(c().eq, { arma1: null, arma2: null }, ROUPA0()); c().agua = 4; dinheiro(); if (!tem(c(), 'cantil')) guardaIt(g(), novoItem('cantil')); }
  const dados = (serIt) => ({ eq: Object.fromEntries(Object.entries(c().eq).map(([k, it]) => [k, it ? serIt(it) : null])), agua: c().agua || 0, need: n(), ferida: joca.ferida, tala: joca.tala || false, sangra: joca.sangra || 0, escolheu: !!joca.escolheu });
  function le(d, desIt) {
    const eq = d.eq && typeof d.eq === 'object' ? d.eq : null; comeca0(eq, desIt); c().bonusKg = c().bonusKg || 4; c().agua = Math.max(0, +d.agua || 0);
    joca.need = NEED0(); for (const k in joca.need) if (d.need && d.need[k] >= 0 && d.need[k] <= 1) joca.need[k] = +d.need[k];
    if (!eq) { c().agua = 4; if (!tem(c(), 'cantil')) guardaIt(g(), novoItem('cantil')); }   // save de antes: ganha o cantil
    joca.ferida = FER.le(d.ferida); joca.tala = d.tala || false; joca.sangra = clamp(+d.sangra || 0, 0, 1); joca.escolheu = !!d.escolheu; joca.st = {}; dinheiro();
  }
  function comeca0(eq, desIt) { const r = ROUPA0(); for (const k of ['cabeca', 'tronco', 'pernas', 'pes', 'mochila']) { const x = eq && k in eq ? (eq[k] ? desIt(eq[k]) : null) : r[k]; c().eq[k] = x && ITENS[x.id] ? x : null; } }

  const estado = () => { const N = n(), E = EU.estado; return N.sede > 0.7 ? E.sede : N.fome > 0.7 ? E.fome : N.sono > 0.8 ? E.sono : joca.vida < 0.5 ? E.vida : E[FER.tipo(joca) ? FER.pior(joca) : ''] || null; };
  return { usa, cuida, mal, passa, passoGesto, ritmo, dormiu, comeca, dados, le, perto, estado, aguaMax, gesto, dinheiro, comidas };
}
