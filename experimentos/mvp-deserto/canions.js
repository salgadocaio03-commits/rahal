// Rahal, mini MVP: v56, os Cânions Vermelhos. O paredão devolve o som: barulho vai mais longe e, perto da parede, solta pedra.
// O ninho da Mãe tem três ovos. Quem leva um, leva a Mãe junto. Nada disto é avisado: dá para ver a sombra da pedra e ouvir.
import { naRegiao } from './regioes.js?v=92';

export function criaCanions(C) {
  const { G, eu, dist, R, entre, som, lutadores } = C;
  const paredes = C.pecas.filter(c => (c.nome === 'paredao' || c.nome === 'paredao2') && naRegiao('canions', c.x, c.y, 1.05)), ninho = C.pecas.find(c => c.nome === 'ninho'), cheio = ninho.img;
  Object.assign(ninho, { usa: 'ninho', alcance: 235 });
  const mae = () => C.feras.find(f => f.fera === 'mae');
  const dentro = (x = eu.x, y = eu.y) => !eu.sub && naRegiao('canions', x, y, 0.95);
  const pedras = [];
  let prox = 0;
  const nova = () => ({ ovos: 3, dia: 1 });
  const veste = () => { const tem = G.can.ovos > 0; ninho.usa = tem || C.temOvo() ? 'ninho' : null; ninho.img = tem || !C.IMG.ninho_vazio ? cheio : C.IMG.ninho_vazio; };
  function comeca(d) { G.can = { ...nova(), ...(d || {}) }; pedras.length = 0; prox = 0; veste(); }
  // a parede mais perto: só o pé dela, do lado de baixo, é que pega pedra
  const parede = (x, y) => paredes.find(p => Math.abs(p.x - x) < 270 && y > p.y - 20 && y < p.y + 190);
  function solta(x, y) {
    if (pedras.length > 5) return;
    pedras.push({ x, y, t: 0, cai: entre(0.95, 1.2), r: entre(13, 21), g: R() * 6 });
    som.em(x).cascalho(0.5);
  }
  function barulho(x, y, raio) {   // golpe de picareta, briga, desmanche
    if (!dentro(x, y) || raio < 350) return;
    if (G.t > prox && parede(x, y) && R() < 0.45) { prox = G.t + 1.6; for (let i = 0; i < 1 + (R() * 2 | 0); i++) solta(x + entre(-90, 90), y + entre(-24, 60)); }
  }
  function passo(dt) {
    const c = dentro(); C.ecoa(c ? 1 : 0);
    if (c && eu.correndo && !G.evento && G.t > prox && parede(eu.x, eu.y) && R() < dt * 0.35) { prox = G.t + 2.4; solta(eu.x + eu.vx * 0.9 + entre(-26, 26), eu.y + eu.vy * 0.9 + entre(-18, 18)); }
    for (let i = pedras.length - 1; i >= 0; i--) {
      const p = pedras[i]; p.t += dt;
      if (p.t >= p.cai && !p.bateu) {
        p.bateu = true; som.em(p.x).cascalho(1.2); C.chuta(entre(-3, 3), 4);
        for (let k = 0; k < 14; k++) G.poeira.push({ x: p.x + entre(-16, 16), y: p.y + entre(-8, 6), vx: entre(-90, 90), vy: -entre(10, 80), t: 0, v: entre(0.4, 0.8), tam: 2 + (R() * 2 | 0), c: k % 2 ? [180, 90, 56] : [204, 122, 80] });
        for (const o of lutadores()) if (!o.caido && !o.oculto && o.estado !== 'rola' && Math.hypot(o.x - p.x, (o.y - p.y) * 1.5) < p.r + 20) C.fere(o, 0.16);
      }
      if (p.t > p.cai + 7) pedras.splice(i, 1);
    }
    if (Math.abs(eu.x - ninho.x) < 500) veste();
    const m = mae();   // enquanto o ovo estiver com você, ela não larga
    if (m && !m.caido && C.temOvo() && dist(m, eu) < 2300 && Math.hypot(eu.x - ninho.x, eu.y - ninho.y) < 3300 && !G.evento) { if (m.ia !== 'luta') { m.ia = 'luta'; if (C.naTela(m)) som.em(m.x).rosna(true); } m.raiva = G.t + 20; }
  }
  function pega() {
    if (!C.guardaOvo()) { som.nao(); return C.aviso('Não cabe na mochila. É do tamanho de uma cabeça.', 2.5); }
    G.can.ovos--; G.can.paz = false; G.can.dia = G.dia; veste(); som.achou();
    const m = mae(); if (m && !m.caido && dist(m, eu) < 2300) { m.ia = 'luta'; m.raiva = G.t + 60; som.em(m.x).rosna(true); }
  }
  // 02/01/2027: quem devolve o ovo fica em paz com ela, até pegar outro ou bater nela
  function devolve() {
    C.tiraOvo(); G.can.ovos = Math.min(3, G.can.ovos + 1); G.can.paz = true; veste(); som.larga?.(); C.lembra('Devolvi um ovo ao ninho. A Mãe me deixou ir embora.');
    const m = mae(), perto = m && !m.caido && dist(m, eu) < 1400; if (m) { m.ia = 'volta'; m.raiva = 0; } C.aviso(perto ? 'Ela cheira o ovo. Cheira você. E vira as costas.' : 'O ovo encaixa no lugar dele, ainda morno.', 3.6);
  }
  function usa() {
    if (!C.temOvo()) return pega();
    C.escolhas('O ninho', [{ txt: 'Pôr o ovo de volta', icone: 'ovoMae', f: devolve }, G.can.ovos > 0 && { txt: 'Pegar mais um', f: pega }, { txt: 'Sair daqui', f: () => {} }].filter(Boolean));
  }
  function dia() { const m = mae(); if (G.can.ovos < 3 && m && !m.caido && G.dia - G.can.dia >= 12 && dist(eu, ninho) > 2600) { G.can.ovos++; G.can.dia = G.dia; veste(); } }
  // chão: a sombra que cresce e a pedra já caída; alto: a pedra no ar
  function desenha(g) {
    const im = C.IMG.pedra_rubra;
    for (const p of pedras) {
      const k = Math.min(1, p.t / p.cai), some = p.bateu ? Math.max(0, Math.min(1, (p.cai + 7 - p.t) / 1.5)) : 1;
      g.globalAlpha = (p.bateu ? 0.3 : 0.12 + 0.34 * k) * some; g.fillStyle = '#2a1210';
      g.beginPath(); g.ellipse(Math.round(p.x), Math.round(p.y), p.r * (0.5 + 0.8 * k), p.r * (0.3 + 0.45 * k), 0, 0, 6.283); g.fill();
      g.globalAlpha = some; const alt = p.bateu ? 0 : 330 * (1 - k * k);
      if (k < 0.35 && !p.bateu) continue;
      if (im) g.drawImage(im, Math.round(p.x - p.r * 1.5), Math.round(p.y - alt - p.r * 1.7), p.r * 3, p.r * 3 * im.height / im.width);
    }
    g.globalAlpha = 1;
  }
  return { usa, devolve, comOvo: () => C.temOvo(), comeca, passo, barulho, pega, dia, desenha, dentro, paredes, pedras, ninho, solta };
}
