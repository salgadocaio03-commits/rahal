// Rahal, mini teste: os gestos de cavar (sprite-detalhado/cavar.py). A pá crava, faz alavanca e joga a areia para o lado; a
// picareta sobe por cima da cabeça e desce na hora da batida; sem ferramenta, as mãos puxam a areia, de joelhos. Quem manda no
// tempo é a ação de sempre: ela marca a batida (a.bateu) e a próxima (a.prox), e o desenho segue. Enquanto as folhas não
// chegam, fica o gesto antigo.
const TIPO = { cava: 'pa', pica: 'picareta' }, RITMO = { cava: 1.05, pica: 0.75 };
export function criaCavar(C) {
  const { G, eu, HEROI, som } = C;
  let visto = -99;   // última vez que o desenho foi preciso (segundos)
  const gesto = () => eu.estado === 'minera' ? 'pica' : ['cata', 'abre', 'faz'].includes(eu.estado) && eu.acao && eu.acao.gesto || null;
  const pronto = () => { const f = TIPO[gesto()]; const corpo = HEROI.cava(); return (!f || C.folha(f + '_cava')) && corpo; };
  function quadro() {   // o quadro de quem cava (null: o de sempre)
    const t = gesto(), a = eu.acao; if (!t || !a || !pronto()) return null;
    if (t === 'terra') return 'terra' + (1 + Math.floor(a.t / 0.28) % 2);
    const desde = a.bateu === undefined ? 9 : a.t - a.bateu, falta = (a.bate ?? a.prox) - a.t;
    if (t === 'pica') return 'pica' + (desde < 0.15 ? 3 : falta < 0.09 ? 2 : desde < 0.3 || a.bateu === undefined && a.t < 0.12 ? 4 : 1);
    return 'cava' + (desde < 0.2 ? 2 : desde < 0.46 ? 3 : desde < 0.74 ? 4 : 1);
  }
  const ferramenta = q => /^cava/.test(q) ? 'pa' : /^pica/.test(q) ? 'picareta' : null;
  // marca a batida; devolve true no instante em que ela acontece (para quem não tem conta própria)
  const marca = a => { a.bateu = a.t; a.jogou = false; };
  function bate(a, t = a.gesto) { if (a.prox === undefined) a.prox = 0.45; if (a.t < a.prox) return false; a.prox += RITMO[t]; marca(a); return true; }
  // a areia sai da pá para o lado, no meio do gesto
  function passo() {
    const a = eu.acao; if (gesto() !== 'cava' || !a || a.bateu === undefined || a.jogou || a.t - a.bateu < 0.5) return;
    a.jogou = true; som.cata();
    const s = Math.sin(eu.ang), c = Math.cos(eu.ang), dx = s * 30 - c * 44, dy = (c * 30 + s * 44) * 0.5;   // frente e lado esquerdo
    for (let i = 0; i < 12; i++) G.poeira.push({ x: eu.x + dx * 0.7 + C.entre(-8, 8), y: eu.y + dy * 0.7 - C.entre(46, 60), vx: dx * 2.4 + C.entre(-30, 30), vy: dy * 2 - C.entre(20, 90), t: 0, v: C.entre(0.45, 0.75), tam: 2 + (i % 2), c: C.areia(), cai: true });
  }
  // chega antes de precisar e sai da memória 20 segundos depois
  function prepara(t, perto) { if (perto || gesto()) { visto = t; HEROI.cava(); for (const f of perto && perto !== true ? [perto] : []) C.folha(f + '_cava'); } else if (t - visto > 20) HEROI.soltaCava(); }
  return { mantem: t => { visto = Math.max(visto, t); }, gesto, quadro, ferramenta, marca, bate, passo, prepara, RITMO };
}
