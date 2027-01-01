// Rahal, mini jogo: a escolta da Guilda. Você fala com a Odete, escolhe um lugar que já conhece e paga pela distância. Dois
// guardas vão junto, defendem o grupo e se despedem lá. Não recebem ordens, não entram em briga que você começou, não viajam
// com contrabando e não ficam do lado de quem bate na Guilda. Estado em G.esc: { k: lugar, ate: último dia, rep }.
import { LUGAR } from './mundo.js?v=89';

const FORA = new Set(['tuneis', 'acampamento', 'raspagem', 'covil', 'torre', 'ninho', 'guilda', 'trepadeira', 'minafunda']);   // aonde a Guilda não leva ninguém (e nem no Mar de Dunas: essa rota ela nega)

export function criaEscolta(C) {
  const { G, eu, R, dist, som, aviso, balao, abreFala, escolhas } = C, Z = () => G.esc, um = l => l[R() * l.length | 0];
  const par = [0, 1].map(i => C.npc('Escolta da Guilda', 'andarilho', 600, 2500 + i * 40, { usa: 'escoltaG', esco: true, n: i, arte: 'escolta', alcance: 105, guarda: true, vidaMax: 1.8, equilMax: 1.4, equil: 1.4, corpo: C.corpoDeGuarda(i ? 'espada' : 'lanca', i ? 'lenco' : 'chapeu'), oculto: true }));
  C.gente.push(...par);
  const guardas = () => par.filter(a => !a.oculto), nome = k => LUGAR[k].nome, L = () => LUGAR[Z().k];

  function comeca(d) {
    G.esc = d && LUGAR[d.k] ? { k: d.k, ate: d.ate, rep: d.rep || 0 } : null;
    for (const a of par) Object.assign(a, { oculto: true, ida: null, caido: false, vida: 1 });
    if (Z()) aparece(eu, false);
  }
  function aparece(p, longe) {
    par.forEach((a, i) => { const q = longe ? C.fora() : { x: p.x + (i ? 105 : -115), y: p.y + 40 }, v = C.perto(q.x + i * 70, q.y) || q;
      Object.assign(a, { x: v.x, y: v.y, sub: false, oculto: false, ida: null, caido: false, caidoT: 0, vida: 1, estado: 'livre', acao: null, st: {}, vx: 0, vy: 0, alvoLuta: null, posto: { x: v.x, y: v.y, ang: 0 }, ia: null, guia: null, ferida: null }); });
  }

  // ---------- com a Odete ----------
  const preco = k => { const n = 40 + dist(LUGAR[k], eu) / 1000 * 2.2; return Math.round(C.preco(n) / 5) * 5; };
  const lugares = () => Object.keys(LUGAR).filter(k => !FORA.has(k) && !C.negada(LUGAR[k]) && C.conhecido(LUGAR[k])).sort((a, b) => dist(LUGAR[a], eu) - dist(LUGAR[b], eu));
  function opcao(volta) {
    if (Z()) return { txt: 'Dispensar a escolta', f: () => { vaiEmbora(); abreFala('Odete da Guilda', ['O que está pago está pago. Mas eles agradecem o descanso.'], volta); } };
    return { txt: 'Pedir uma escolta', f: () => {
      if (C.contrabando()) return abreFala('Odete da Guilda', ['Com isso aí na carga? Não.', 'A Guilda não anda ao lado de contrabando. Guarda em outro lugar e volta.'], volta);
      if (G.fama('guilda') < -0.15) return abreFala('Odete da Guilda', ['Para você? Ninguém aqui se oferece.'], volta);
      const l = lugares(); if (!l.length) return abreFala('Odete da Guilda', ['Para onde? Você ainda não conhece a estrada. Anda um pouco por aí e volta.'], volta);
      abreFala('Odete da Guilda', ['Dois dos meus. Vão até a porta e voltam.', 'Eles cuidam do caminho. Não carregam nada, não obedecem ordem sua, e briga que você comprar é sua.'], () => pagina(l, 0, volta));
    } };
  }
  function pagina(l, i, volta) {
    const p = l.slice(i, i + 6);
    escolhas('Até onde?', [...p.map(k => { const n = preco(k); return { txt: nome(k), info: C.extenso(n) + ' cunhas, ' + C.rumo(LUGAR[k]), off: eu.corpo.cunhas < n, porque: 'Faltam cunhas.', f: () => paga(k, n) }; }),
      l.length > 6 && { txt: i + 6 < l.length ? 'Mais longe' : 'Os mais perto', f: () => pagina(l, i + 6 < l.length ? i + 6 : 0, volta) }, { txt: 'Deixar para outro dia', f: volta }].filter(Boolean));
  }
  function paga(k, n) {
    eu.corpo.cunhas -= n; som.moeda(); G.esc = { k, ate: G.dia + 2 + Math.ceil(dist(LUGAR[k], eu) / 30000), rep: G.rep.guilda };
    abreFala('Odete da Guilda', ['Pago. Estão apertando as botas, já vêm.', 'Anda no seu passo. Eles acham você.']); aparece(eu, true);
  }

  // ---------- na estrada ----------
  function fala(a) {
    if (a.ida || !Z()) return abreFala(a.nome, ['Boa estrada, andarilho.']);
    const d = dist(L(), eu), dias = Z().ate - G.dia;
    abreFala(a.nome, [d < 4000 ? nome(Z().k) + ' está logo ali.' : nome(Z().k) + ': ' + C.rumo(L()) + '.', dias <= 0 ? 'Hoje é o último dia que a Odete marcou.' : a.vida < 0.6 ? 'Estou inteiro. Quase.' : um(['Vai na frente. A gente vê melhor de trás.', 'Se a poeira levantar do lado errado, eu aviso.', 'Já fiz esse caminho com menos água e pior companhia.'])], () => escolhas(a.nome, [
      { txt: 'Dispensar os dois', f: () => { vaiEmbora(); abreFala(a.nome, ['Você é quem sabe. O dinheiro fica com a Odete.']); } }, { txt: 'Vamos', f: () => {} }]));
  }
  function vaiEmbora(diz) {
    G.esc = null; const l = guardas(), a = l.find(a => !a.caido); if (diz && a && C.naTela(a)) balao(a, diz, 3.4, 0.2);
    for (const a of l) { const g = R() * 6.283; a.ida = { x: a.x + Math.cos(g) * 2600, y: a.y + Math.sin(g) * 1900, t: G.t + 90 }; const p = LUGAR.guilda, d = dist(p, a) || 1; if (d > 2600) a.ida = { x: a.x + (p.x - a.x) / d * 2600, y: a.y + (p.y - a.y) / d * 2600, t: G.t + 90 }; }
  }
  // sem ninguém para bater: um de cada lado, um passo atrás, dando a volta em parede; você entrou numa casa, eles esperam na porta
  function anda(a, dt) {
    a.posto.x = a.x; a.posto.y = a.y; a.bloqueando = false; let v = 0, dx = 0, dy = 0;
    if (a.ida || !eu.sub) {
      const [qx, qy] = a.ida ? [a.ida.x, a.ida.y] : [eu.x + (a.n ? 135 : -135), eu.y + 55], [tx, ty] = C.guia(a, qx, qy, dt); dx = tx - a.x; dy = ty - a.y;
      const d = Math.hypot(dx, dy) || 1; v = d < 34 ? 0 : a.ida ? 98 : d > 240 || eu.correndo ? 214 : 100; dx /= d; dy /= d;
    }
    a.agachado = !a.ida && eu.agachado && dist(a, eu) < 260; a.anda = v > 0; C.anda(a, dx * v, dy * v * 0.78, dt); a.vida = Math.min(1, a.vida + 0.01 * dt);
  }
  // de quem eles cuidam: só de quem veio para cima de vocês (briga que você começou é sua)
  const ignora = o => !Z() || o.ia !== 'luta' || o.provocou > G.t || C.daPaz(o);

  let tic = 0;
  function passo(dt) {
    if ((tic -= dt) > 0) return; tic = 0.4;
    for (const a of par) if (!a.oculto && a.ida && !C.naTela(a) && dist(a, eu) > 700 || a.ida && G.t > a.ida.t) Object.assign(a, { oculto: true, ida: null });
    const z = Z(); if (!z || eu.caido || G.evento || G.fala || G.menu) return;
    if (C.preso()) { G.esc = null; for (const a of par) a.oculto = true; return; }
    if (!guardas().length) return aparece(eu, true);
    for (const a of par) if (!a.caido && !eu.sub && dist(a, eu) > 2300) { const p = C.fora(), v = C.perto(p.x, p.y) || p; Object.assign(a, { x: v.x, y: v.y, guia: null }); }   // ficou para trás: volta pela beirada
    if (eu.sub) return;
    if (dist(L(), eu) < 1000 && !par.some(a => a.alvoLuta)) { C.lembra('A escolta da Guilda me deixou em ' + nome(z.k) + '.'); som.achou(); return vaiEmbora(um(['É aqui. Boa estrada, andarilho.', 'Entregue, inteiro. A Odete vai gostar.'])); }
    if (G.dia > z.ate) return vaiEmbora('O prazo da Odete acabou. Daqui a gente volta.');
    if (G.rep.guilda < z.rep - 0.1) return vaiEmbora('Você bateu na nossa gente. Acabou.'); z.rep = Math.max(z.rep, G.rep.guilda);
    if (C.contrabando()) { if (!z.aviso) { z.aviso = G.t; balao(par.find(a => !a.caido) || par[0], 'Isso aí é contrabando. Larga, ou a gente larga você.', 4, 0); } else if (G.t - z.aviso > 45 && !z.de2) { z.de2 = 1; balao(par.find(a => !a.caido) || par[0], 'Última vez: larga isso.', 4, 0); } else if (G.t - z.aviso > 90) return vaiEmbora('A gente avisou. Boa sorte.'); } else z.aviso = z.de2 = 0;
  }
  const interativos = () => guardas().filter(a => !a.caido && !a.sub === !eu.sub);
  return { comeca, dados: () => (Z() ? { k: Z().k, ate: Z().ate, rep: Z().rep } : null), opcao, fala, anda, passo, ignora, guardas, interativos, vaiEmbora, lugares, preco, par };
}
